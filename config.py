ANTOINE_PARAMS = {
    "Benzene": {
        "A": 6.90565, "B": 1211.033, "C": 220.790,
        "Tc": 562.2, "Pc": 48.98, "MW": 78.11,
        "T_range": (8, 103),
    },
    "Toluene": {
        "A": 6.95464, "B": 1344.800, "C": 219.482,
        "Tc": 591.8, "Pc": 41.06, "MW": 92.14,
        "T_range": (6, 137),
    },
    "Ethanol": {
        "A": 8.11220, "B": 1592.864, "C": 226.184,
        "Tc": 513.9, "Pc": 61.48, "MW": 46.07,
        "T_range": (20, 93),
    },
    "Methanol": {
        "A": 8.08097, "B": 1582.271, "C": 239.726,
        "Tc": 512.6, "Pc": 80.96, "MW": 32.04,
        "T_range": (15, 84),
    },
    "Water": {
        "A": 8.07131, "B": 1730.630, "C": 233.426,
        "Tc": 647.1, "Pc": 220.64, "MW": 18.015,
        "T_range": (1, 100),
    },
    "n-Hexane": {
        "A": 6.87776, "B": 1171.530, "C": 224.366,
        "Tc": 507.4, "Pc": 30.12, "MW": 86.18,
        "T_range": (-25, 92),
    },
    "n-Heptane": {
        "A": 6.90253, "B": 1267.828, "C": 216.823,
        "Tc": 540.1, "Pc": 27.40, "MW": 100.20,
        "T_range": (-2, 127),
    },
    "Acetone": {
        "A": 7.02447, "B": 1161.0, "C": 224.0,
        "Tc": 508.1, "Pc": 47.01, "MW": 58.08,
        "T_range": (-20, 77),
    },
}

PLOT_STYLE = {
    "bg_color":       "#0a0e17",
    "fig_color":      "#0f1420",
    "grid_color":     "#1a2035",
    "text_color":     "#c8d6e5",
    "accent_1":       "#00d2ff",
    "accent_2":       "#ff6b35",
    "accent_3":       "#7c4dff",
    "accent_4":       "#00e676",
    "gradient_1":     "#0066ff",
    "gradient_2":     "#00ccff",
    "line_width":     2.5,
    "marker_size":    8,
    "font_family":    "monospace",
    "title_size":     16,
    "label_size":     13,
    "tick_size":      11,
    "legend_size":    11,
}

EXPERIMENT_DEFAULTS = {
    "system": ("Benzene", "Toluene"),
    "feed_composition": 0.5,
    "pressure_mmHg": 760.0,
    "temperature_C": 95.0,
    "feed_flow": 100.0,
    "n_points": 200,
}
