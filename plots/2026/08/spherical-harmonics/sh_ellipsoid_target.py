#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
範例 2 的目標函數：一顆軸對齊的橢球
f(d) = 從球心沿方向 d 走到橢球表面的距離，半軸 a, b, c 分別沿 x, y, z
以 r = f(d) 畫出形狀，顏色對應 f 的大小，並在三個半軸端點標出長度
搭配文章：球諧函數 (1) - 定義與直觀理解
"""

from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm

from sh_common import sphere_grid

plt.rcParams["font.sans-serif"] = ["Arial Unicode MS", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

POST_DIR = Path(__file__).resolve().parents[4] / "source/_posts/2026/08/spherical-harmonics-definition"
OUT = POST_DIR / "sh_ellipsoid_target.png"
A, B, C = 1.2, 1.0, 0.8  # 橢球三個半軸（沿 x, y, z）


def target_function(x, y, z):
    """沿方向 (x, y, z) 從球心走到橢球表面的距離"""
    return 1.0 / np.sqrt((x / A) ** 2 + (y / B) ** 2 + (z / C) ** 2)


def main():
    _, _, x, y, z = sphere_grid(n_theta=160, n_phi=320)
    r = target_function(x, y, z)
    normed = (r - r.min()) / (r.max() - r.min())

    fig = plt.figure(figsize=(7, 5), dpi=200)
    ax = fig.add_subplot(1, 1, 1, projection="3d")
    ax.plot_surface(
        r * x, r * y, r * z,
        facecolors=cm.viridis(normed),
        rstride=1, cstride=1,
        linewidth=0, antialiased=False, shade=True,
    )

    # 關掉 matplotlib 自動的 3D 前後判斷，讓之後畫的半軸與紅點一定浮在表面上
    ax.computed_zorder = False

    # 三條座標軸貫穿橢球（灰），三條半軸從球心畫到表面（紅）並標出長度
    axes = [
        ((A, 0, 0), "x", rf"$a = {A}$", 1.5),
        ((0, B, 0), "y", rf"$b = {B}$", 1.55),
        ((0, 0, C), "z", rf"$c = {C}$", 1.35),
    ]
    for tip, name, label, ext in axes:
        tip = np.array(tip, dtype=float)
        unit = tip / np.linalg.norm(tip)
        far = unit * ext
        ax.plot([-far[0], far[0]], [-far[1], far[1]], [-far[2], far[2]],
                color="#444", linewidth=1.1, zorder=5)
        ax.plot([0, tip[0]], [0, tip[1]], [0, tip[2]],
                color="#E63946", linewidth=2.4, zorder=20)
        ax.scatter(*tip, color="#E63946", s=45, zorder=21, depthshade=False)
        ax.text(
            *(far * 1.12), f"{name}\n{label}",
            fontsize=12, color="#111", ha="center", va="center", zorder=30,
        )

    lim = 1.5
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_zlim(-lim, lim)
    ax.set_box_aspect([1, 1, 1], zoom=1.2)
    ax.set_axis_off()
    ax.view_init(elev=22, azim=-55)
    ax.set_title(
        rf"目標函數 $f(\mathbf{{d}})$：從球心沿方向 $\mathbf{{d}}$ 到橢球表面的距離",
        fontsize=13, pad=14,
    )

    fig.subplots_adjust(left=0.0, right=1.0, top=0.95, bottom=0.0)
    fig.savefig(OUT, dpi=200, bbox_inches="tight")
    print(f"saved -> {OUT}")


if __name__ == "__main__":
    main()
