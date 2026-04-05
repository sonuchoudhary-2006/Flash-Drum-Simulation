import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
from matplotlib.patches import FancyBboxPatch
from config import PLOT_STYLE as S


def apply_style(ax, title, xlabel, ylabel):
    ax.set_facecolor(S["bg_color"])
    ax.set_title(title, color=S["text_color"], fontsize=S["title_size"],
                 fontweight="bold", fontfamily=S["font_family"], pad=15)
    ax.set_xlabel(xlabel, color=S["text_color"], fontsize=S["label_size"],
                  fontfamily=S["font_family"], labelpad=10)
    ax.set_ylabel(ylabel, color=S["text_color"], fontsize=S["label_size"],
                  fontfamily=S["font_family"], labelpad=10)
    ax.tick_params(colors=S["text_color"], labelsize=S["tick_size"])
    ax.grid(True, color=S["grid_color"], linestyle="--", linewidth=0.5, alpha=0.6)
    for spine in ax.spines.values():
        spine.set_color(S["grid_color"])
        spine.set_linewidth(0.8)


def style_legend(ax):
    legend = ax.legend(fontsize=S["legend_size"], facecolor=S["fig_color"],
                       edgecolor=S["grid_color"], labelcolor=S["text_color"],
                       loc="best", framealpha=0.9)
    return legend


def plot_Txy(Txy_data, comp1, comp2, P_total, flash_result=None, save_path=None):
    fig, ax = plt.subplots(figsize=(11, 7.5))
    fig.patch.set_facecolor(S["fig_color"])

    ax.fill_between(Txy_data["x1"], Txy_data["T_bubble"],
                    min(Txy_data["T_bubble"]) - 3,
                    alpha=0.15, color=S["accent_1"], label="_nolegend_")
    ax.fill_between(Txy_data["y1_dew"], Txy_data["T_dew"],
                    max(Txy_data["T_dew"]) + 3,
                    alpha=0.12, color=S["accent_2"], label="_nolegend_")

    ax.plot(Txy_data["x1"], Txy_data["T_bubble"],
            color=S["accent_1"], linewidth=S["line_width"] + 0.5,
            label=f"Bubble Point (Liquid)", zorder=5)
    ax.plot(Txy_data["y1_dew"], Txy_data["T_dew"],
            color=S["accent_2"], linewidth=S["line_width"] + 0.5,
            label=f"Dew Point (Vapor)", zorder=5)

    mid_idx = len(Txy_data["x1"]) // 2
    T_mid = (Txy_data["T_bubble"][mid_idx] + Txy_data["T_dew"][mid_idx]) / 2
    ax.text(Txy_data["x1"][mid_idx], T_mid, "  V + L\n  Region",
            color=S["text_color"], fontsize=12, fontweight="bold",
            fontfamily=S["font_family"], alpha=0.5, ha="center", va="center")

    T_liq_zone = min(Txy_data["T_bubble"]) + 1
    ax.text(0.5, T_liq_zone, "Liquid Phase",
            color=S["accent_1"], fontsize=10, fontfamily=S["font_family"],
            alpha=0.6, ha="center", va="bottom")

    T_vap_zone = max(Txy_data["T_dew"]) - 1
    ax.text(0.5, T_vap_zone, "Vapor Phase",
            color=S["accent_2"], fontsize=10, fontfamily=S["font_family"],
            alpha=0.6, ha="center", va="top")

    if flash_result and flash_result["status"] == "Two-Phase (VLE)":
        T_f = flash_result["T"]
        x1_f = flash_result["x1"]
        y1_f = flash_result["y1"]

        ax.plot([x1_f, y1_f], [T_f, T_f],
                color=S["accent_4"], linewidth=2, linestyle="--",
                zorder=6, alpha=0.8, label="Tie Line")
        ax.scatter([x1_f], [T_f], color=S["accent_1"], s=120,
                   zorder=7, edgecolors="white", linewidths=1.5, marker="o")
        ax.scatter([y1_f], [T_f], color=S["accent_2"], s=120,
                   zorder=7, edgecolors="white", linewidths=1.5, marker="D")

        z1 = flash_result.get("z1", (x1_f + y1_f) / 2)
        ax.scatter([z1], [T_f], color=S["accent_4"], s=150,
                   zorder=8, edgecolors="white", linewidths=2, marker="*")

        ax.annotate(f"x₁={x1_f:.3f}", (x1_f, T_f),
                    textcoords="offset points", xytext=(-15, -20),
                    color=S["accent_1"], fontsize=9, fontweight="bold",
                    fontfamily=S["font_family"])
        ax.annotate(f"y₁={y1_f:.3f}", (y1_f, T_f),
                    textcoords="offset points", xytext=(10, 12),
                    color=S["accent_2"], fontsize=9, fontweight="bold",
                    fontfamily=S["font_family"])

    apply_style(ax,
                f"T–xy Diagram  │  {comp1}(1) – {comp2}(2)  │  P = {P_total:.0f} mmHg",
                f"x₁, y₁  ({comp1} mole fraction)",
                "Temperature (°C)")
    ax.set_xlim(0, 1)
    style_legend(ax)

    plt.tight_layout(pad=2.0)
    if save_path:
        plt.savefig(save_path, dpi=200, bbox_inches="tight",
                    facecolor=S["fig_color"], edgecolor="none")
    plt.show()


