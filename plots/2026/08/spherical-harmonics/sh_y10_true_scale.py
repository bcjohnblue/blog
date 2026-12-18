#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Y_{1,0} 的真實比例尺剖面圖（x-z 平面）
Y_{1,0} 繞 z 軸對稱，取剖面即可完整呈現：
- 虛線單位圓：所有可能的「輸入方向」（單位向量）
- 紅／藍曲線：每個方向的輸出值大小畫成離原點的距離（紅正藍負）
- 標注北極、偏 45°、左上 45°、赤道、南極五個方向的實際數值，對應文章中的表格
搭配文章：球諧函數 (1) - 定義與直觀理解（第三步）
"""

from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = ["Arial Unicode MS", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

POST_DIR = Path(__file__).resolve().parents[4] / "source/_posts/2026/08/spherical-harmonics-definition"
OUT = POST_DIR / "sh_y10_true_scale.png"
POS_COLOR = "#E63946"
NEG_COLOR = "#457B9D"
C = 0.488603  # Y_{1,0} 的係數


def main():
    fig, ax = plt.subplots(figsize=(8, 8), dpi=200)

    # 單位圓：所有可能的輸入方向
    t = np.linspace(0, 2 * np.pi, 400)
    ax.plot(np.cos(t), np.sin(t), linestyle=(0, (5, 4)), color="#888", linewidth=1.2,
            label="輸入方向（單位向量，長度恆為 1）")

    # Y_{1,0} 的值曲線：r = C * |cos(phi)|，phi 為與 +z 軸的夾角
    phi = np.linspace(-np.pi / 2, np.pi / 2, 300)
    r = C * np.cos(phi)
    # 上瓣（正值，紅）
    ax.fill(r * np.sin(phi), r * np.cos(phi), color=POS_COLOR, alpha=0.5)
    ax.plot(r * np.sin(phi), r * np.cos(phi), color=POS_COLOR, linewidth=1.8,
            label=r"$Y_{1,0}$ 輸出值（紅 = 正）")
    # 下瓣（負值，藍）
    ax.fill(r * np.sin(phi), -r * np.cos(phi), color=NEG_COLOR, alpha=0.5)
    ax.plot(r * np.sin(phi), -r * np.cos(phi), color=NEG_COLOR, linewidth=1.8,
            label=r"$Y_{1,0}$ 輸出值（藍 = 負）")

    # --- 標注 1：北極方向 ---
    ax.annotate("", xy=(0, 1.0), xytext=(0, 0),
                arrowprops=dict(arrowstyle="->", color="#333", linewidth=1.4))
    ax.plot([0], [1.0], "o", color="#333", markersize=5)
    ax.text(0.04, 1.04, "北極方向 $(0, 0, 1)$", fontsize=11, color="#333")
    ax.plot([0], [C], "o", color=POS_COLOR, markersize=6)
    ax.text(0.05, C + 0.01, f"頂點：輸出值 $0.4886$", fontsize=11, color=POS_COLOR)

    # --- 標注 2：偏 45° 方向 ---
    d45 = np.array([np.sin(np.pi / 4), np.cos(np.pi / 4)])
    r45 = C * np.cos(np.pi / 4)
    ax.plot([0, d45[0]], [0, d45[1]], linestyle=":", color="#666", linewidth=1.1)
    ax.plot([d45[0]], [d45[1]], "o", color="#666", markersize=4)
    ax.plot([r45 * d45[0]], [r45 * d45[1]], "o", color=POS_COLOR, markersize=6)
    ax.text(1.22, 0.78, "偏 $45°$ 方向 $(0.707, 0, 0.707)$", fontsize=11, color="#666", ha="right")
    ax.text(0.30, 0.21, r"$0.4886 \times \cos 45° \approx 0.345$" + "\n落點 $(0.244, 0, 0.244)$",
            fontsize=11, color=POS_COLOR, va="top")

    # --- 標注 2b：左上 45° 方向（同一個緯度圈，z 分量同樣是 0.707） ---
    d45L = np.array([-np.sin(np.pi / 4), np.cos(np.pi / 4)])
    ax.plot([0, d45L[0]], [0, d45L[1]], linestyle=":", color="#666", linewidth=1.1)
    ax.plot([d45L[0]], [d45L[1]], "o", color="#666", markersize=4)
    ax.plot([r45 * d45L[0]], [r45 * d45L[1]], "o", color=POS_COLOR, markersize=6)
    ax.text(-1.22, 0.78, "左上 $45°$ 方向 $(-0.707, 0, 0.707)$", fontsize=11, color="#666")
    ax.text(-0.30, 0.21, "輸出值同樣是 $0.345$\n落點 $(-0.244, 0, 0.244)$",
            fontsize=11, color=POS_COLOR, ha="right", va="top")

    # --- 標注 3：赤道方向 ---
    ax.plot([0, 1.0], [0, 0], linestyle=":", color="#666", linewidth=1.1)
    ax.plot([1.0], [0], "o", color="#666", markersize=4)
    ax.text(1.22, -0.05, "赤道方向 $(1, 0, 0)$：輸出值 $0$", fontsize=11, color="#666", ha="right", va="top")

    # --- 標注 4：南極方向 ---
    ax.plot([0], [-1.0], "o", color="#333", markersize=5)
    ax.text(0.04, -1.08, "南極方向 $(0, 0, -1)$", fontsize=11, color="#333")
    ax.plot([0], [-C], "o", color=NEG_COLOR, markersize=6)
    ax.text(0.05, -C - 0.06, "底點：輸出值 $-0.4886$", fontsize=11, color=NEG_COLOR)

    ax.set_xlim(-1.25, 1.25)
    ax.set_ylim(-1.25, 1.25)
    ax.set_xticks([-1, -0.5, 0, 0.5, 1])
    ax.set_yticks([-1, -0.5, 0, 0.5, 1])
    ax.set_aspect("equal")
    ax.grid(alpha=0.3)
    ax.axhline(0, color="#aaa", linewidth=0.8)
    ax.axvline(0, color="#aaa", linewidth=0.8)
    ax.set_xlabel("$x$", fontsize=12)
    ax.set_ylabel("$z$", fontsize=12)
    ax.legend(loc="lower left", fontsize=9.5, framealpha=0.95)

    fig.savefig(OUT, dpi=200, bbox_inches="tight")
    print(f"saved -> {OUT}")


if __name__ == "__main__":
    main()
