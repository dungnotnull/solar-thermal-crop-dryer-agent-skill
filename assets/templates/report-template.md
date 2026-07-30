# Solar Thermal Crop Dryer Design Report Template

> Template for standardizing analysis output from the solar-thermal-crop-dryer skill
> Version: 2.0.0
> Last updated: 2026-07-16

## Template Structure

This template defines the mandatory structure for all analysis reports produced by the skill. All sections are required unless marked as [optional].

---

# {Title}

**Date:** {YYYY-MM-DD} | **Analyst:** solar-thermal-crop-dryer v{version} | **Language:** {Vietnamese/English} | **Domain:** Solar Thermal Crop Drying & Post-Harvest Engineering

---

## Executive Summary

[2-3 sentences providing the verdict and headline action]

**Verdict:** [Optimal Dryer / Conditional (backup) / Quality/Drying Risk / Inconclusive]

**Key Recommendation:** [One sentence primary recommendation]

---

## Inputs & Scope

### Object of Analysis

- **Crop Type:** [specify crop]
- **Target Moisture Content:** [initial] → [target] (% wet basis)
- **Batch Size:** [quantity] [unit]
- **Climate/Location:** [location] (avg. temp: [X]°C, solar: [Y] W/m²)

### Constraints & Requirements

- **Timeframe:** [drying period requirements]
- **Available Inputs:** [solar resource, electricity, biomass, etc.]
- **Target Audience:** [practitioner, researcher, decision-maker, learner]
- **Analysis Type:** [combined / design-only / economics-only / risk-assessment]

### Assumptions Made

[List all assumptions made when data was unavailable]

---

## Evidence Collected

### Real-Time Data Sources

| Source | Data Retrieved | Date Retrieved | Tier |
|--------|----------------|----------------|------|
| [Source 1] | [Data description] | {YYYY-MM-DD} | [1-4] |
| [Source 2] | [Data description] | {YYYY-MM-DD} | [1-4] |

### Authoritative Documents

1. **[Document Title]**
   - **Source:** [Organization/Standard]
   - **Relevance:** [How this document informs the analysis]
   - **Tier:** [1-4]

2. **[Document Title]**
   - **Source:** [Organization/Standard]
   - **Relevance:** [How this document informs the analysis]
   - **Tier:** [1-4]

### Recent Developments

- [Development 1]: [Description and implications]
- [Development 2]: [Description and implications]

---

## Analysis / Scorecard

### Crop Characteristics

- **Initial Moisture:** [X]% wet basis ([Y]% dry basis)
- **Target Moisture:** [X]% wet basis ([Y]% dry basis)
- **Moisture to Remove:** [X] kg ([Y]% of initial mass)
- **Crop Sensitivity:** [high/medium/low] to temperature/humidity

### Drying Kinetics

**Model:** [Page/Henderson-Pabis/Lewis/Two-Term]

**Parameters:**
- k = [X] min⁻¹
- n = [X] (if applicable)
- M_eq = [X]% dry basis

**Time Estimation:**
- **Expected Drying Time:** [X] hours at [Y]°C
- **Best Case:** [X] hours (optimal conditions)
- **Base Case:** [Y] hours (typical conditions)
- **Worst Case:** [Z] hours (adverse conditions)

**Validation:** [Model validated against / based on reference X]

### Solar Collector & Air Heater Design

**Sizing Results:**
- **Collector Area:** [X] m²
- **Airflow Rate:** [X] m³/min ([Y] m/s face velocity)
- **Temperature Rise:** [X]°C (ambient to [Y]°C)
- **Efficiency:** [X]% (typical for this design)

**Design Calculations:**
- **Heat Load:** [X] kW (sensible) + [Y] kW (latent) = [Z] kW total
- **Solar Contribution:** [X]% ([Y] kW)
- **Backup Required:** [Z]% ([W] kW)

**Configuration:**
- **Type:** [flat-plate / PV-T / evacuated tube]
- **Orientation:** [azimuth]° / [tilt]°
- **Tracking:** [fixed / single-axis / two-axis]

### Heat Pump & Dehumidification

**System Sizing:**
- **Heat Pump Capacity:** [X] kW
- **COP:** [X] (heating), [Y] (cooling)
- **Dehumidification Capacity:** [X] kg/h

**Integration:**
- **Configuration:** [series / parallel / hybrid]
- **Solar Contribution:** [X]%
- **Heat Pump Contribution:** [Y]%
- **Backup:** [electric / biomass / none]

**Performance:**
- **Energy Consumption:** [X] kWh/day
- **Moisture Removal Rate:** [X] kg/h
- **RH Reduction:** [X]% (from [Y]% to [Z]%)

### Quality Parameters

**Temperature Control:**
- **Max Drying Temperature:** [X]°C (crop limit: [Y]°C)
- **Temperature Uniformity:** ±[X]°C across drying bed
- **Control Method:** [thermostatic / PID / manual]

