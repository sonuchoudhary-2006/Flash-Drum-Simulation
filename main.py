import sys
import os

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

import numpy as np
from tabulate import tabulate

from config import ANTOINE_PARAMS, EXPERIMENT_DEFAULTS
from thermodynamics import (
    antoine_pressure,
    antoine_temperature,
    relative_volatility,
    bubble_point_temperature,
    dew_point_temperature,
    bubble_point_pressure,
    dew_point_pressure,
    generate_Txy_data,
    generate_Pxy_data,
    generate_xy_data,
)
from flash_drum import (
    flash_calculation,
    flash_sweep_temperature,
    flash_with_flows,
)
from plotting import (
    plot_Txy,
    plot_Pxy,
    plot_xy,
    plot_flash_sweep,
    plot_flash_drum_schematic,
)


HEADER = r"""
 _____ _        _    ____  _   _   ____  ____  _   _ __  __
|  ___| |      / \  / ___|| | | | |  _ \|  _ \| | | |  \/  |
| |_  | |     / _ \ \___ \| |_| | | | | | |_) | | | | |\/| |
|  _| | |___ / ___ \ ___) |  _  | | |_| |  _ <| |_| | |  | |
|_|   |_____/_/   \_\____/|_| |_| |____/|_| \_\\___/|_|  |_|

  VLE Simulation via Raoult's Law
  Antoine Equation  |  Rachford-Rice Algorithm
"""


def print_section(title):
    width = 72
    print(f"\n{'-' * width}")
    print(f"  {title}")
    print(f"{'-' * width}")


def print_available_components():
    print_section("Available Components (Antoine Database)")
    rows = []
    for name, p in ANTOINE_PARAMS.items():
        rows.append([
            name, f"{p['A']:.5f}", f"{p['B']:.3f}", f"{p['C']:.3f}",
            f"{p['MW']:.2f}", f"{p['T_range'][0]} to {p['T_range'][1]} C"
        ])
    print(tabulate(rows,
                   headers=["Component", "A", "B", "C", "MW (g/mol)", "Valid Range"],
                   tablefmt="grid", stralign="center"))


def get_user_input():
    print_available_components()

    print_section("System Configuration")

    print("\n  Select two components for the binary system:")
    components = list(ANTOINE_PARAMS.keys())
    for i, comp in enumerate(components):
        print(f"    [{i+1}] {comp}")

    while True:
        try:
            idx1 = int(input(f"\n  Component 1 (more volatile) [1-{len(components)}]: ")) - 1
            idx2 = int(input(f"  Component 2 (less volatile) [1-{len(components)}]: ")) - 1
            if 0 <= idx1 < len(components) and 0 <= idx2 < len(components) and idx1 != idx2:
                comp1 = components[idx1]
                comp2 = components[idx2]
                break
            print("  [X] Invalid selection. Try again.")
        except (ValueError, IndexError):
            print("  [X] Enter valid numbers.")

    while True:
        try:
            z1 = float(input(f"\n  Feed composition z1 ({comp1} mole fraction) [0-1]: "))
            if 0.0 < z1 < 1.0:
                break
            print("  [X] Must be between 0 and 1 (exclusive).")
        except ValueError:
            print("  [X] Enter a valid number.")

    while True:
        try:
            P = float(input("  Total pressure (mmHg) [e.g., 760]: "))
            if P > 0:
                break
            print("  [X] Pressure must be positive.")
        except ValueError:
            print("  ✗ Enter a valid number.")

    while True:
        try:
            T = float(input("  Flash temperature (°C): "))
            break
        except ValueError:
            print("  ✗ Enter a valid number.")

    while True:
        try:
            F = float(input("  Feed flow rate (mol/s) [e.g., 100]: "))
            if F > 0:
                break
            print("  [X] Flow rate must be positive.")
        except ValueError:
            print("  ✗ Enter a valid number.")

    return comp1, comp2, z1, P, T, F


