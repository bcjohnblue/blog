#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
球諧函數基底金字塔圖（ℓ = 0 到 3，共 16 個基底）
每個子圖以 r = |Y| 畫出基底的形狀，紅色代表正值、藍色代表負值
每個子圖都標出 x、y、z 軸，前三階並附上擺放方式的說明
搭配文章：球諧函數 (1) - 定義與直觀理解
"""

from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

from sh_common import real_sh, sphere_grid

plt.rcParams["font.sans-serif"] = ["Arial Unicode MS", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

POST_DIR = Path(__file__).resolve().parents[4] / "source/_posts/2026/08/spherical-harmonics-definition"
OUT = POST_DIR / "sh_basis_pyramid.png"
L_MAX = 3
POS_COLOR = "#E63946"  # 正值
NEG_COLOR = "#457B9D"  # 負值

CAPTIONS = {
    (0, 0): "常數（每個方向的值都一樣）",
    (1, -1): "沿 $y$ 軸擺放",
    (1, 0): "沿 $z$ 軸擺放",
    (1, 1): "沿 $x$ 軸擺放",
    (2, -2): "斜放在 $xy$ 平面",
    (2, -1): "斜放在 $yz$ 平面",
    (2, 0): "繞 $z$ 軸對稱",
    (2, 1): "斜放在 $xz$ 平面",
    (2, 2): "正放在 $xy$ 平面",
}


def plot_lobe(ax, l, m, x, y, z):
    """在 3D 子圖上畫出單一基底：r = |Y|、顏色標正負、附 xyz 軸"""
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

    lim = max(0.35, float(r.max()) * 0.8)

    # 畫出 x, y, z 三軸，方便看出花紋的擺放方向
    # y 軸在 azim=-60 的視角下會被透視壓縮，所以畫長一點補償
    axis_scales = {"x": 1.05, "y": 1.5, "z": 1.05}
    for vec, name in [((1, 0, 0), "x"), ((0, 1, 0), "y"), ((0, 0, 1), "z")]:
        v = np.array(vec) * lim * axis_scales[name]
        ax.plot(
            [-v[0], v[0]], [-v[1], v[1]], [-v[2], v[2]],
            color="#444", linewidth=1.4, zorder=10,
        )
        ax.text(
            v[0] * 1.28, v[1] * 1.28, v[2] * 1.28, name,
            fontsize=13, color="#111", fontweight="bold", zorder=11,
        )

    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_zlim(-lim, lim)
    ax.set_box_aspect([1, 1, 1])
    ax.set_axis_off()
    ax.view_init(elev=18, azim=-60)

    title = rf"$Y_{{{l},{m}}}$"
    caption = CAPTIONS.get((l, m))
    if caption:
        title += "\n" + caption
    ax.set_title(title, fontsize=10, pad=0)


def main():
    _, _, x, y, z = sphere_grid(n_theta=70, n_phi=140)

    n_cols = 2 * L_MAX + 1  # 7
    fig = plt.figure(figsize=(14, 10), dpi=200)

    for l in range(L_MAX + 1):
        for m in range(-l, l + 1):
            col = L_MAX + m  # 置中排列
            idx = l * n_cols + col + 1
            ax = fig.add_subplot(L_MAX + 1, n_cols, idx, projection="3d")
            plot_lobe(ax, l, m, x, y, z)

        # 每一列左側標注階數
        fig.text(
            0.055, 0.86 - l * 0.24, rf"$\ell = {l}$",
            fontsize=15, ha="center", va="center",
        )

    fig.subplots_adjust(left=0.09, right=0.99, top=0.94, bottom=0.02, wspace=0, hspace=0.3)

    fig.savefig(OUT, dpi=200, bbox_inches="tight")
    print(f"saved -> {OUT}")


if __name__ == "__main__":
    main()