**Humidity Control:**
- **Target RH:** [X]%
- **RH Range:** [X-Y]%
- **Dehumidification Strategy:** [heat pump / venting / hybrid]

**Airflow Distribution:**
- **Airflow Uniformity:** ±[X]% across drying bed
- **Flow Distribution Method:** [perforated plate / ducts / manifolds]
- **Dead Zone Mitigation:** [method used]

### Economic Analysis

**Capital Costs:**
- **Solar Collector:** $[X]
- **Heat Pump System:** $[Y]
- **Drying Chamber:** $[Z]
- **Total Equipment:** $[Total]
- **Installation:** $[X] ([Y]% of equipment)
- **Total Capital:** $[Grand Total]

**Operating Costs:**
- **Electricity:** $[X]/year ([Y] kWh/year at $[Z]/kWh)
- **Maintenance:** $[X]/year ([Y]% of capital)
- **Total Annual:** $[Total]/year

**Payback Analysis:**
- **Simple Payback:** [X] years (vs. reference system)
- **ROI:** [X]%/year
- **Break-even Point:** Year [X]

**Scenario Comparison:**

| Scenario | Initial Cost | Annual Cost | Payback (years) | Risk Level |
|----------|--------------|-------------|-----------------|------------|
| Best | $X | $Y | Z | Low |
| Base | $X | $Y | Z | Medium |
| Worst | $X | $Y | Z | High |

---

## Action / Control Plan

### Design Specifications

**Collector System:**
1. **Area:** [X] m² of [type] collectors
2. **Orientation:** [azimuth]° azimuth, [tilt]° tilt
3. **Mounting:** [ground / roof / frame]
4. **Tracking:** [fixed / single-axis tracking recommended]

**Heat Pump System:**
1. **Capacity:** [X] kW heat pump
2. **Configuration:** [series / parallel / hybrid]
3. **Integration:** [control strategy description]
4. **Backup:** [backup source and capacity]

**Drying Chamber:**
1. **Capacity:** [X] kg/batch
2. **Airflow:** [X] m³/min ([Y] m/s face velocity)
3. **Insulation:** [R-value] ([material])
4. **Controls:** [thermostat / hygrostat / automated]

### Operational Procedures

**Startup:**
1. [Procedure step 1]
2. [Procedure step 2]
3. [Procedure step 3]

**Monitoring:**
- **Temperature:** [frequency] at [locations]
- **Humidity:** [frequency] at [locations]
- **Airflow:** [frequency] at [locations]
- **Product Moisture:** [frequency] using [method]

**Shutdown:**
1. [Procedure step 1]
2. [Procedure step 2]
3. [Procedure step 3]

### Safety Considerations

- **Fire Safety:** [precautions]
- **Electrical Safety:** [precautions]
- **Structural Safety:** [precautions]
- **Product Safety:** [temperature limits, contamination prevention]

### Quality Assurance

- **Product Testing:** [method and frequency]
- **Quality Metrics:** [parameters to monitor]
- **Acceptance Criteria:** [specifications]

---

## Academic & Research Evidence

### Supporting Literature

**1. [Title of Paper]**
- **Authors:** [Author names]
- **Year:** [Year]
- **Venue:** [Journal/Conference]
- **DOI/URL:** [DOI or URL]
- **Tier:** [1-4]
- **Relevance:** [How this supports the analysis]
- **Key Finding:** [Key finding relevant to this analysis]

**2. [Title of Paper]**
- **Authors:** [Author names]
- **Year:** [Year]
- **Venue:** [Journal/Conference]
- **DOI/URL:** [DOI or URL]
- **Tier:** [1-4]
- **Relevance:** [How this supports the analysis]
- **Key Finding:** [Key finding relevant to this analysis]

**3. [Title of Paper]**
- **Authors:** [Author names]
- **Year:** [Year]
- **Venue:** [Journal/Conference]
- **DOI/URL:** [DOI or URL]
- **Tier:** [1-4]
- **Relevance:** [How this supports the analysis]
- **Key Finding:** [Key finding relevant to this analysis]

### Method References

- **Drying Kinetics:** Based on [Page/Henderson-Pabis/etc.] model as described in [source]
- **Collector Sizing:** Using method from [source]
- **Quality Parameters:** Based on guidelines from [source]
- **Economic Analysis:** Using methodology from [source]

---

## ⚠️ Disclosure / Limitations

> **IMPORTANT ANALYSIS LIMITATIONS**
>
> This analysis is based on the following assumptions and limitations:
>
> **Data Availability:**
> - [Limitation 1]: [description and impact]
> - [Limitation 2]: [description and impact]
>
> **Model Limitations:**
> - [Limitation 1]: [description and impact]
> - [Limitation 2]: [description and impact]
>
> **Climate Variability:**
> - [Limitation]: [description and impact]
>
> **Uncertainties:**
> - [Uncertainty 1]: [description and impact]
> - [Uncertainty 2]: [description and impact]
>
> **Recommendation:** Verify critical parameters through [method] before implementation. Cross-check with local conditions and regulations.

