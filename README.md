# Flash Drum VLE Simulation — Raoult's Law

A complete vapor-liquid equilibrium (VLE) simulation for binary mixtures using **Raoult's Law**, the **Antoine equation**, and the **Rachford-Rice algorithm**.

Built for chemical engineering students to demonstrate computational thermodynamics.

---

## Project Structure

```
flash-drum/
├── config.py            # Antoine parameters, plot styling, defaults
├── thermodynamics.py    # Core VLE engine (Antoine, bubble/dew point)
├── flash_drum.py        # Rachford-Rice flash calculation
├── plotting.py          # Phase diagram & schematic generation
├── main.py              # Entry point (interactive + default mode)
├── requirements.txt     # Dependencies
└── output/              # Generated plots (auto-created)
```

---

## Theoretical Background

### Antoine Equation
```
log₁₀(P_sat) = A - B / (C + T)
```
Where `P_sat` is in mmHg and `T` is in °C.

### Raoult's Law (Ideal Mixtures)
```
P_total = Σ xᵢ · Pᵢ_sat(T)
yᵢ = xᵢ · Pᵢ_sat(T) / P_total
```

### Rachford-Rice Equation
```
Σ zᵢ(Kᵢ - 1) / [1 + (V/F)(Kᵢ - 1)] = 0
```
Where `Kᵢ = Pᵢ_sat / P_total`

---

## Setup

```bash
pip install -r requirements.txt
```

## Run

**Interactive mode** (choose components, conditions):
```bash
python main.py
```

**Default mode** (Benzene-Toluene at 760 mmHg):
```bash
python main.py --default
```

---

## Available Components

| Component | MW (g/mol) | Valid Range (°C) |
|-----------|-----------|------------------|
| Benzene   | 78.11     | 8 – 103          |
| Toluene   | 92.14     | 6 – 137          |
| Ethanol   | 46.07     | 20 – 93          |
| Methanol  | 32.04     | 15 – 84          |
| Water     | 18.015    | 1 – 100          |
| n-Hexane  | 86.18     | -25 – 92         |
| n-Heptane | 100.20    | -2 – 127         |
| Acetone   | 58.08     | -20 – 77         |

---

## Output

The simulation generates **5 publication-quality plots**, saved as PNG files in the `output/` directory.

### 1. T-xy Diagram
Temperature vs composition at constant pressure.

![T-xy Diagram](output/Txy_diagram.png)

### 2. P-xy Diagram
Pressure vs composition at constant temperature.

![P-xy Diagram](output/Pxy_diagram.png)

### 3. x-y Equilibrium Diagram
Equilibrium curve with 45° reference line.

![x-y Diagram](output/xy_diagram.png)

### 4. Flash Drum Sweep Analysis
V/F, compositions, K-values vs temperature.

![Flash Sweep](output/flash_sweep.png)

### 5. Flash Drum Process Schematic
Flash drum with material balance streams.

![Flash Schematic](output/flash_schematic.png)

---

## Key Features

- Bubble point & dew point calculations (temperature and pressure)
- Two-phase detection (subcooled / VLE / superheated)
- Complete material balance with component flows
- Relative volatility computation
- Temperature sweep analysis
- Dark-themed, publication-ready visualizations
- 8-component Antoine database

---

## Assumptions

- Ideal liquid and vapor phases (Raoult's Law)
- Binary system only
- Antoine equation valid within listed temperature ranges
- Steady-state adiabatic flash operation
