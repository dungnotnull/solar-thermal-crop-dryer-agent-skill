# Drying Kinetics Reference

> Domain knowledge reference for crop drying kinetics modeling
> Last updated: 2026-07-16

## Overview

This reference provides drying kinetics models, parameters, and calculation methods used in the `sub-core-analysis` skill for solar thermal crop dryer design.

## Moisture Content Definitions

### Wet Basis (wb)

```
M_wb = (m_water / m_total) × 100%
```
Where:
- M_wb = Moisture content wet basis (%)
- m_water = Mass of water (kg)
- m_total = Total mass including water (kg)

### Dry Basis (db)

```
M_db = (m_water / m_dry_matter) × 100%
```
Where:
- M_db = Moisture content dry basis (%)
- m_dry_matter = Mass of dry matter (kg)

**Conversion:**
```
M_db = M_wb / (1 - M_wb)
M_wb = M_db / (1 + M_db)
```

## Drying Rate

### Instantaneous Drying Rate

```
dM/dt = -k × (M - M_eq)
```
Where:
- dM/dt = Drying rate (kg water/kg dry matter·s)
- k = Drying rate constant (s⁻¹)
- M = Moisture content (dry basis)
- M_eq = Equilibrium moisture content (dry basis)

### Dimensionless Moisture Ratio

```
MR = (M - M_eq) / (M_initial - M_eq)
```

## Thin-Layer Drying Models

### Page Model (Most Common)

```
MR = exp(-k × t^n)
```
Where:
- MR = Moisture ratio
- k = Drying rate constant (s⁻¹)
- n = Model exponent (dimensionless)
- t = Time (s)

**Advantages:**
- Fits most agricultural products
- Simple parameters with physical meaning
- Wide acceptance in literature

### Henderson-Pabis Model

```
MR = a × exp(-k × t)
```
Where:
- a = Model coefficient (dimensionless)
- k = Drying rate constant (s⁻¹)

**Applications:**
- Suitable for constant drying rate period
- Good for initial drying stages

### Lewis Model (Newton Model)

```
MR = exp(-k × t)
```
Where:
- k = Drying rate constant (s⁻¹)

**Applications:**
- Simplified form of Henderson-Pabis (a=1)
- Useful for rough estimates

### Two-Term Model

```
MR = a × exp(-k₁ × t) + b × exp(-k₂ × t)
```
Where:
- a, b = Model coefficients
- k₁, k₂ = Drying rate constants for different periods

**Applications:**
- Captures both constant and falling rate periods
- Better fit for complex drying behavior

## Model Parameters by Crop

### Grains

| Crop | Model | k (min⁻¹) | n | M_eq (% db) |
|------|-------|----------|---|-------------|
| Rice | Page | 0.05-0.15 | 1.2-1.8 | 8-12 |
| Wheat | Page | 0.08-0.20 | 1.0-1.5 | 10-15 |
| Corn | Page | 0.06-0.18 | 1.1-1.6 | 9-13 |
| Soybean | Page | 0.04-0.12 | 1.3-2.0 | 7-10 |

### Fruits

| Crop | Model | k (min⁻¹) | n | M_eq (% db) |
|------|-------|----------|---|-------------|
| Mango | Page | 0.02-0.08 | 1.2-1.7 | 10-15 |
| Banana | Page | 0.03-0.10 | 1.1-1.5 | 12-18 |
| Apple | Henderson-Pabis | 0.01-0.05 | - | 15-20 |
| Papaya | Page | 0.02-0.09 | 1.0-1.4 | 12-16 |

### Vegetables

| Crop | Model | k (min⁻¹) | n | M_eq (% db) |
|------|-------|----------|---|-------------|
| Tomato | Page | 0.04-0.12 | 1.0-1.4 | 8-12 |
| Onion | Page | 0.05-0.15 | 1.1-1.6 | 6-10 |
| Potato | Two-term | k₁=0.08, k₂=0.02 | - | 10-15 |

### Herbs & Spices

| Crop | Model | k (min⁻¹) | n | M_eq (% db) |
|------|-------|----------|---|-------------|
| Basil | Page | 0.06-0.18 | 0.9-1.3 | 5-8 |
| Mint | Page | 0.05-0.15 | 1.0-1.4 | 6-10 |
| Ginger | Henderson-Pabis | 0.02-0.08 | - | 8-12 |
| Turmeric | Page | 0.03-0.10 | 1.1-1.5 | 7-11 |

## Temperature Dependence

### Arrhenius Equation for k

```
k = k₀ × exp(-E_a / (R × T_abs))
```
Where:
- k = Drying rate constant at temperature T
- k₀ = Pre-exponential factor (s⁻¹)
- E_a = Activation energy (J/mol)
- R = Universal gas constant (8.314 J/mol·K)
- T_abs = Absolute temperature (K)

