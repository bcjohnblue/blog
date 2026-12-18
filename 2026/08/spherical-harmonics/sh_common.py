#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
實數球諧函數（Cartesian 形式，ℓ = 0 到 4），供本目錄其他繪圖腳本共用
輸入為單位向量的三個分量 x, y, z（可為 numpy 陣列）
"""

import numpy as np


def real_sh(l, m, x, y, z):
    """實數球諧函數 Y_{l,m}(x, y, z)，l = 0..4"""
    if l == 0:
        return 0.282095 * np.ones_like(z)
    if l == 1:
        return {
            -1: 0.488603 * y,
            0: 0.488603 * z,
            1: 0.488603 * x,
        }[m]
    if l == 2:
        return {
            -2: 1.092548 * x * y,
            -1: 1.092548 * y * z,
            0: 0.315392 * (3 * z**2 - 1),
            1: 1.092548 * x * z,
            2: 0.546274 * (x**2 - y**2),
        }[m]
    if l == 3:
        return {
            -3: 0.590044 * y * (3 * x**2 - y**2),
            -2: 2.890611 * x * y * z,
            -1: 0.457046 * y * (5 * z**2 - 1),
            0: 0.373176 * z * (5 * z**2 - 3),
            1: 0.457046 * x * (5 * z**2 - 1),
            2: 1.445306 * z * (x**2 - y**2),
            3: 0.590044 * x * (x**2 - 3 * y**2),
        }[m]
    if l == 4:
        return {
            -4: 2.503343 * x * y * (x**2 - y**2),
            -3: 1.770131 * y * z * (3 * x**2 - y**2),
            -2: 0.946175 * x * y * (7 * z**2 - 1),
            -1: 0.669047 * y * z * (7 * z**2 - 3),
            0: 0.105786 * (35 * z**4 - 30 * z**2 + 3),
            1: 0.669047 * x * z * (7 * z**2 - 3),
            2: 0.473087 * (x**2 - y**2) * (7 * z**2 - 1),
            3: 1.770131 * x * z * (x**2 - 3 * y**2),
            4: 0.625836 * (x**4 - 6 * x**2 * y**2 + y**4),
        }[m]
    raise ValueError(f"unsupported l={l}")


def sphere_grid(n_theta=90, n_phi=180):
    """回傳球面網格的 (theta, phi, x, y, z)"""
    theta = np.linspace(0, np.pi, n_theta)  # 極角，0 = 北極
    phi = np.linspace(0, 2 * np.pi, n_phi)
    theta, phi = np.meshgrid(theta, phi, indexing="ij")
    x = np.sin(theta) * np.cos(phi)
    y = np.sin(theta) * np.sin(phi)
    z = np.cos(theta)
    return theta, phi, x, y, z
