#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
單獨畫出球諧函數基底 Y_{1,0} 的形狀（r = |Y|，紅正藍負，附 xyz 軸）
並標出「偏 45° 方向」這個輸入方向，以及它在曲面上對應的輸出值 0.345
與 sh_basis_pyramid.py 使用相同畫法，方便文章中單獨引用這一顆基底
搭配文章：球諧函數 (1) - 定義與直觀理解
"""

from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

from sh_basis_pyramid import plot_lobe, POS_COLOR
from sh_common import real_sh, sphere_grid

plt.rcParams["font.sans-serif"] = ["Arial Unicode MS", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

POST_DIR = Path(__file__).resolve().parents[4] / "source/_posts/2026/08/spherical-harmonics-definition"
OUT = POST_DIR / "sh_y10_basis.png"
DIR_COLOR = "#333"


def main():
    _, _, x, y, z = sphere_grid(n_theta=70, n_phi=140)

    fig = plt.figure(figsize=(5.5, 5.5), dpi=200)
    ax = fig.add_subplot(1, 1, 1, projection="3d")
    ax.computed_zorder = False  # 讓箭頭與落點能畫在曲面之上
    plot_lobe(ax, 1, 0, x, y, z)
    # 稍微轉正視角，讓 xz 平面（偏 45° 方向所在的平面）更接近正對讀者
    ax.view_init(elev=12, azim=-96)
    ax.set_title(r"$Y_{1,0}$" + "\n沿 $z$ 軸擺放", fontsize=14, pad=4)

    # 偏 45° 的輸入方向（xz 平面上、與 z 軸夾 45° 的單位向量）
    d = np.array([np.sin(np.pi / 4), 0.0, np.cos(np.pi / 4)])  # (0.707, 0, 0.707)
    val = float(real_sh(1, 0, d[0], d[1], d[2]))  # 0.345
    p = d * val  # 曲面上的落點 = 方向 × 輸出值

    # 放大一點座標範圍，讓方向箭頭畫得出來
    lim = 0.55
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_zlim(-lim, lim)
    ax.set_box_aspect([1, 1, 1], zoom=1.35)

    # 方向箭頭：從原點沿 d 畫到長度 0.6（示意用，實際單位向量長度為 1）
    arrow_len = 0.6
    a = d * arrow_len
    ax.quiver(
        0, 0, 0, a[0], a[1], a[2],
        color=DIR_COLOR, linewidth=1.6, arrow_length_ratio=0.12, zorder=20,
    )
    ax.text(
        a[0] * 0.95, a[1], a[2] * 1.12,
        "偏 45° 方向\n$(0.707,\\ 0,\\ 0.707)$",
        fontsize=10, color=DIR_COLOR, ha="center", va="bottom", zorder=21,
    )

    # 曲面上的落點：沿 d 走 0.345
    ax.scatter(*p, color="#111", s=55, edgecolor="white", linewidth=1.2, zorder=22)
    ax.text(
        p[0] + 0.05, p[1], p[2] - 0.06,
        f"輸出值 {val:.3f}",
        fontsize=10, color=POS_COLOR, ha="left", va="top", zorder=23,
    )

    # 北極方向 (0, 0, 1) 的落點：沿 z 軸走 0.4886，即紅瓣頂點
    top_val = float(real_sh(1, 0, 0.0, 0.0, 1.0))  # 0.4886
    ax.scatter(0, 0, top_val, color="#111", s=55, edgecolor="white", linewidth=1.2, zorder=22)
    ax.text(
        -0.06, 0, top_val + 0.07,
        "北極方向 $(0,\\ 0,\\ 1)$",
        fontsize=10, color=DIR_COLOR, ha="right", va="bottom", zorder=23,
    )
    ax.text(
        -0.06, 0, top_val + 0.01,
        f"輸出值 {top_val:.4f}",
        fontsize=10, color=POS_COLOR, ha="right", va="bottom", zorder=23,
    )

    fig.subplots_adjust(left=0, right=1, top=0.9, bottom=0)
    fig.savefig(OUT, dpi=200, bbox_inches="tight")
    print(f"saved -> {OUT}")


if __name__ == "__main__":
    main()
