#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
黃金角示意圖：三個圓盤各撒 n 個點，第 i 個點的半徑 sqrt(i/n)、方位角 i × θ
θ = 90° 會排成 4 條輻條、θ = 120° 排成 3 條，θ = 137.5°（黃金角）則均勻鋪滿
搭配文章：球諧函數 (2) - 在 3D Gaussian Splatting 中的應用（補充資料 1. 費氏螺旋）
"""

from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = ["Arial Unicode MS", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

POST_DIR = Path(__file__).resolve().parents[4] / "source/_posts/2026/08/spherical-harmonics-3dgs"
OUT = POST_DIR / "golden_angle_disks.png"
N = 60
GOLDEN = 180 * (3 - np.sqrt(5))  # ≈ 137.5°

PANELS = [
    (90.0, "#E63946", r"$\theta = 90°$", "4 條輻條，中間大片空白"),
    (120.0, "#457B9D", r"$\theta = 120°$", "3 條輻條，中間大片空白"),
    (GOLDEN, "#2A9D8F", r"$\theta = 137.5°$（黃金角）", "永不重複，均勻鋪滿"),
]


def main():
    fig, axes = plt.subplots(1, 3, figsize=(12, 4.6), dpi=200)
    i = np.arange(N)
    r = np.sqrt((i + 0.5) / N)  # 半徑取 sqrt，讓每個點分到的面積相同

    for ax, (deg, color, title, caption) in zip(axes, PANELS):
        ang = np.deg2rad(deg) * i
        ax.add_patch(plt.Circle((0, 0), 1.0, fill=False, color="#bbb", linewidth=1.5))
        ax.scatter(r * np.cos(ang), r * np.sin(ang), s=60, color=color, alpha=0.85,
                   edgecolor="white", linewidth=0.8, zorder=3)
        ax.set_xlim(-1.15, 1.15)
        ax.set_ylim(-1.15, 1.15)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_title(title, fontsize=14, color=color, pad=8)
        ax.text(0, -1.3, caption, ha="center", va="top", fontsize=11, color="#444")

    fig.suptitle(f"每個點比前一個多轉 θ，共 {N} 個點", fontsize=13, y=0.99)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.86, bottom=0.08, wspace=0.08)
    fig.savefig(OUT, dpi=200, bbox_inches="tight")
    print(f"saved -> {OUT}")


if __name__ == "__main__":
    main()
