#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
球面面積元素 dω = sinθ dθ dφ 的幾何說明
左圖（3D）：小塊面積的兩個邊
  - 沿經線（緯度方向）走 dθ：經線是半徑 1 的大圓，弧長 = 1 × dθ = dθ
  - 沿緯圈（經度方向）走 dφ：緯圈是半徑 sinθ 的小圓，弧長 = sinθ × dφ
右圖（從 z 軸俯視）：把緯圈攤成平面圓，用「弧長 = 半徑 × 圓心角」直接看出 sinθ dφ
  並對照赤道（半徑 1）上同樣 dφ 掃出的弧長，凸顯 sinθ 這個因子
搭配文章：球諧函數 (1) - 定義與直觀理解（正交歸一性）
"""

from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = ["Arial Unicode MS", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

POST_DIR = Path(__file__).resolve().parents[4] / "source/_posts/2026/08/spherical-harmonics-definition"
OUT = POST_DIR / "sh_area_element.png"

PATCH_COLOR = "#E63946"
LAT_COLOR = "#457B9D"       # 緯圈與半徑 sinθ
EDGE_TH_COLOR = "#7B2CBF"   # dθ 的邊（紫）
EDGE_PH_COLOR = "#2A9D8F"   # sinθ dφ 的邊
EQ_COLOR = "#9AA5B1"        # 赤道（對照）
SPHERE_COLOR = "#DDE3EA"

THETA = np.deg2rad(50)      # 小塊下緣所在的緯度（= 圖中標注的 θ）
DTHETA = np.deg2rad(24)     # 為了看得清楚，dθ、dφ 都畫得比較大
PHI0 = np.deg2rad(0)
DPHI = np.deg2rad(46)
R_LAT = np.sin(THETA)       # 緯圈半徑 = sinθ

ELEV, AZIM = 20, -45


def sph(theta, phi):
    """球座標 -> 直角座標（單位球）"""
    return (
        np.sin(theta) * np.cos(phi),
        np.sin(theta) * np.sin(phi),
        np.cos(theta),
    )


def panel_sphere(ax):
    th0, th1 = THETA - DTHETA, THETA
    ph1 = PHI0 + DPHI
    ph_mid = PHI0 + DPHI / 2
    zc = np.cos(THETA)

    # --- 半透明球面 + 經緯線 ---
    t = np.linspace(0, np.pi, 60)
    p = np.linspace(0, 2 * np.pi, 120)
    T, P = np.meshgrid(t, p, indexing="ij")
    ax.plot_surface(*sph(T, P), color=SPHERE_COLOR, alpha=0.35,
                    linewidth=0, antialiased=True, shade=False, zorder=0)
    for phi0 in np.linspace(0, 2 * np.pi, 13)[:-1]:
        ax.plot(*sph(t, np.full_like(t, phi0)), color="#B9C4CF", linewidth=0.5, zorder=1)
    for theta0 in np.linspace(0, np.pi, 9)[1:-1]:
        ax.plot(*sph(np.full_like(p, theta0), p), color="#B9C4CF", linewidth=0.5, zorder=1)

    # --- z 軸 ---
    ax.plot([0, 0], [0, 0], [-1.1, 1.18], color="#555", linewidth=1.1, zorder=2)
    ax.text(0.20, -0.20, 1.20, "$z$", fontsize=15, color="#555", ha="center")

    # --- 緯圈（θ 這一圈）+ 半徑 sinθ + 圍出 dφ 的兩條半徑 ---
    pp = np.linspace(0, 2 * np.pi, 200)
    ax.plot(*sph(np.full_like(pp, THETA), pp), color=LAT_COLOR,
            linewidth=1.5, linestyle=(0, (5, 3)), zorder=3)
    for ph in (PHI0, ph1):
        ex, ey, ez = sph(THETA, ph)
        ax.plot([0, ex], [0, ey], [zc, ez], color=LAT_COLOR, linewidth=1.5, zorder=4)
    mx, my, mz = sph(THETA, ph_mid)
    ax.text(mx * 0.34, my * 0.34, zc + 0.17, r"$\sin\theta$",
            fontsize=16, color=LAT_COLOR, ha="center")
    ax.text(-1.02, -0.30, 0.74, "緯圈（半徑 $\\sin\\theta$）",
            fontsize=12.5, color=LAT_COLOR)

    # --- θ 角：從 z 軸量到緯圈 ---
    ax.plot([0, mx], [0, my], [0, mz], color="#555", linewidth=1.0,
            linestyle=":", zorder=4)
    arc = np.linspace(0, THETA, 40)
    r = 0.42
    ax.plot(r * np.sin(arc) * np.cos(ph_mid), r * np.sin(arc) * np.sin(ph_mid),
            r * np.cos(arc), color="#555", linewidth=1.3, zorder=4)
    bis = np.array(sph(THETA / 2, ph_mid)) * (r + 0.14)
    ax.text(*bis, r"$\theta$", fontsize=17, color="#555", ha="center", va="center")

    # --- 小塊面積 ---
    T2, P2 = np.meshgrid(np.linspace(th0, th1, 12),
                         np.linspace(PHI0, ph1, 12), indexing="ij")
    ax.plot_surface(*sph(T2, P2), color=PATCH_COLOR, alpha=0.85,
                    linewidth=0, antialiased=True, shade=False, zorder=6)

    # --- 邊 1：沿經線走 dθ（經線是半徑 1 的大圓 -> 弧長 = dθ）---
    tt = np.linspace(th0, th1, 40)
    ax.plot(*sph(tt, np.full_like(tt, ph1)), color=EDGE_TH_COLOR,
            linewidth=3.6, zorder=9)
    e1 = np.array(sph(th0 + DTHETA / 2, ph1)) * 1.12
    ax.text(e1[0] + 0.06, e1[1] + 0.22, e1[2] + 0.06, r"$d\theta$",
            fontsize=18, color=EDGE_TH_COLOR, va="center")

    # --- 邊 2：沿緯圈走 dφ（弧長 = sinθ dφ）---
    pp2 = np.linspace(PHI0, ph1, 40)
    ax.plot(*sph(np.full_like(pp2, THETA), pp2), color=EDGE_PH_COLOR,
            linewidth=3.8, zorder=10)
    e2 = np.array(sph(THETA, ph_mid))
    ax.text(e2[0] + 0.16, e2[1] + 0.02, e2[2] - 0.30, r"$\sin\theta\, d\phi$",
            fontsize=18, color=EDGE_PH_COLOR, ha="center")

    ax.text2D(0.56, 0.50, "經線是半徑 $1$ 的大圓\n$\\Rightarrow$ 弧長 $= 1 \\times d\\theta = d\\theta$",
              transform=ax.transAxes, fontsize=12.5, color=EDGE_TH_COLOR,
              ha="left", va="top")
    ax.set_title("球面上的一小塊面積", fontsize=15, pad=16)
    ax.set_box_aspect([1, 1, 1], zoom=1.3)
    ax.set_xlim(-0.85, 0.85)
    ax.set_ylim(-0.85, 0.85)
    ax.set_zlim(-0.85, 0.85)
    ax.set_axis_off()
    ax.view_init(elev=ELEV, azim=AZIM)


def panel_topview(ax):
    ph1 = PHI0 + DPHI
    ph_mid = PHI0 + DPHI / 2
    a = np.linspace(PHI0, ph1, 60)
    full = np.linspace(0, 2 * np.pi, 400)

    # --- 赤道（半徑 1）作為對照 ---
    ax.plot(np.cos(full), np.sin(full), color=EQ_COLOR, linewidth=1.2,
            linestyle=(0, (5, 4)))
    ax.plot(np.cos(a), np.sin(a), color=EQ_COLOR, linewidth=3.4)
    ax.text(0.48, 1.14, "赤道上的弧長 $= 1 \\times d\\phi = d\\phi$", fontsize=13,
            color="#6B7684", ha="center", va="center")

    # --- 緯圈（半徑 sinθ）---
    ax.plot(R_LAT * np.cos(full), R_LAT * np.sin(full), color=LAT_COLOR,
            linewidth=1.5, linestyle=(0, (5, 3)))
    ax.plot(R_LAT * np.cos(a), R_LAT * np.sin(a), color=EDGE_PH_COLOR, linewidth=4.2)
    ax.text(R_LAT * 0.52 * np.cos(ph_mid), R_LAT * 0.52 * np.sin(ph_mid) + 0.14,
            "$\\sin\\theta\\, d\\phi$", fontsize=19, color=EDGE_PH_COLOR,
            ha="center", va="center")

    # --- 圍出 dφ 的兩條半徑 + 圓心角 + 半徑 sinθ ---
    for ph in (PHI0, ph1):
        ax.plot([0, np.cos(ph)], [0, np.sin(ph)], color="#8B96A3", linewidth=1.2)
    ax.plot([0, R_LAT * np.cos(PHI0)], [0, R_LAT * np.sin(PHI0)],
            color=LAT_COLOR, linewidth=2.4)
    ax.text(R_LAT * 0.55, -0.10, r"$\sin\theta$", fontsize=17,
            color=LAT_COLOR, ha="center", va="top")
    ra = 0.20
    ax.plot(ra * np.cos(a), ra * np.sin(a), color="#555", linewidth=1.3)
    ax.text(0.31 * np.cos(ph_mid), 0.31 * np.sin(ph_mid), r"$d\phi$",
            fontsize=17, color="#555", ha="center", va="center")
    ax.plot([0], [0], "o", color="#555", markersize=5)
    ax.text(-0.04, -0.06, "$z$ 軸", fontsize=12.5, color="#555", ha="right", va="top")

    # --- 弧長公式 ---
    ax.text(0.15, -1.24, "弧長 $=$ 半徑 $\\times$ 圓心角",
            fontsize=16, color="#333", ha="center")

    ax.set_title("從 $z$ 軸往下看：緯圈是半徑 $\\sin\\theta$ 的圓", fontsize=15, pad=16)
    ax.set_aspect("equal")
    ax.set_xlim(-1.15, 1.30)
    ax.set_ylim(-1.42, 1.25)
    ax.set_axis_off()


def main():
    fig = plt.figure(figsize=(13.8, 6.0), dpi=200)
    panel_sphere(fig.add_subplot(1, 2, 1, projection="3d"))
    panel_topview(fig.add_subplot(1, 2, 2))

    fig.text(0.5, 0.045,
             r"$d\omega = d\theta \times \sin\theta\, d\phi"
             r" = \sin\theta\, d\theta\, d\phi$",
             fontsize=20, ha="center")
    fig.subplots_adjust(left=0.0, right=0.99, top=1.0, bottom=0.12, wspace=0.02)
    fig.savefig(OUT, dpi=200, bbox_inches="tight")
    print(f"saved -> {OUT}")


if __name__ == "__main__":
    main()