def plot_Pxy(Pxy_data, comp1, comp2, T_celsius, flash_result=None, save_path=None):
    fig, ax = plt.subplots(figsize=(11, 7.5))
    fig.patch.set_facecolor(S["fig_color"])

    ax.fill_between(Pxy_data["x1"], Pxy_data["P_bubble"],
                    max(Pxy_data["P_bubble"]) + 20,
                    alpha=0.15, color=S["accent_1"])
    ax.fill_between(Pxy_data["y1_dew"], Pxy_data["P_dew"],
                    min(Pxy_data["P_dew"]) - 20,
                    alpha=0.12, color=S["accent_2"])

    ax.plot(Pxy_data["x1"], Pxy_data["P_bubble"],
            color=S["accent_1"], linewidth=S["line_width"] + 0.5,
            label="Bubble Point Curve", zorder=5)
    ax.plot(Pxy_data["y1_dew"], Pxy_data["P_dew"],
            color=S["accent_2"], linewidth=S["line_width"] + 0.5,
            label="Dew Point Curve", zorder=5)

    mid_idx = len(Pxy_data["x1"]) // 2
    P_mid = (Pxy_data["P_bubble"][mid_idx] + Pxy_data["P_dew"][mid_idx]) / 2
    ax.text(0.5, P_mid, "  V + L\n  Region",
            color=S["text_color"], fontsize=12, fontweight="bold",
            fontfamily=S["font_family"], alpha=0.5, ha="center", va="center")

    if flash_result and flash_result["status"] == "Two-Phase (VLE)":
        P_f = flash_result["P"]
        x1_f = flash_result["x1"]
        y1_f = flash_result["y1"]

        ax.plot([x1_f, y1_f], [P_f, P_f],
                color=S["accent_4"], linewidth=2, linestyle="--",
                zorder=6, alpha=0.8, label="Tie Line")
        ax.scatter([x1_f], [P_f], color=S["accent_1"], s=120,
                   zorder=7, edgecolors="white", linewidths=1.5)
        ax.scatter([y1_f], [P_f], color=S["accent_2"], s=120,
                   zorder=7, edgecolors="white", linewidths=1.5, marker="D")

    apply_style(ax,
                f"P–xy Diagram  │  {comp1}(1) – {comp2}(2)  │  T = {T_celsius:.1f} °C",
                f"x₁, y₁  ({comp1} mole fraction)",
                "Pressure (mmHg)")
    ax.set_xlim(0, 1)
    style_legend(ax)

    plt.tight_layout(pad=2.0)
    if save_path:
        plt.savefig(save_path, dpi=200, bbox_inches="tight",
                    facecolor=S["fig_color"], edgecolor="none")
    plt.show()