---

## Recommendation / Conclusion

### Verdict Category

**[Optimal Dryer / Conditional (backup) / Quality/Drying Risk / Inconclusive]**

### Detailed Conclusion

**For [Optimal Dryer verdict]:**
- The proposed design meets all quality and efficiency requirements
- Expected payback period of [X] years
- Low operational risk with proper monitoring
- Recommended for implementation with [conditions]

**For [Conditional (backup) verdict]:**
- The design is viable with specific modifications
- Requires [backup system] for [conditions]
- Payback period extends to [X] years
- Implement [modifications] before proceeding

**For [Quality/Drying Risk verdict]:**
- Significant quality concerns identified:
  - [Risk 1]: [description]
  - [Risk 2]: [description]
  - [Risk 3]: [description]
- Consider alternative design approaches
- Additional testing required for [parameters]
- Not recommended for [specific applications] without modifications

**For [Inconclusive verdict]:**
- Insufficient data to reach definitive conclusion
- Additional information required:
  - [Required data 1]
  - [Required data 2]
- Recommend [specific actions] to improve analysis

### Scenario Analysis

**Best Case Scenario:**
- **Conditions:** [description of optimal conditions]
- **Performance:** [expected outcomes]
- **Probability:** [X]%
- **Recommendation:** [specific actions for this scenario]

**Base Case Scenario:**
- **Conditions:** [description of typical conditions]
- **Performance:** [expected outcomes]
- **Probability:** [X]%
- **Recommendation:** [specific actions for this scenario]

**Worst Case Scenario:**
- **Conditions:** [description of adverse conditions]
- **Performance:** [expected outcomes]
- **Probability:** [X]%
- **Recommendation:** [specific actions for this scenario]

### Key Risks

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| [Risk 1] | [Low/Med/High] | [Low/Med/High] | [Mitigation strategy] |
| [Risk 2] | [Low/Med/High] | [Low/Med/High] | [Mitigation strategy] |
| [Risk 3] | [Low/Med/High] | [Low/Med/High] | [Mitigation strategy] |

### Evidence Chain

**[Claim 1]** ← [Source 1, Source 2]
**[Claim 2]** ← [Source 3]
**[Claim 3]** ← [Analyst judgment based on X, Y]
**[Claim 4]** ← [Source 1, Source 4, Source 5]

### Recommended Next Steps

1. **Immediate Actions:**
   - [Action 1]
   - [Action 2]

2. **Short-term Actions:**
   - [Action 1]
   - [Action 2]

3. **Long-term Actions:**
   - [Action 1]
   - [Action 2]

4. **Monitoring Requirements:**
   - [Parameter 1]: [frequency and method]
   - [Parameter 2]: [frequency and method]

---

## Post-Execution Gate Checklist

**Universal Gates:**
- [U1] ✓ ≥3 sources cited, ≥1 academic/authoritative
- [U2] ✓ Disclosure/limitations present before recommendation
- [U3] ✓ Evidence hierarchy stated per source (Tier 1-4)
- [U4] ✓ Language matches user preference
- [U5] ✓ Output uses declared template (all sections present)
- [U6] ✓ Every claim traceable to ≥1 source or flagged

**Domain Gates:**
- [G1] ✓ Drying kinetics modeled (moisture ratio)
- [G2] ✓ Collector/airflow sized
- [G3] ✓ T/RH for quality set
- [G4] ✓ Heat-pump/backup & economics

**Quality Metrics:**
- **Data Freshness:** [X] sources from [date range]
- **Evidence Strength:** [X] Tier 1, [Y] Tier 2, [Z] Tier 3/4
- **Model Validation:** [validated against X sources / based on Y references]
- **Limitations Flagged:** [X] limitations disclosed

**Analyst:** [name/system] | **Date:** [YYYY-MM-DD] | **Version:** [X.X.X]

---

## Appendix

### Glossary

- **[Term 1]:** [Definition]
- **[Term 2]:** [Definition]

### References

1. [Citation format for reference 1]
2. [Citation format for reference 2]
3. [Citation format for reference 3]

### Supporting Calculations

[Detailed calculations for key parameters]

### Design Drawings

[References to any diagrams or schematics]

---

**END OF REPORT TEMPLATE**

**Notes for filling this template:**
1. All sections in [brackets] are placeholders to be filled with actual data
2. Remove [optional] sections if not applicable
3. Maintain this structure for consistency across all reports
4. Quality gates must be checked and marked before final delivery
5. All claims must have traceable evidence chains