**Simplified Form (Q₁₀):**
```
k₂ = k₁ × Q₁₀^((T₂ - T₁) / 10)
```
Where:
- Q₁₀ = Temperature coefficient (typically 1.8-2.2)

## Equilibrium Moisture Content

### Modified Henderson Equation

```
M_eq = [(ln(1 - RH) / (-A × (T + C))]^(1/B)
```
Where:
- M_eq = Equilibrium moisture content (% db)
- RH = Relative humidity (decimal)
- T = Temperature (°C)
- A, B, C = Product-specific constants

### Typical Values by Crop Class

| Crop Class | A | B | C |
|------------|---|---|---|
| Starchy | 0.0002 | 2.0 | 50 |
| Oilseeds | 0.0003 | 1.8 | 45 |
| High-protein | 0.0004 | 2.2 | 55 |

## Drying Time Estimation

### From Page Model

Rearranging the Page model:
```
t_dry = [(-ln(MR_target)) / k]^(1/n)
```
Where:
- t_dry = Time to reach target moisture (s)
- MR_target = Target moisture ratio
- k, n = Page model parameters

### Example Calculation

**Given:**
- Initial moisture: 25% wb → 33% db
- Target moisture: 12% wb → 14% db
- Equilibrium moisture: 10% db
- Drying temperature: 55°C
- Page parameters: k = 0.10 min⁻¹, n = 1.3

**Calculation:**
```
MR_target = (14 - 10) / (33 - 10) = 0.174
t_dry = [(-ln(0.174)) / 0.10]^(1/1.3)
t_dry = [1.75 / 0.10]^(0.77)
t_dry = 17.5^0.77 = 8.5 hours
```

## Effective Moisture Diffusivity

### Fick's Second Law Solution

```
MR = (8/π²) × exp(-π² × D_eff × t / L²)
```
Where:
- D_eff = Effective moisture diffusivity (m²/s)
- L = Half-thickness of slab (m)
- t = Time (s)

### Typical D_eff Values

| Crop | Temperature (°C) | D_eff (m²/s) |
|------|------------------|--------------|
| Rice | 50 | 1.5 × 10⁻¹⁰ |
| Wheat | 60 | 2.0 × 10⁻¹⁰ |
| Apple | 55 | 1.2 × 10⁻⁹ |
| Carrot | 65 | 2.5 × 10⁻⁹ |

## Quality Considerations

### Critical Moisture Contents

| Quality Factor | Critical Moisture | Effect |
|----------------|------------------|--------|
| Case hardening | <15% wb (fruits) | Hard outer layer, moisture trapped |
| Cracking | <12% wb (grains) | Structural damage |
| Nutrient loss | Prolonged >60°C | Vitamin degradation |
| Color | Variable | Enzymatic vs non-enzymatic browning |

### Drying Rate vs Quality Trade-off

**Guidelines:**
- Too fast: Case hardening, cracking
- Too slow: Microbial growth, nutrient loss
- Optimal: Balance based on crop characteristics

## Calculation Examples

### Example 1: Basic Drying Time

**Problem:** Calculate drying time for rice from 25% wb to 13% wb at 55°C.

**Given:**
- Page model: k = 0.12 min⁻¹, n = 1.4
- M_eq = 10% db

**Solution:**
```
M_initial = 0.25 / (1 - 0.25) = 0.333 (33.3% db)
M_target = 0.13 / (1 - 0.13) = 0.149 (14.9% db)
MR = (14.9 - 10) / (33.3 - 10) = 0.21
t = [(-ln(0.21)) / 0.12]^(1/1.4) = 6.2 hours
```

### Example 2: Temperature Effect

**Problem:** How does drying time change when temperature increases from 50°C to 60°C?

**Given:**
- k₁ = 0.08 min⁻¹ at 50°C
- Q₁₀ = 2.0
- n = 1.4
- Target MR = 0.2

**Solution:**
```
k₂ = 0.08 × 2.0^((60 - 50) / 10) = 0.16 min⁻¹
t₁ = [(-ln(0.2)) / 0.08]^(1/1.4) = 9.5 hours
t₂ = [(-ln(0.2)) / 0.16]^(1/1.4) = 5.7 hours
Time reduction = (9.5 - 5.7) / 9.5 = 40%
```

## Authoritative Sources

1. Ertekin, C. & Yaldiz, O. (2004). "Drying of eggplant and selection of a suitable thin layer drying model." *Drying Technology*.
   DOI: 10.1081/DRT-120029999

2. Taher-garavand, A. et al. (2011). "Mathematical modeling of thin layer drying kinetics of tomato." *Journal of Food Processing and Preservation*.

3. Doymaz, I. (2007). "The kinetics of forced convective air-drying of pumpkin slices." *Journal of Food Engineering*.

---

**Note:** This reference provides the kinetics modeling foundation for the `sub-core-analysis` skill. Values should be validated against experimental data for specific applications.
