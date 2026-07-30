# Solar Collector Design Reference

> Domain knowledge reference for solar thermal crop dryer design
> Last updated: 2026-07-16

## Overview

This reference provides authoritative data for solar collector and air heater sizing in crop drying applications. It combines fundamental principles with practical design parameters used in the `sub-core-analysis` skill.

## Collector Types

### Flat-Plate Solar Air Heaters

**Design Parameters:**
- Collector area: 2-10 m² per ton of crop (depending on climate)
- Airflow rate: 0.5-2.0 m³/m²/min
- Temperature rise: 15-40°C above ambient
- Efficiency: 40-70% (depending on design and airflow)

**Key Formulas:**

```
Q = ṁ × cp × ΔT
```
Where:
- Q = Heat collected (W)
- ṁ = Air mass flow rate (kg/s)
- cp = Specific heat of air (~1005 J/kg·K)
- ΔT = Temperature rise (K)

```
η = Q / (I × A)
```
Where:
- η = Collector efficiency
- I = Solar irradiance (W/m²)
- A = Collector area (m²)

### Photovoltaic/Thermal (PV/T) Collectors

**Design Parameters:**
- Electrical efficiency: 12-18%
- Thermal efficiency: 30-50%
- Combined efficiency: 45-65%
- Airflow requirements: 1.0-3.0 m³/m²/min

**Applications:**
- Hybrid systems with heat pump integration
- Off-grid drying operations
- High-value crop drying

## Airflow Design

### Drying Airflow Requirements

| Crop Type | Airflow (m³/min) | Temperature (°C) | RH Target (%) |
|-----------|-----------------|------------------|---------------|
| Grains (rice, wheat) | 0.5-1.0 | 45-60 | <60 |
| Fruits (mango, banana) | 1.0-2.0 | 50-65 | <50 |
| Vegetables | 1.5-2.5 | 45-55 | <55 |
| Herbs & spices | 0.8-1.5 | 40-50 | <40 |
| Legumes | 0.5-1.0 | 50-60 | <55 |

### Duct Design Guidelines

**Velocity:**
- Minimum: 2 m/s (to ensure uniform drying)
- Maximum: 5 m/s (to minimize pressure drop)
- Typical: 3-4 m/s

**Pressure Drop:**
- Target: <50 Pa per meter of duct
- Use smooth transitions and gradual bends
- Avoid sharp turns (>90°)

## Sizing Methodology

### Step 1: Calculate Moisture Load

```
M_load = (M_initial - M_target) × M_crop
```
Where:
- M_load = Moisture to remove (kg)
- M_initial = Initial moisture content (decimal)
- M_target = Target moisture content (decimal)
- M_crop = Crop mass (kg)

### Step 2: Calculate Required Energy

```
E_required = M_load × (h_fg + cp_water × ΔT)
```
Where:
- E_required = Energy required (J)
- h_fg = Latent heat of vaporization (~2,260,000 J/kg)
- cp_water = Specific heat of water (~4186 J/kg·K)
- ΔT = Temperature rise of crop (K)

### Step 3: Size Collector

```
A_collector = E_required / (I × η × t_drying)
```
Where:
- A_collector = Collector area (m²)
- I = Average solar irradiance (W/m²)
- η = Collector efficiency
- t_drying = Drying time (s)

### Climate Factors

| Location | Solar Irradiance (W/m²) | Collector Area Factor |
|----------|-------------------------|----------------------|
| Tropical | 600-800 | 0.8-1.0 |
| Subtropical | 500-700 | 1.0-1.2 |
| Temperate | 400-600 | 1.2-1.5 |
| Arid | 700-900 | 0.7-0.9 |

## Integration with Heat Pumps

### Hybrid System Design

**Collector-Heat Pump Series:**
1. Collector provides pre-heating (40-50°C)
2. Heat pump boosts to final temperature (60-80°C)
3. Heat pump condenser heat ~3× electrical input (COP)

**Energy Balance:**
```
Q_total = Q_collector + Q_heatpump
Q_heatpump = W_electric × COP
```

### Seasonal Considerations

| Season | Collector Contribution | Heat Pump Contribution |
|--------|------------------------|------------------------|
| Summer | 70-90% | 10-30% |
| Spring/Autumn | 50-70% | 30-50% |
| Winter | 20-40% | 60-80% |

## Quality Preservation

### Temperature Limits by Crop

| Crop | Max Temperature (°C) | Reason |
|------|---------------------|---------|
| Rice | 60 | Prevent cracking |
| Coffee | 50 | Preserve flavor compounds |
| Fruits | 65 | Prevent case hardening |
| Herbs | 45 | Preserve volatile oils |
| Medicinal plants | 40 | Preserve active compounds |

### Airflow Uniformity

**Guidelines:**
- Air velocity variation: <±15% across drying bed
- Use perforated plates or flow distributors
- Avoid dead zones and channeling

**Measurement:**
- Use anemometer grid survey
- Target: 85% of area within ±10% of mean velocity

## Economics

### Cost Estimates

| Component | Cost Range (USD/m²) | Notes |
|-----------|-------------------|-------|
| Flat-plate collector | 50-150 | Depends on materials |
| PV/T collector | 200-400 | Includes PV cost |
| Ductwork | 20-40 | Per meter run |
| Fan/Blower | 100-500 | Depends on capacity |

### Payback Period

**Typical Values:**
- Simple solar drying: 2-5 years
- Solar + heat pump hybrid: 3-7 years
- PV/T systems: 5-10 years

**Factors Affecting Payback:**
- Local fuel/electricity costs
- Crop value and drying frequency
- Available solar resource
- Maintenance requirements

## Standards and References

- **ISO 9806:** Solar thermal collectors - Test methods
- **ASHRAE 93:** Method of testing to determine thermal performance
- **EN 12975:** Thermal solar systems and components

## Authoritative Sources

1. Sharma, R. et al. (2009). "Solar drying of crops: A review." *Renewable Energy*.
   DOI: 10.1016/j.renene.2008.11.014

2. Leon, M. A. & Kumar, S. (2008). "Solar drying of agricultural products." *Solar Energy*.

3. Fudholi, A. et al. (2010). "Review of solar dryers for agricultural products." *Renewable and Sustainable Energy Reviews*.

---

**Note:** This reference is used by the `sub-core-analysis` skill for collector and airflow sizing calculations. Values should be validated against current standards and local conditions before application.
