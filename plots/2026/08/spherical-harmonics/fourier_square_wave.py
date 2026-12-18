#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
傅立葉級數逐項逼近方波
用 N = 1, 3, 7, 25 項的部分和，展示「項數越多、細節越豐富」的直觀
搭配文章：球諧函數 (1) - 定義與直觀理解
"""

from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = ["Arial Unicode MS", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

POST_DIR = Path(__file__).resolve().parents[4] / "source/_posts/2026/08/spherical-harmonics-definition"
OUT = POST_DIR / "fourier_square_wave.png"


def square_wave(theta):
    """週期 2π 的方波：前半週期 +1、後半週期 -1"""
    return np.where(np.mod(theta, 2 * np.pi) < np.pi, 1.0, -1.0)


def fourier_partial_sum(theta, n_terms):
    """方波的傅立葉部分和：(4/π) Σ sin((2k-1)θ) / (2k-1)"""
    result = np.zeros_like(theta)
    for k in range(1, n_terms + 1):
        n = 2 * k - 1
        result += (4 / np.pi) * np.sin(n * theta) / n
    return result


def main():
    theta = np.linspace(0, 2 * np.pi, 2000)

    fig, ax = plt.subplots(figsize=(9, 5), dpi=200)

    ax.plot(
        theta, square_wave(theta), color="#222", linewidth=2.2, label="方波（目標函數）"
    )

    colors = ["#9ecae1", "#3182bd", "#E63946"]
    for n_terms, color in zip([1, 3, 25], colors):
        ax.plot(
            theta,
            fourier_partial_sum(theta, n_terms),
            color=color,
            linewidth=1.6,
            label=f"取前 {n_terms} 項",
        )

    ax.set_xlabel(r"$\theta$", fontsize=12)
    ax.set_ylabel(r"$f(\theta)$", fontsize=12)
    ax.set_title("傅立葉級數逐項逼近方波：基底越多、細節越豐富", fontsize=13)
    ax.set_xlim(0, 2 * np.pi)
    ax.set_ylim(-1.6, 1.6)
    ax.set_xticks([0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi])
    ax.set_xticklabels(["0", r"$\pi/2$", r"$\pi$", r"$3\pi/2$", r"$2\pi$"])
    ax.axhline(0, color="#999", linewidth=0.6)
    ax.legend(loc="upper right", fontsize=10, framealpha=0.9)
    ax.grid(alpha=0.25)

    fig.savefig(OUT, dpi=200, bbox_inches="tight")
    print(f"saved -> {OUT}")


if __name__ == "__main__":
    main()
