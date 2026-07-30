# SECOND-KNOWLEDGE-BRAIN.md — Skill 303: solar-thermal-crop-dryer

> **Living Knowledge Base** — updated by `tools/knowledge_updater.py` on a weekly
> schedule. All entries date-stamped; new entries appended at the bottom.
> Evidence hierarchy: Systematic Review > Meta-Analysis > Guideline/RCT > Cohort > Expert Consensus > News.

---

## 1. Core Concepts & Frameworks

### 1.1 Solar Thermal Crop Drying & Post-Harvest Engineering — Foundational Methods

### 1.1 Kinetics
Moisture ratio decay (Page/Henderson-Pabis), equilibrium moisture, drying constant (T-dependent).
### 1.2 Collector
Solar air heater (flat/batch), PSH, airflow (kg/h), temperature rise; efficiency.
### 1.3 Heat-pump/backup
Dehumidification (low T, fast), heat-pump COP; biomass/electric backup for continuity.
### 1.4 Quality
T limit (color/nutrients, vitamins), RH <65%, airflow uniformity; microbial (aw <0.6); economics.

Knowledge categories covered:
- Crop drying kinetics (moisture ratio, thin-layer)
- Solar collector & air heater sizing
- Heat-pump dehumidification hybrid
- Drying T/airflow/relative humidity
- Quality (color, nutrients, microbial)
- Backup & economics

### 1.2 Evidence Hierarchy (this domain)
- **Tier 1**: Systematic review / meta-analysis / official standard (ISO, IAWA, CITES, FSC, WHO, UNESCO…)
- **Tier 2**: Peer-reviewed academic paper / RCT
- **Tier 3**: Industry report / professional association guideline
- **Tier 4**: News / blog / vendor material

---

## 2. Key Research Papers & Standards

| Title | Authors | Year | Venue | DOI/URL | Tier |
|------|---------|------|-------|---------|------|
| Solar drying of crops review | Sharma et al. | 2009 | Renew. Energy | 10.1016/j.renene.2008.11.014 | 1 |
| Does gamification work? | Hamari et al. | 2014 | Comput. Hum. Behav. | 10.1016/j.chb.2014.03.006 | 2 |
| Thin-layer drying models | Ertekin & Yaldiz | 2004 | Drying Technol. | 10.1081/DRT-120029999? | 2 |
| Heat-pump drying | Colak & Hepbasli | 2009 | Appl. Energy | 10.1016/j.apenergy.2009.06.011? | 2 |

Authoritative sources registered:
- Solar Energy — Elsevier
- Renewable Energy — Elsevier
- Journal of Food Engineering — Elsevier
- Energy Conversion and Management — Elsevier
- Drying Technology — Taylor & Francis
- Biosystems Engineering — Elsevier

---

## 3. State-of-the-Art Methods & Tools

State of the art: hybrid solar-heat-pump, ML drying prediction, IoT moisture control, energy-optimization, smart airflow, crop-specific profiles. Crawl targets: Solar Energy, Renew. Energy, J. Food Eng., Energy Convers. Manage., Drying Technol., Biosyst. Eng.

---

## 4. Authoritative Data Sources

### 4.1 Domain authoritative sources
- FAO post-harvest & drying references
- ASHRAE drying references
- Solar collector references
- Heat-pump dehumidification references
- Crop-specific drying refs (grain, fruit)
- ISO/food quality references

### 4.2 Academic & research sources
- Solar Energy — Elsevier
- Renewable Energy — Elsevier
- Journal of Food Engineering — Elsevier
- Energy Conversion and Management — Elsevier
- Drying Technology — Taylor & Francis
- Biosystems Engineering — Elsevier

---

## 5. Analytical Frameworks

Knowledge categories covered:
- Crop drying kinetics (moisture ratio, thin-layer)
- Solar collector & air heater sizing
- Heat-pump dehumidification hybrid
- Drying T/airflow/relative humidity
- Quality (color, nutrients, microbial)
- Backup & economics

Cross-reference the sub-skill workflows in `skills/*.md` for the domain methods applied at each step. The fixed bookends (requirements â†’ evidence â†’ knowledge â†’ synthesis â†’ quality gate) are mandatory; the core analysis sub-skills implement the domain-specific methods.

---

## 6. Self-Update Protocol

- **Crawl pipeline:** `tools/knowledge_updater.py`
- **Schedule:** weekly academic (Mondays 08:00) + daily news (07:00); documented in `CLAUDE.md`
- **Dedup:** SHA256 of DOI/URL (case/whitespace-insensitive)
- **Scoring:** composite 0â€“10 = recency(0.4) + keyword_relevance(0.4) + citation_count(0.2)
- **Crawl targets:** ArXiv categories []; Semantic Scholar keyword clusters; RSS feeds []
- **Gap-fill:** sub-knowledge-updater flags missing values as crawl queries
- **Append rule:** new entries appended under Section 7 with date stamp + relevance score

---

## 7. Knowledge Update Log

_(Appended automatically by the crawl pipeline. Baseline seeded with the references in Section 2.)_
