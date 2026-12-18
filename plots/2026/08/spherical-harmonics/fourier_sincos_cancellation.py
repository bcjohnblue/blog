#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
cos(nθ) 與 sin(nθ) 在 [-π, π] 上積分為 0 的視覺化
把曲線與 x 軸之間的面積上色：軸上方（正面積）與軸下方（負面積）完全對消
搭配文章：球諧函數 (1) - 定義與直觀理解（補充資料 1）
"""

from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = ["Arial Unicode MS", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

POST_DIR = Path(__file__).resolve().parents[4] / "source/_posts/2026/08/spherical-harmonics-definition"
OUT = POST_DIR / "fourier_sincos_cancellation.png"
POS_COLOR = "#E63946"  # 正面積
NEG_COLOR = "#457B9D"  # 負面積


def plot_panel(ax, func, label):
    theta = np.linspace(-np.pi, np.pi, 2000)
    y = func(theta)

    ax.plot(theta, y, color="#222", linewidth=1.8)
    ax.fill_between(theta, y, 0, where=(y >= 0), color=POS_COLOR, alpha=0.55)
    ax.fill_between(theta, y, 0, where=(y < 0), color=NEG_COLOR, alpha=0.55)

    ax.axhline(0, color="#555", linewidth=0.8)
    ax.set_xlim(-np.pi, np.pi)
    ax.set_ylim(-1.35, 1.35)
    ax.set_xticks([-np.pi, -np.pi / 2, 0, np.pi / 2, np.pi])
    ax.set_xticklabels([r"$-\pi$", r"$-\pi/2$", "0", r"$\pi/2$", r"$\pi$"])
    ax.set_title(label, fontsize=13)
    ax.grid(alpha=0.25)


def main():
    fig, axes = plt.subplots(2, 2, figsize=(11, 6.5), dpi=200)

    plot_panel(axes[0, 0], np.cos, r"$\cos\theta$（$n=1$）")
    plot_panel(axes[0, 1], np.sin, r"$\sin\theta$（$n=1$）")
    plot_panel(axes[1, 0], lambda t: np.cos(2 * t), r"$\cos 2\theta$（$n=2$）")
    plot_panel(axes[1, 1], lambda t: np.sin(2 * t), r"$\sin 2\theta$（$n=2$）")

    handles = [
        plt.matplotlib.patches.Patch(color=POS_COLOR, alpha=0.55, label="正面積（軸上方）"),
        plt.matplotlib.patches.Patch(color=NEG_COLOR, alpha=0.55, label="負面積（軸下方）"),
    ]
    fig.legend(handles=handles, loc="lower center", ncol=2, fontsize=11, frameon=False)

    fig.tight_layout(rect=[0, 0.05, 1, 1])

    fig.savefig(OUT, dpi=200, bbox_inches="tight")
    print(f"saved -> {OUT}")


if __name__ == "__main__":
    main()
