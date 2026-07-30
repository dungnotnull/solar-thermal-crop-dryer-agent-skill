# Heat Pump Dehumidification Reference

> Domain knowledge reference for heat pump drying systems
> Last updated: 2026-07-16

## Overview

This reference provides design parameters, calculation methods, and operational guidelines for heat pump dehumidification systems integrated with solar thermal crop dryers.

## System Fundamentals

### Heat Pump Drying Principle

A heat pump dryer simultaneously:
1. **Removes moisture** from drying air via evaporator cooling
2. **Recovers latent heat** from condensation
3. **Delivers reheated air** to the drying chamber via condenser

### Energy Balance

```
Q_condenser = Q_evaporator + W_compressor
COP = Q_condenser / W_compressor
```
Where:
- Q_condenser = Heat delivered to drying air (kW)
- Q_evaporator = Heat absorbed from moist air (kW)
- W_compressor = Electrical work input (kW)
- COP = Coefficient of Performance

### Moisture Removal

```
m_water = m_air × (ω_in - ω_out)
```
Where:
- m_water = Moisture removal rate (kg/s)
- m_air = Air mass flow rate (kg/s)
- ω = Humidity ratio (kg water/kg dry air)

## Performance Parameters

### Typical COP Values

| Temperature Range | Heating COP | Cooling COP | Notes |
|------------------|-------------|-------------|-------|
| 40-50°C | 3.0-4.5 | 2.5-3.5 | Common range |
| 50-60°C | 2.5-3.5 | 2.0-3.0 | High-temp models |
| 60-70°C | 2.0-3.0 | 1.5-2.5 | Specialized units |
| >70°C | 1.5-2.5 | 1.2-2.0 | Limited availability |

### Dehumidification Capacity

| System Capacity | Airflow (m³/h) | Moisture Removal (kg/h) | Typical Crop Load |
|----------------|----------------|------------------------|-------------------|
| Small (3-5 kW) | 500-1000 | 5-10 | 100-300 kg |
| Medium (5-10 kW) | 1000-2000 | 10-20 | 300-800 kg |
| Large (10-20 kW) | 2000-4000 | 20-40 | 800-2000 kg |

## System Configuration

### Single-Stage Systems

**Applications:** 40-60°C drying temperatures
- Simple configuration
- Lower cost
- Moderate efficiency

**Cycle:**
```
Drying Chamber → Evaporator (cool + dehumidify) → Condenser (reheat) → Drying Chamber
```

### Two-Stage Systems

**Applications:** 50-70°C drying temperatures
- Higher efficiency
- Better temperature control
- Higher initial cost

**Cycle:**
```
Drying Chamber → Evaporator 1 (cool) → Evaporator 2 (dehumidify) → Condenser 1 (reheat) → Condenser 2 (boost) → Drying Chamber
```

### Cascade Systems

**Applications:** >70°C drying temperatures
- Highest temperature capability
- Complex control
- Premium cost

## Integration with Solar Thermal

### Series Configuration (Solar → Heat Pump)

```
Solar Collector → Pre-heat to 40-50°C → Heat Pump → Final temperature 60-80°C
```

**Advantages:**
- Reduces heat pump load
- Improves overall COP
- Lower electricity consumption

**Design Considerations:**
- Collector sized for 30-50% of total heat load
- Heat pump sized for remaining load
- Control system coordinates both sources

### Parallel Configuration (Solar + Heat Pump)

```
Solar Collector → Direct to drying chamber
Heat Pump → Direct to drying chamber
Control system mixes air streams
```

**Advantages:**
- Flexible operation
- Independent source control
- Redundancy capability

**Design Considerations:**
- Dampers control air mixing
- Temperature sensors for feedback
- More complex control logic

### Hybrid Configuration

**Most common approach:** Series with optional parallel bypass
```
Solar pre-heat → Heat pump main → Solar boost (optional) → Drying chamber
```

## Operational Parameters

### Airflow Requirements

| Parameter | Range | Typical Value |
|-----------|-------|---------------|
| Face velocity | 1.5-3.0 m/s | 2.0 m/s |
| Temperature drop across evaporator | 3-8°C | 5°C |
| Temperature rise across condenser | 15-30°C | 20°C |
| Relative humidity reduction | 30-60% | 45% |

### Refrigerant Considerations

| Refrigerant | Max Temp (°C) | COP | Environmental Rating |
|-------------|---------------|-----|---------------------|
| R134a | 70 | 3.2-3.8 | GWP=1430 |
| R410A | 60 | 3.0-3.5 | GWP=2088 |
| R407C | 65 | 2.8-3.3 | GWP=1774 |
| R290 (propane) | 70 | 3.1-3.6 | GWP=3 (flam.) |
| R32 | 70 | 3.2-3.7 | GWP=675 (mildly flam.) |

## Sizing Calculations

### Step 1: Calculate Total Heat Load

```
Q_total = Q_sensible + Q_latent
Q_sensible = m_air × cp_air × (T_drying - T_ambient)
Q_latent = m_water × h_fg
```
Where:
- Q_sensible = Sensible heat (kW)
- Q_latent = Latent heat (kW)
- m_air = Air mass flow rate (kg/s)
- cp_air = Specific heat of air (~1.005 kJ/kg·K)
- m_water = Moisture removal rate (kg/s)
- h_fg = Latent heat of vaporization (~2260 kJ/kg)

