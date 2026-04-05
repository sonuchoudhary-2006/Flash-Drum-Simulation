import numpy as np
from scipy.optimize import brentq
from thermodynamics import antoine_pressure, bubble_point_temperature, dew_point_temperature


def rachford_rice(V_F, z1, K1, K2):
    return z1 * (K1 - 1) / (1 + V_F * (K1 - 1)) + \
           (1 - z1) * (K2 - 1) / (1 + V_F * (K2 - 1))


def flash_calculation(comp1, comp2, z1, T_celsius, P_total):
    P1_sat = antoine_pressure(comp1, T_celsius)
    P2_sat = antoine_pressure(comp2, T_celsius)

    K1 = P1_sat / P_total
    K2 = P2_sat / P_total

    T_bubble, _ = bubble_point_temperature(comp1, comp2, z1, P_total)
    T_dew, _ = dew_point_temperature(comp1, comp2, z1, P_total)

    if T_celsius <= T_bubble:
        return {
            "status": "Subcooled Liquid",
            "V_F": 0.0,
            "L_F": 1.0,
            "x1": z1,
            "x2": 1.0 - z1,
            "y1": z1 * K1,
            "y2": (1.0 - z1) * K2,
            "K1": K1,
            "K2": K2,
            "T_bubble": T_bubble,
            "T_dew": T_dew,
            "T": T_celsius,
            "P": P_total,
        }

    if T_celsius >= T_dew:
        return {
            "status": "Superheated Vapor",
            "V_F": 1.0,
            "L_F": 0.0,
            "x1": z1 / K1,
            "x2": (1.0 - z1) / K2,
            "y1": z1,
            "y2": 1.0 - z1,
            "K1": K1,
            "K2": K2,
            "T_bubble": T_bubble,
            "T_dew": T_dew,
            "T": T_celsius,
            "P": P_total,
        }

    V_F = brentq(rachford_rice, 1e-10, 1.0 - 1e-10, args=(z1, K1, K2), xtol=1e-12)
    L_F = 1.0 - V_F

    x1 = z1 / (1 + V_F * (K1 - 1))
    x2 = (1 - z1) / (1 + V_F * (K2 - 1))
    y1 = K1 * x1
    y2 = K2 * x2

    return {
        "status": "Two-Phase (VLE)",
        "V_F": V_F,
        "L_F": L_F,
        "x1": x1,
        "x2": x2,
        "y1": y1,
        "y2": y2,
        "K1": K1,
        "K2": K2,
        "T_bubble": T_bubble,
        "T_dew": T_dew,
        "T": T_celsius,
        "P": P_total,
    }


def flash_sweep_temperature(comp1, comp2, z1, P_total, n_points=200):
    T_bubble, _ = bubble_point_temperature(comp1, comp2, z1, P_total)
    T_dew, _ = dew_point_temperature(comp1, comp2, z1, P_total)

    T_range = np.linspace(T_bubble - 5, T_dew + 5, n_points)
    results = []

    for T in T_range:
        res = flash_calculation(comp1, comp2, z1, T, P_total)
        res["T"] = T
        results.append(res)

    return T_range, results


def flash_with_flows(comp1, comp2, z1, T_celsius, P_total, F):
    result = flash_calculation(comp1, comp2, z1, T_celsius, P_total)

    V = result["V_F"] * F
    L = result["L_F"] * F

    result["F"] = F
    result["V"] = V
    result["L"] = L
    result["V_comp1"] = result["y1"] * V
    result["V_comp2"] = result["y2"] * V
    result["L_comp1"] = result["x1"] * L
    result["L_comp2"] = result["x2"] * L

    return result
