#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
範例 2：用球諧級數近似一顆橢球
球面函數 f(d) = 從球心沿方向 d 到橢球表面的距離（半軸 a, b, c）
把 f 投影到 SH、分別用 L = 0, 2, 4 階重建，以 r = f(d) 的方式畫出形狀與原橢球對照
搭配文章：球諧函數 (1) - 定義與直觀理解
"""

from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm

from sh_common import real_sh, sphere_grid

plt.rcParams["font.sans-serif"] = ["Arial Unicode MS", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

POST_DIR = Path(__file__).resolve().parents[4] / "source/_posts/2026/08/spherical-harmonics-definition"
OUT = POST_DIR / "sh_ellipsoid_truncation.png"
A, B, C = 1.2, 1.0, 0.8  # 橢球三個半軸（沿 x, y, z）
L_MAX = 4
L_SHOW = [0, 2, 4]


def target_function(x, y, z):
    """沿方向 (x, y, z) 從球心走到橢球表面的距離"""
    return 1.0 / np.sqrt((x / A) ** 2 + (y / B) ** 2 + (z / C) ** 2)


def project_coefficients(n_theta=800, n_phi=1600):
    """把球面函數投影到 SH：c_lm = ∫ f Y dω（用中點法則的網格數值積分）"""
    dtheta = np.pi / n_theta
    dphi = 2 * np.pi / n_phi
    theta = (np.arange(n_theta) + 0.5) * dtheta
    phi = (np.arange(n_phi) + 0.5) * dphi
    theta, phi = np.meshgrid(theta, phi, indexing="ij")
    x = np.sin(theta) * np.cos(phi)
    y = np.sin(theta) * np.sin(phi)
    z = np.cos(theta)
    f_vals = target_function(x, y, z)
    domega = np.sin(theta) * dtheta * dphi

    coeffs = {}
    for l in range(L_MAX + 1):
        for m in range(-l, l + 1):
            coeffs[(l, m)] = float(np.sum(f_vals * real_sh(l, m, x, y, z) * domega))
    return coeffs


def reconstruct(coeffs, x, y, z, l_max):
    result = np.zeros_like(z)
    for l in range(l_max + 1):
        for m in range(-l, l + 1):
            result += coeffs[(l, m)] * real_sh(l, m, x, y, z)
    return result


def plot_radial(ax, r, x, y, z, vmin, vmax, title):
    """以 r = f(d) 的距離畫出形狀，顏色也對應 r 的大小"""
    normed = (r - vmin) / (vmax - vmin)
    ax.plot_surface(
        r * x, r * y, r * z,
        facecolors=cm.viridis(np.clip(normed, 0, 1)),
        rstride=1, cstride=1,
        linewidth=0, antialiased=False, shade=True,
    )
    lim = 1.0
    axis_scales = {"x": 1.05, "y": 1.5, "z": 1.05}
    for vec, name in [((1, 0, 0), "x"), ((0, 1, 0), "y"), ((0, 0, 1), "z")]:
        v = np.array(vec) * lim * axis_scales[name]
        ax.plot([-v[0], v[0]], [-v[1], v[1]], [-v[2], v[2]], color="#444", linewidth=1.2, zorder=10)
        ax.text(v[0] * 1.25, v[1] * 1.25, v[2] * 1.25, name, fontsize=12, color="#111", fontweight="bold", zorder=11)
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_zlim(-lim, lim)
    ax.set_box_aspect([1, 1, 1])
    ax.set_axis_off()
    ax.view_init(elev=18, azim=-60)
    ax.set_title(title, fontsize=12, pad=0)


def main():
    theta, phi, x, y, z = sphere_grid(n_theta=160, n_phi=320)
    f_vals = target_function(x, y, z)
    coeffs = project_coefficients()

    print("非零係數：")
    for (l, m), v in coeffs.items():
        if abs(v) > 1e-3:
            print(f"  c[{l},{m}] = {v: .4f}")

    vmin, vmax = float(f_vals.min()), float(f_vals.max())
    n_plots = 1 + len(L_SHOW)
    fig = plt.figure(figsize=(3.6 * n_plots, 4.0), dpi=200)

    plot_radial(
        fig.add_subplot(1, n_plots, 1, projection="3d"),
        f_vals, x, y, z, vmin, vmax,
        rf"原橢球（$a, b, c = {A}, {B}, {C}$）",
    )
    for i, l in enumerate(L_SHOW):
        recon = reconstruct(coeffs, x, y, z, l)
        max_err = float(np.abs(recon - f_vals).max())
        n_coef = (l + 1) ** 2
        plot_radial(
            fig.add_subplot(1, n_plots, i + 2, projection="3d"),
            recon, x, y, z, vmin, vmax,
            rf"$L = {l}$（{n_coef} 個係數）" + "\n" + rf"最大誤差 {max_err:.3f}",
        )
        print(f"L={l}: max err={max_err:.4f}")

    fig.subplots_adjust(left=0.01, right=0.99, top=0.92, bottom=0.02, wspace=0)

    fig.savefig(OUT, dpi=200, bbox_inches="tight")
    print(f"saved -> {OUT}")


if __name__ == "__main__":
    main()