def plot_xy(xy_data, comp1, comp2, P_total, save_path=None):
    fig, ax = plt.subplots(figsize=(9, 9))
    fig.patch.set_facecolor(S["fig_color"])

    ax.plot([0, 1], [0, 1], color=S["grid_color"], linewidth=1.5,
            linestyle="--", label="y = x (45° line)", zorder=3, alpha=0.7)

    ax.fill_between(xy_data["x1"], xy_data["y1"], xy_data["x1"],
                    alpha=0.12, color=S["accent_3"])

    ax.plot(xy_data["x1"], xy_data["y1"],
            color=S["accent_3"], linewidth=S["line_width"] + 1,
            label="Equilibrium Curve", zorder=5)

    apply_style(ax,
                f"x–y Diagram  │  {comp1}(1) – {comp2}(2)  │  P = {P_total:.0f} mmHg",
                f"x₁  ({comp1} liquid mole fraction)",
                f"y₁  ({comp1} vapor mole fraction)")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_aspect("equal")
    style_legend(ax)

    plt.tight_layout(pad=2.0)
    if save_path:
        plt.savefig(save_path, dpi=200, bbox_inches="tight",
                    facecolor=S["fig_color"], edgecolor="none")
    plt.show()


def plot_flash_sweep(T_range, results, comp1, comp2, z1, P_total, save_path=None):
    fig, axes = plt.subplots(2, 2, figsize=(15, 11))
    fig.patch.set_facecolor(S["fig_color"])

    V_F_vals = [r["V_F"] for r in results]
    x1_vals = [r["x1"] for r in results]
    y1_vals = [r["y1"] for r in results]
    K1_vals = [r["K1"] for r in results]
    K2_vals = [r["K2"] for r in results]

    ax1 = axes[0, 0]
    ax1.plot(T_range, V_F_vals, color=S["accent_1"], linewidth=S["line_width"],
             label="V/F (Vapor fraction)")
    ax1.axhline(y=0, color=S["grid_color"], linewidth=0.8)
    ax1.axhline(y=1, color=S["grid_color"], linewidth=0.8)
    apply_style(ax1, "Vapor Fraction vs Temperature", "Temperature (°C)", "V/F")
    ax1.set_ylim(-0.05, 1.05)
    style_legend(ax1)

    ax2 = axes[0, 1]
    ax2.plot(T_range, x1_vals, color=S["accent_1"], linewidth=S["line_width"],
             label=f"x₁ ({comp1} in liquid)")
    ax2.plot(T_range, y1_vals, color=S["accent_2"], linewidth=S["line_width"],
             label=f"y₁ ({comp1} in vapor)")
    ax2.axhline(y=z1, color=S["accent_4"], linewidth=1.5, linestyle=":",
                label=f"z₁ = {z1:.3f} (feed)", alpha=0.7)
    apply_style(ax2, "Compositions vs Temperature", "Temperature (°C)", "Mole fraction")
    ax2.set_ylim(-0.05, 1.05)
    style_legend(ax2)

    ax3 = axes[1, 0]
    ax3.plot(T_range, K1_vals, color=S["accent_1"], linewidth=S["line_width"],
             label=f"K₁ ({comp1})")
    ax3.plot(T_range, K2_vals, color=S["accent_2"], linewidth=S["line_width"],
             label=f"K₂ ({comp2})")
    ax3.axhline(y=1.0, color=S["accent_4"], linewidth=1.5, linestyle=":",
                alpha=0.7, label="K = 1")
    apply_style(ax3, "K-values vs Temperature", "Temperature (°C)", "K = P_sat / P")
    style_legend(ax3)

    ax4 = axes[1, 1]
    L_F_vals = [r["L_F"] for r in results]
    ax4.stackplot(T_range, V_F_vals, L_F_vals,
                  colors=[S["accent_2"], S["accent_1"]],
                  alpha=0.6, labels=["Vapor (V/F)", "Liquid (L/F)"])
    apply_style(ax4, "Phase Split vs Temperature", "Temperature (°C)", "Fraction")
    style_legend(ax4)

    fig.suptitle(f"Flash Drum Analysis  │  {comp1}–{comp2}  │  z₁ = {z1:.3f}  │  P = {P_total:.0f} mmHg",
                 color=S["text_color"], fontsize=S["title_size"] + 2,
                 fontweight="bold", fontfamily=S["font_family"], y=1.02)

    plt.tight_layout(pad=2.0)
    if save_path:
        plt.savefig(save_path, dpi=200, bbox_inches="tight",
                    facecolor=S["fig_color"], edgecolor="none")
    plt.show()