### Step 2: Determine Heat Pump Capacity

```
Q_HP = Q_total / (η_solar + η_HP × COP)
```
Where:
- Q_HP = Required heat pump capacity (kW)
- η_solar = Solar contribution fraction (0-1)
- η_HP = Heat pump efficiency factor (0.85-0.95)

### Step 3: Verify Dehumidification Capacity

```
m_water_max = (Q_evaporator / h_fg) × SAF
```
Where:
- m_water_max = Maximum moisture removal (kg/s)
- Q_evaporator = Evaporator cooling capacity (kW)
- SAF = Surface area factor (0.6-0.8)

### Example Calculation

**Problem:** Size a heat pump for a 1000 kg rice batch drying from 25% to 13% wb in 8 hours.

**Given:**
- Ambient: 30°C, 70% RH
- Drying temperature: 55°C
- Target RH: 50%
- Solar provides 40% of heat load

**Solution:**
```
1. Moisture to remove:
   M_water = 1000 × (0.25 - 0.13) / (1 - 0.13) = 138 kg

2. Moisture removal rate:
   m_water = 138 / (8 × 3600) = 0.0048 kg/s

3. Latent heat:
   Q_latent = 0.0048 × 2260 = 10.8 kW

4. Sensible heat (approximate):
   m_air ≈ 0.0048 / (0.012 - 0.006) = 0.8 kg/s
   Q_sensible = 0.8 × 1.005 × (55 - 30) = 20.1 kW

5. Total heat load:
   Q_total = 20.1 + 10.8 = 30.9 kW

6. Heat pump capacity (assuming COP=3.5, η_HP=0.9):
   Q_HP = 30.9 / (0.4 + 0.9 × 3.5) = 8.2 kW
```

**Result:** 8-10 kW heat pump system required

## Control Strategies

### Temperature Control

**Methods:**
1. **Variable speed compressor** - Most efficient
2. **Hot gas bypass** - Simple but wastes energy
3. **Cycling** - Causes temperature fluctuations
4. **Damper control** - For solar integration

### Humidity Control

**Methods:**
1. **Evaporator setpoint** - Primary control
2. **Airflow modulation** - Secondary control
3. **Bypass damper** - For fine-tuning

### Defrost Control

**When needed:** Evaporator temperature <5°C

**Methods:**
1. **Time-temperature defrost** - Simple, reliable
2. **Demand defrost** - More efficient
3. **Hot gas defrost** - Fast, effective

## Economics

### Initial Cost Estimates

| System Size | Equipment Cost | Installation | Total |
|-------------|---------------|--------------|-------|
| Small (3-5 kW) | $3,000-5,000 | $1,000-2,000 | $4,000-7,000 |
| Medium (5-10 kW) | $5,000-10,000 | $2,000-3,000 | $7,000-13,000 |
| Large (10-20 kW) | $10,000-20,000 | $3,000-5,000 | $13,000-25,000 |

### Operating Cost

**Electricity consumption:**
```
E_daily = P_HP × t_operation / COP
```
Where:
- E_daily = Daily energy (kWh)
- P_HP = Heat pump capacity (kW)
- t_operation = Operating hours
- COP = Coefficient of performance

**Example:**
- 10 kW heat pump, COP = 3.0
- Operating 12 hours/day
- E_daily = 10 × 12 / 3.0 = 40 kWh/day

### Payback Analysis

**Simple payback:**
```
Payback (years) = Additional Cost / Annual Savings
```

**Typical savings:**
- vs. electric drying: 60-75% energy savings
- vs. fossil fuel drying: 40-60% operating cost reduction
- vs. conventional solar: 20-30% capacity increase

## Troubleshooting

### Common Issues

| Symptom | Possible Cause | Action |
|---------|----------------|--------|
| High running cost | Low COP | Check refrigerant charge, clean coils |
| Insufficient drying | Low capacity | Verify airflow, check compressor |
| Ice formation | Low evaporator temp | Check defrost system, airflow |
| High humidity | Low dehumidification | Clean evaporator, check refrigerant |

### Maintenance Schedule

| Component | Frequency | Task |
|-----------|-----------|------|
| Air filters | Monthly | Clean or replace |
| Coils | Quarterly | Clean and inspect |
| Refrigerant | Annually | Check charge and leaks |
| Controls | Quarterly | Calibrate sensors |
| Electrical | Biannually | Check connections and wear |

## Standards and References

- **ASHRAE 15:** Safety standard for refrigeration systems
- **IEC 60335-2-40:** Electric heat pumps - Safety requirements
- **ISO 5151:** Non-ducted air conditioners and heat pumps

## Authoritative Sources

1. Colak, N. & Hepbasli, A. (2009). "A review of heat pump drying systems." *Applied Energy*.
   DOI: 10.1016/j.apenergy.2009.06.011

2. Chua, K.J. et al. (2003). "A general model for heat pump dryer." *Drying Technology*.

3. Pal, U.S. & Khan, M.K. (2008). "Calibration and validation of a heat pump dryer." *Journal of Food Engineering*.

---

**Note:** This reference provides heat pump design foundation for the `sub-core-analysis` skill. System-specific parameters should be validated against manufacturer data and local conditions.
