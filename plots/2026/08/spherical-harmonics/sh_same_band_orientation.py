#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
「同一階 = 同一種花紋、不同擺放方式」的視覺化
第 1 階：三個成員是一模一樣的兩瓣花紋，分別沿 y、z、x 軸擺放
第 2 階：五個成員，同一種細碎程度、五種擺放方式
搭配文章：球諧函數 (1) - 定義與直觀理解（定義：第二步）
"""

import numpy as np
import matplotlib.pyplot as plt

from sh_common import real_sh, sphere_grid

plt.rcParams["font.sans-serif"] = ["Arial Unicode MS", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

OUT = "sh_same_band_orientation.png"
POS_COLOR = "#E63946"
NEG_COLOR = "#457B9D"
AXIS_LEN = 0.62


def plot_lobe(ax, l, m, x, y, z, caption):
    val = real_sh(l, m, x, y, z)
    r = np.abs(val)
    colors = np.empty(val.shape + (4,))
    colors[val >= 0] = plt.matplotlib.colors.to_rgba(POS_COLOR)
    colors[val < 0] = plt.matplotlib.colors.to_rgba(NEG_COLOR)

    ax.plot_surface(
        r * x, r * y, r * z,
        facecolors=colors,
        rstride=1, cstride=1,
        linewidth=0, antialiased=False, shade=True,
    )

    # 畫出 x, y, z 三軸，方便看出花紋的擺放方向
    for vec, name in [((1, 0, 0), "x"), ((0, 1, 0), "y"), ((0, 0, 1), "z")]:
        v = np.array(vec) * AXIS_LEN
        ax.plot([-v[0], v[0]], [-v[1], v[1]], [-v[2], v[2]], color="#999", linewidth=0.9)
        ax.text(v[0] * 1.22, v[1] * 1.22, v[2] * 1.22, name, fontsize=10, color="#555")

    lim = 0.55
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_zlim(-lim, lim)
    ax.set_box_aspect([1, 1, 1])
    ax.set_axis_off()
    ax.view_init(elev=18, azim=-60)
    ax.set_title(caption, fontsize=11, pad=0)


def main():
    _, _, x, y, z = sphere_grid(n_theta=70, n_phi=140)

    fig = plt.figure(figsize=(13, 9), dpi=200)

    # 第 0 階：只有一個常數基底（置中放在 5 格中的第 3 格）
    ax = fig.add_subplot(3, 5, 3, projection="3d")
    plot_lobe(ax, 0, 0, x, y, z, "$Y_{0,0}$\n常數（每個方向的值都一樣）")

    # 第 1 階：同一種兩瓣花紋，三種擺放方向（置中放在 5 格中的第 2~4 格）
    row1 = [
        (-1, "$Y_{1,-1}$\n沿 $y$ 軸擺放"),
        (0, "$Y_{1,0}$\n沿 $z$ 軸擺放"),
        (1, "$Y_{1,1}$\n沿 $x$ 軸擺放"),
    ]
    for i, (m, caption) in enumerate(row1):
        ax = fig.add_subplot(3, 5, 5 + i + 2, projection="3d")
        plot_lobe(ax, 1, m, x, y, z, caption)

    # 第 2 階：五種擺放方式
    row2 = [
        (-2, "$Y_{2,-2}$\n斜放在 $xy$ 平面"),
        (-1, "$Y_{2,-1}$\n斜放在 $yz$ 平面"),
        (0, "$Y_{2,0}$\n繞 $z$ 軸對稱"),
        (1, "$Y_{2,1}$\n斜放在 $xz$ 平面"),
        (2, "$Y_{2,2}$\n正放在 $xy$ 平面"),
    ]
    for i, (m, caption) in enumerate(row2):
        ax = fig.add_subplot(3, 5, 10 + i + 1, projection="3d")
        plot_lobe(ax, 2, m, x, y, z, caption)

    fig.text(0.055, 0.84, r"$\ell = 0$", fontsize=15, ha="center", va="center")
    fig.text(0.055, 0.51, r"$\ell = 1$", fontsize=15, ha="center", va="center")
    fig.text(0.055, 0.18, r"$\ell = 2$", fontsize=15, ha="center", va="center")

    fig.subplots_adjust(left=0.09, right=0.99, top=0.94, bottom=0.02, wspace=0, hspace=0.32)

    fig.savefig(OUT, dpi=200, bbox_inches="tight")
    print(f"saved -> {OUT}")


if __name__ == "__main__":
    main()