def plot_flash_drum_schematic(result, comp1, comp2, F, save_path=None):
    fig, ax = plt.subplots(figsize=(14, 8))
    fig.patch.set_facecolor(S["fig_color"])
    ax.set_facecolor(S["bg_color"])
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 60)
    ax.axis("off")

    drum = FancyBboxPatch((35, 12), 30, 36, boxstyle="round,pad=2",
                           facecolor=S["fig_color"], edgecolor=S["accent_1"],
                           linewidth=2.5, zorder=3)
    ax.add_patch(drum)

    ax.annotate("", xy=(35, 30), xytext=(8, 30),
                arrowprops=dict(arrowstyle="-|>", color=S["accent_4"],
                                lw=2.5, mutation_scale=20))
    ax.text(5, 34, "FEED", color=S["accent_4"], fontsize=14, fontweight="bold",
            fontfamily=S["font_family"])
    ax.text(5, 27, f"F = {F:.1f} mol/s", color=S["text_color"], fontsize=10,
            fontfamily=S["font_family"])
    ax.text(5, 24, f"z₁ = {result['x1']:.4f}" if result['V_F'] == 0
            else f"z₁ = {result.get('z1', '—')}", color=S["text_color"],
            fontsize=10, fontfamily=S["font_family"])

    ax.annotate("", xy=(85, 45), xytext=(65, 45),
                arrowprops=dict(arrowstyle="-|>", color=S["accent_2"],
                                lw=2.5, mutation_scale=20))
    V = result["V_F"] * F
    ax.text(70, 52, "VAPOR", color=S["accent_2"], fontsize=14, fontweight="bold",
            fontfamily=S["font_family"])
    ax.text(70, 49, f"V = {V:.2f} mol/s", color=S["text_color"], fontsize=10,
            fontfamily=S["font_family"])
    ax.text(70, 46.5, f"y₁ = {result['y1']:.4f}", color=S["text_color"], fontsize=10,
            fontfamily=S["font_family"])

    ax.annotate("", xy=(85, 18), xytext=(65, 18),
                arrowprops=dict(arrowstyle="-|>", color=S["accent_1"],
                                lw=2.5, mutation_scale=20))
    L = result["L_F"] * F
    ax.text(70, 14, "LIQUID", color=S["accent_1"], fontsize=14, fontweight="bold",
            fontfamily=S["font_family"])
    ax.text(70, 11, f"L = {L:.2f} mol/s", color=S["text_color"], fontsize=10,
            fontfamily=S["font_family"])
    ax.text(70, 8.5, f"x₁ = {result['x1']:.4f}", color=S["text_color"], fontsize=10,
            fontfamily=S["font_family"])

    ax.text(50, 32, "FLASH\nDRUM", color=S["accent_3"], fontsize=18,
            fontweight="bold", fontfamily=S["font_family"],
            ha="center", va="center", zorder=5)
    ax.text(50, 25, f"T = {result['T']:.1f} °C\nP = {result['P']:.0f} mmHg",
            color=S["text_color"], fontsize=11, fontfamily=S["font_family"],
            ha="center", va="center", zorder=5)

    ax.text(50, 56, f"Flash Drum Schematic  │  {comp1}(1) – {comp2}(2)",
            color=S["text_color"], fontsize=S["title_size"], fontweight="bold",
            fontfamily=S["font_family"], ha="center")

    status_color = S["accent_4"] if result["status"] == "Two-Phase (VLE)" else S["accent_2"]
    ax.text(50, 5, f"Status: {result['status']}  │  V/F = {result['V_F']:.4f}  │  L/F = {result['L_F']:.4f}",
            color=status_color, fontsize=12, fontweight="bold",
            fontfamily=S["font_family"], ha="center",
            bbox=dict(boxstyle="round,pad=0.5", facecolor=S["fig_color"],
                      edgecolor=status_color, alpha=0.8))

    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=200, bbox_inches="tight",
                    facecolor=S["fig_color"], edgecolor="none")
    plt.show()