def run_simulation(comp1, comp2, z1, P, T, F):
    print_section("Saturation Pressures at Flash Temperature")
    P1_sat = antoine_pressure(comp1, T)
    P2_sat = antoine_pressure(comp2, T)
    alpha = relative_volatility(comp1, comp2, T)

    sat_data = [
        [comp1, f"{P1_sat:.2f}", f"{antoine_temperature(comp1, P):.2f}"],
        [comp2, f"{P2_sat:.2f}", f"{antoine_temperature(comp2, P):.2f}"],
    ]
    print(tabulate(sat_data,
                   headers=["Component", "P_sat (mmHg) @ T_flash", "T_sat (°C) @ P_sys"],
                   tablefmt="fancy_grid", stralign="center"))
    print(f"\n  Relative Volatility (alpha_12) = {alpha:.4f}")

    print_section("Flash Calculation Results")
    result = flash_with_flows(comp1, comp2, z1, T, P, F)
    result["z1"] = z1

    flash_data = [
        ["Status", result["status"]],
        ["Temperature", f"{T:.2f} °C"],
        ["Pressure", f"{P:.2f} mmHg"],
        ["Bubble Point Temp", f"{result['T_bubble']:.2f} °C"],
        ["Dew Point Temp", f"{result['T_dew']:.2f} °C"],
        ["", ""],
        ["K1 (equilibrium ratio)", f"{result['K1']:.6f}"],
        ["K2 (equilibrium ratio)", f"{result['K2']:.6f}"],
        ["", ""],
        ["V/F (vapor fraction)", f"{result['V_F']:.6f}"],
        ["L/F (liquid fraction)", f"{result['L_F']:.6f}"],
        ["", ""],
        [f"x1 ({comp1} in liquid)", f"{result['x1']:.6f}"],
        [f"x2 ({comp2} in liquid)", f"{result['x2']:.6f}"],
        [f"y1 ({comp1} in vapor)", f"{result['y1']:.6f}"],
        [f"y2 ({comp2} in vapor)", f"{result['y2']:.6f}"],
    ]
    print(tabulate(flash_data, tablefmt="fancy_grid", stralign="left"))

    print_section("Material Balance")
    mb_data = [
        ["Feed (F)", f"{F:.2f}", f"{z1:.6f}", f"{1-z1:.6f}",
         f"{z1*F:.4f}", f"{(1-z1)*F:.4f}"],
        ["Vapor (V)", f"{result['V']:.2f}", f"{result['y1']:.6f}", f"{result['y2']:.6f}",
         f"{result['V_comp1']:.4f}", f"{result['V_comp2']:.4f}"],
        ["Liquid (L)", f"{result['L']:.2f}", f"{result['x1']:.6f}", f"{result['x2']:.6f}",
         f"{result['L_comp1']:.4f}", f"{result['L_comp2']:.4f}"],
    ]
    print(tabulate(mb_data,
                   headers=["Stream", "Flow (mol/s)",
                            f"{comp1} frac", f"{comp2} frac",
                            f"{comp1} flow", f"{comp2} flow"],
                   tablefmt="fancy_grid", stralign="center"))

    mb_check_1 = abs(result["V_comp1"] + result["L_comp1"] - z1 * F)
    mb_check_2 = abs(result["V_comp2"] + result["L_comp2"] - (1-z1) * F)
    mb_total = abs(result["V"] + result["L"] - F)

    print(f"\n  Material Balance Check:")
    print(f"    Total:  F - V - L = {mb_total:.2e} mol/s  {'[OK]' if mb_total < 1e-6 else '[X]'}")
    print(f"    {comp1}:  error = {mb_check_1:.2e}  {'[OK]' if mb_check_1 < 1e-6 else '[X]'}")
    print(f"    {comp2}:  error = {mb_check_2:.2e}  {'[OK]' if mb_check_2 < 1e-6 else '[X]'}")

    return result


def generate_plots(comp1, comp2, z1, P, T, F, result):
    print_section("Generating Phase Diagrams")

    output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(output_dir, exist_ok=True)

    print("\n  [1/5] T-xy Diagram...")
    Txy_data = generate_Txy_data(comp1, comp2, P, n_points=300)
    plot_Txy(Txy_data, comp1, comp2, P, flash_result=result,
             save_path=os.path.join(output_dir, "Txy_diagram.png"))

    print("  [2/5] P-xy Diagram...")
    Pxy_data = generate_Pxy_data(comp1, comp2, T, n_points=300)
    plot_Pxy(Pxy_data, comp1, comp2, T, flash_result=result,
             save_path=os.path.join(output_dir, "Pxy_diagram.png"))

    print("  [3/5] x-y Equilibrium Diagram...")
    xy_data = generate_xy_data(comp1, comp2, P, n_points=300)
    plot_xy(xy_data, comp1, comp2, P,
            save_path=os.path.join(output_dir, "xy_diagram.png"))

    print("  [4/5] Flash Drum Sweep Analysis...")
    T_range, sweep_results = flash_sweep_temperature(comp1, comp2, z1, P, n_points=300)
    plot_flash_sweep(T_range, sweep_results, comp1, comp2, z1, P,
                     save_path=os.path.join(output_dir, "flash_sweep.png"))

    print("  [5/5] Flash Drum Process Schematic...")
    plot_flash_drum_schematic(result, comp1, comp2, F,
                              save_path=os.path.join(output_dir, "flash_schematic.png"))

    print(f"\n  [OK] All plots saved to: {output_dir}")


def run_default():
    d = EXPERIMENT_DEFAULTS
    comp1, comp2 = d["system"]
    z1 = d["feed_composition"]
    P = d["pressure_mmHg"]
    T = d["temperature_C"]
    F = d["feed_flow"]

    print(f"\n  Running with defaults: {comp1}-{comp2}, z1={z1}, P={P} mmHg, T={T} C, F={F} mol/s")
    result = run_simulation(comp1, comp2, z1, P, T, F)
    generate_plots(comp1, comp2, z1, P, T, F, result)


def run_interactive():
    comp1, comp2, z1, P, T, F = get_user_input()
    result = run_simulation(comp1, comp2, z1, P, T, F)
    generate_plots(comp1, comp2, z1, P, T, F, result)


def main():
    print(HEADER)

    if len(sys.argv) > 1 and sys.argv[1] == "--default":
        run_default()
    else:
        print("  Select mode:")
        print("    [1] Interactive (choose components & conditions)")
        print("    [2] Default (Benzene-Toluene @ 760 mmHg)")

        choice = input("\n  Enter choice [1/2]: ").strip()
        if choice == "2":
            run_default()
        else:
            run_interactive()

    print(f"\n{'=' * 72}")
    print("  Simulation Complete")
    print(f"{'=' * 72}\n")


if __name__ == "__main__":
    main()
