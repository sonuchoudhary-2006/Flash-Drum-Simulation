import numpy as np
from scipy.optimize import brentq
from config import ANTOINE_PARAMS


def antoine_pressure(component, T_celsius):
    params = ANTOINE_PARAMS[component]
    A, B, C = params["A"], params["B"], params["C"]
    log_P = A - B / (C + T_celsius)
    return 10.0 ** log_P


def antoine_temperature(component, P_mmHg):
    params = ANTOINE_PARAMS[component]
    A, B, C = params["A"], params["B"], params["C"]
    return B / (A - np.log10(P_mmHg)) - C


def relative_volatility(comp1, comp2, T_celsius):
    P1_sat = antoine_pressure(comp1, T_celsius)
    P2_sat = antoine_pressure(comp2, T_celsius)
    return P1_sat / P2_sat


def bubble_point_temperature(comp1, comp2, x1, P_total, T_guess=80.0):
    x2 = 1.0 - x1

    def objective(T):
        P1_sat = antoine_pressure(comp1, T)
        P2_sat = antoine_pressure(comp2, T)
        return x1 * P1_sat + x2 * P2_sat - P_total

    T_low = antoine_temperature(comp2, P_total) - 10
    T_high = antoine_temperature(comp1, P_total) + 10

    try:
        T_bubble = brentq(objective, T_low, T_high, xtol=1e-8)
    except ValueError:
        T_bubble = brentq(objective, 0, 300, xtol=1e-8)

    P1_sat = antoine_pressure(comp1, T_bubble)
    y1 = x1 * P1_sat / P_total

    return T_bubble, y1


def dew_point_temperature(comp1, comp2, y1, P_total):
    y2 = 1.0 - y1

    def objective(T):
        P1_sat = antoine_pressure(comp1, T)
        P2_sat = antoine_pressure(comp2, T)
        return y1 / P1_sat + y2 / P2_sat - 1.0 / P_total

    T_low = antoine_temperature(comp2, P_total) - 10
    T_high = antoine_temperature(comp1, P_total) + 10

    try:
        T_dew = brentq(objective, T_low, T_high, xtol=1e-8)
    except ValueError:
        T_dew = brentq(objective, 0, 300, xtol=1e-8)

    P1_sat = antoine_pressure(comp1, T_dew)
    x1 = y1 * P_total / P1_sat

    return T_dew, x1


def bubble_point_pressure(comp1, comp2, x1, T_celsius):
    x2 = 1.0 - x1
    P1_sat = antoine_pressure(comp1, T_celsius)
    P2_sat = antoine_pressure(comp2, T_celsius)

    P_bubble = x1 * P1_sat + x2 * P2_sat
    y1 = x1 * P1_sat / P_bubble

    return P_bubble, y1


def dew_point_pressure(comp1, comp2, y1, T_celsius):
    y2 = 1.0 - y1
    P1_sat = antoine_pressure(comp1, T_celsius)
    P2_sat = antoine_pressure(comp2, T_celsius)

    P_dew = 1.0 / (y1 / P1_sat + y2 / P2_sat)
    x1 = y1 * P_dew / P1_sat

    return P_dew, x1


def generate_Txy_data(comp1, comp2, P_total, n_points=200):
    x1_vals = np.linspace(0.0, 1.0, n_points)
    T_bubble_vals = np.zeros(n_points)
    y1_vals = np.zeros(n_points)
    T_dew_vals = np.zeros(n_points)

    for i, x1 in enumerate(x1_vals):
        T_b, y1 = bubble_point_temperature(comp1, comp2, x1, P_total)
        T_bubble_vals[i] = T_b
        y1_vals[i] = y1

    y1_range = np.linspace(0.0, 1.0, n_points)
    for i, y1 in enumerate(y1_range):
        T_d, _ = dew_point_temperature(comp1, comp2, y1, P_total)
        T_dew_vals[i] = T_d

    return {
        "x1": x1_vals,
        "y1": y1_vals,
        "T_bubble": T_bubble_vals,
        "y1_dew": y1_range,
        "T_dew": T_dew_vals,
    }


def generate_Pxy_data(comp1, comp2, T_celsius, n_points=200):
    x1_vals = np.linspace(0.0, 1.0, n_points)
    P_bubble_vals = np.zeros(n_points)
    y1_bubble_vals = np.zeros(n_points)
    P_dew_vals = np.zeros(n_points)

    for i, x1 in enumerate(x1_vals):
        P_b, y1 = bubble_point_pressure(comp1, comp2, x1, T_celsius)
        P_bubble_vals[i] = P_b
        y1_bubble_vals[i] = y1

    y1_range = np.linspace(0.0, 1.0, n_points)
    for i, y1 in enumerate(y1_range):
        P_d, _ = dew_point_pressure(comp1, comp2, y1, T_celsius)
        P_dew_vals[i] = P_d

    return {
        "x1": x1_vals,
        "y1": y1_bubble_vals,
        "P_bubble": P_bubble_vals,
        "y1_dew": y1_range,
        "P_dew": P_dew_vals,
    }


def generate_xy_data(comp1, comp2, P_total, n_points=200):
    x1_vals = np.linspace(0.0, 1.0, n_points)
    y1_vals = np.zeros(n_points)

    for i, x1 in enumerate(x1_vals):
        _, y1 = bubble_point_temperature(comp1, comp2, x1, P_total)
        y1_vals[i] = y1

    return {"x1": x1_vals, "y1": y1_vals}
