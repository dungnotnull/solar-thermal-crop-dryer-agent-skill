# System Architecture Diagrams

> Visual documentation of the solar-thermal-crop-dryer skill architecture
> Version: 2.0.0
> Last updated: 2026-07-16

## Main Harness Flow Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                     SOLAR-THERMAL-CROP-DRYER v2.0.0                         │
│                    Production-Grade Analysis Harness                         │
└─────────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                          PRE-FLIGHT PHASE                                    │
│  ┌────────────────────────────────────────────────────────────────────┐    │
│  │ Language Detection                                                 │    │
│  │ - Vietnamese (vi): characters detection                           │    │
│  │ - English (en): default                                          │    │
│  │ - Other: default + confirm                                         │    │
│  └────────────────────────────────────────────────────────────────────┘    │
│                                      │                                       │
│                                      ▼                                       │
│  ┌────────────────────────────────────────────────────────────────────┐    │
│  │ Output Localization                                                │    │
│  │ - Template translation table                                      │    │
│  │ - Field label mapping                                             │    │
│  │ - Unit system selection                                           │    │
│  └────────────────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────────────┘
                                      │
                                      ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                          STEP 1: REQUIREMENTS GATHERING                      │
│  ┌────────────────────────────────────────────────────────────────────┐    │
│  │ sub-gather-requirements                                           │    │
│  │ ┌──────────────────────────────────────────────────────────────┐ │    │
│  │ │ INPUTS:                                                        │ │    │
│  │ │ - Raw user message + any provided materials                   │ │    │
│  │ │                                                                │ │    │
│  │ │ PROCESS:                                                       │ │    │
│  │ │ - Parse object of analysis                                     │ │    │
│  │ │ - Identify scope, constraints, timeframe                       │ │    │
│  │ │ - Detect available inputs and resources                        │ │    │
│  │ │ - Identify target audience and language                        │ │    │
│  │ │ - Default analysis_type to 'combined'                         │ │    │
│  │ │                                                                │ │    │
│  │ │ OUTPUTS:                                                       │ │    │
│  │ │ - object: [crop, product, process]                            │ │    │
│  │ │ - scope: [boundaries and limitations]                         │ │    │
│  │ │ - timeframe: [drying period, seasonal constraints]            │ │    │
│  │ │ - available_inputs: [solar, electricity, biomass, etc.]       │ │    │
│  │ │ - target_audience: [practitioner, researcher, etc.]           │ │    │
│  │ │ - language: [Vietnamese/English]                              │ │    │
│  │ │ - analysis_type: [combined/design/economics/risk]             │ │    │
│  │ └──────────────────────────────────────────────────────────────┘ │    │
│  │                                                                    │    │
│  │ QUALITY GATE: At least one object of analysis confirmed            │    │
│  └────────────────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────────────┘
                                      │
                                      ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                          STEP 2: EVIDENCE COLLECTION                          │
│  ┌────────────────────────────────────────────────────────────────────┐    │
│  │ sub-evidence-collector                                            │    │
│  │ ┌──────────────────────────────────────────────────────────────┐ │    │
│  │ │ INPUTS: Requirements object from Step 1                       │ │    │
│  │ │                                                                │ │    │
│  │ │ PROCESS:                                                       │ │    │
│  │ │ ┌──────────────────────────────────────────────────────┐     │ │    │
│  │ │ │ Current Data Acquisition                              │     │ │    │
│  │ │ │ - WebSearch domain sources                            │     │ │    │
│  │ │ │ - Fetch live parameters and market data               │     │ │    │
│  │ │ │ - Validate data recency                                │     │ │    │
│  │ │ └──────────────────────────────────────────────────────┘     │ │    │
│  │ │                                                                │ │    │
│  │ │ ┌──────────────────────────────────────────────────────┐     │ │    │
│  │ │ │ Authoritative Documents                                 │     │ │    │
│  │ │ │ - WebFetch FAO, ASHRAE, ISO, etc.                      │     │ │    │
│  │ │ │ - Retrieve standards and guidelines                    │     │ │    │
│  │ │ │ - Access design references and best practices           │     │ │    │
│  │ │ └──────────────────────────────────────────────────────┘     │ │    │
│  │ │                                                                │ │    │
│  │ │ ┌──────────────────────────────────────────────────────┐     │ │    │
│  │ │ │ Recent Developments                                    │     │ │    │
│  │ │ │ - Search domain news and updates                       │     │ │    │
│  │ │ │ - Identify new research and technologies               │     │ │    │
│  │ │ │ - Check for regulatory changes                          │     │ │    │
│  │ │ └──────────────────────────────────────────────────────┘     │ │    │
│  │ │                                                                │ │    │
│  │ │ ┌──────────────────────────────────────────────────────┐     │ │    │
│  │ │ │ Knowledge Base Query                                    │     │ │    │
│  │ │ │ - Read SECOND-KNOWLEDGE-BRAIN.md                        │     │ │    │
│  │ │ │ - Retrieve cached benchmarks and references            │     │ │    │
│  │ │ │ - Access historical data                               │     │ │    │
│  │ │ └──────────────────────────────────────────────────────┘     │ │    │
│  │ │                                                                │ │    │
│  │ │ OUTPUTS:                                                       │ │    │
│  │ │ - current_data: {live parameters, market conditions}           │ │    │
│  │ │ - authoritative_docs: {standards, guidelines, refs}          │ │    │
│  │ │ - recent_news: {developments, updates, changes}              │ │    │
│  │ │ - reference_benchmarks: {cached data from knowledge base}     │ │    │
│  │ │                                                                │ │    │
│  │ │ Sources tagged with: {source, date, tier (1-4)}              │ │    │
│  │ └──────────────────────────────────────────────────────────────┘ │    │
│  │                                                                    │    │
│  │ QUALITY GATE: At least current data + 1 authoritative doc          │    │
│  │                  OR limitation flag if unavailable                 │    │
│  └────────────────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────────────┘
                                      │
                                      ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                          STEP 3: CORE ANALYSIS                               │
│  ┌────────────────────────────────────────────────────────────────────┐    │
│  │ sub-core-analysis                                                 │    │
│  │ ┌──────────────────────────────────────────────────────────────┐ │    │
│  │ │ INPUTS: Crop, climate, target moisture, language              │ │    │
│  │ │                                                                │ │    │
│  │ │ PROCESS:                                                       │ │    │
│  │ │ ┌──────────────────────────────────────────────────────┐     │ │    │
│  │ │ │ 1. Crop & Target Moisture Definition                  │     │ │    │
│  │ │ │    - Identify crop type and characteristics           │     │ │    │
│  │ │ │    - Define initial and target moisture content       │     │ │    │
│  │ │ │    - Calculate moisture load to remove                │     │ │    │
│  │ │ └──────────────────────────────────────────────────────┘     │ │    │
│  │ │                                                                │ │    │
│  │ │ ┌──────────────────────────────────────────────────────┐     │ │    │
│  │ │ │ 2. Drying Kinetics Modeling                           │     │ │    │
│  │ │ │    - Select appropriate model (Page, etc.)             │     │ │    │
│  │ │ │    - Calculate moisture ratio over time                │     │ │    │
│  │ │ │    - Model thin-layer drying behavior                  │     │ │    │
│  │ │ │    - Estimate equilibrium moisture                     │     │ │    │
│  │ │ └──────────────────────────────────────────────────────┘     │ │    │
│  │ │                                                                │ │    │
│  │ │ ┌──────────────────────────────────────────────────────┐     │ │    │
│  │ │ │ 3. Solar Collector & Air Heater Sizing                │     │ │    │
│  │ │ │    - Calculate heat load (sensible + latent)           │     │ │    │
│  │ │ │    - Size collector area for location/climate          │     │ │    │
│  │ │ │    - Design airflow rate and distribution               │     │    │
│  │ │ │    - Calculate temperature rise                         │     │ │    │
│  │ │ └──────────────────────────────────────────────────────┘     │ │    │
│  │ │                                                                │ │    │
│  │ │ ┌──────────────────────────────────────────────────────┐     │ │    │
│  │ │ │ 4. Heat Pump & Dehumidification                       │     │ │    │
│  │ │ │    - Size heat pump for backup/boost                  │     │ │    │
│  │ │ │    - Calculate dehumidification capacity               │     │ │    │
│  │ │ │    - Design integration (series/parallel)               │     │ │    │
│  │ │ │    - Estimate COP and energy consumption               │     │ │    │
│  │ │ └──────────────────────────────────────────────────────┘     │ │    │
│  │ │                                                                │ │    │
│  │ │ ┌──────────────────────────────────────────────────────┐     │ │    │
│  │ │ │ 5. Quality Parameter Setting                            │     │ │    │
│  │ │ │    - Set temperature limits for crop quality             │     │ │    │
│  │ │ │    - Define RH targets for preservation                 │     │ │    │
│  │ │ │    - Specify airflow uniformity requirements            │     │ │    │
│  │ │ │    - Address microbial control (aw < 0.6)               │     │    │
│  │ │ └──────────────────────────────────────────────────────┘     │ │    │
│  │ │                                                                │ │    │
│  │ │ ┌──────────────────────────────────────────────────────┐     │ │    │
│  │ │ │ 6. Economics & Scenario Analysis                        │     │ │    │
│  │ │ │    - Calculate capital costs                            │     │ │    │
│  │ │ │    - Estimate operating costs                            │     │ │    │
│  │ │ │    - Perform payback analysis                            │     │ │    │
│  │ │ │    - Build best/base/worst scenarios                     │     │ │    │
│  │ │ └──────────────────────────────────────────────────────┘     │ │    │
│  │ │                                                                │ │    │
│  │ │ OUTPUTS:                                                       │ │    │
│  │ │ - kinetics: {model, parameters, time estimation}               │ │    │
│  │ │ - collector: {area, airflow, temperature rise, efficiency}     │ │    │
│  │ │ - heat_pump: {capacity, COP, dehumidification, integration}   │ │    │
│  │ │ - quality: {T_limits, RH_targets, airflow_uniformity}          │ │    │
│  │ │ - economics: {capital_cost, operating_cost, payback}           │ │    │
│  │ │ - scenarios: {best, base, worst}                              │ │    │
│  │ └──────────────────────────────────────────────────────────────┘ │    │
│  │                                                                    │    │
│  │ QUALITY GATES:                                                     │    │
│  │ [G1] Drying kinetics modeled (moisture ratio)                      │    │
│  │ [G2] Collector/airflow sized                                        │    │
│  │ [G3] T/RH for quality set                                          │    │
│  │ [G4] Heat-pump/backup & economics                                  │    │
│  └────────────────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────────────┘
                                      │
                                      ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                          STEP 4: KNOWLEDGE UPDATE                            │
│  ┌────────────────────────────────────────────────────────────────────┐    │
│  │ sub-knowledge-updater                                              │    │
│  │ ┌──────────────────────────────────────────────────────────────┐ │    │
│  │ │ INPUTS: Topic keywords from current analysis                  │ │    │
│  │ │                                                                │ │    │
│  │ │ PROCESS:                                                       │ │    │
│  │ │ ┌──────────────────────────────────────────────────────┐     │ │    │
│  │ │ │ Knowledge Base Query                                    │     │ │    │
│  │ │ │ - Search SECOND-KNOWLEDGE-BRAIN.md                      │     │ │    │
│  │ │ │ - Retrieve relevant academic citations                   │     │ │    │
│  │ │ │ - Access tier-labeled evidence                           │     │ │    │
│  │ │ └──────────────────────────────────────────────────────┘     │ │    │
│  │ │                                                                │ │    │
│  │ │ ┌──────────────────────────────────────────────────────┐     │ │    │
│  │ │ │ Gap Detection                                           │     │ │    │
│  │ │ │ - Identify missing coverage areas                       │     │ │    │
│  │ │ │ - Flag knowledge gaps for crawl pipeline                │     │ │    │
│  │ │ └──────────────────────────────────────────────────────┘     │ │    │
│  │ │                                                                │ │    │
│  │ │ ┌──────────────────────────────────────────────────────┐     │ │    │
│  │ │ │ Optional Gap-Fill (max 2 queries)                       │     │ │    │
│  │ │ │ - WebSearch for missing critical information            │     │ │    │
│  │ │ │ - Validate findings against authoritative sources       │     │ │    │
│  │ │ └──────────────────────────────────────────────────────┘     │ │    │
│  │ │                                                                │ │    │
│  │ │ OUTPUTS:                                                       │ │    │
│  │ │ - citations: [{title, authors, year, venue, DOI/URL,         │ │    │
│  │ │              tier, relevance_score, key_finding}]             │    │
│  │ │ - coverage_rating: [comprehensive/good/limited/poor]         │    │
│  │ │ - gaps_identified: [{topic, priority, queued_for_crawl}]     │ │    │
│  │ └──────────────────────────────────────────────────────────────┘ │    │
│  │                                                                    │    │
│  │ QUALITY GATE: At least 1 academic/authoritative source surfaced; │    │
│  │               coverage rating provided                              │    │
│  └────────────────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────────────┘
                                      │
                                      ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                          STEP 5: ADVISORY SYNTHESIS                         │
│  ┌────────────────────────────────────────────────────────────────────┐    │
│  │ sub-advisor                                                       │    │
│  │ ┌──────────────────────────────────────────────────────────────┐ │    │
│  │ │ INPUTS: Core analysis scorecard + evidence bundle +          │ │    │
│  │ │         knowledge-base evidence                               │ │    │
│  │ │                                                                │ │    │
│  │ │ PROCESS:                                                       │ │    │
│  │ │ ┌──────────────────────────────────────────────────────┐     │ │    │
│  │ │ │ Conclusion Determination                                 │     │ │    │
│  │ │ │ - Select one of 4 declared categories:                   │     │ │    │
│  │ │ │   * Optimal Dryer                                        │     │ │    │
│  │ │ │   * Conditional (backup required)                        │     │    │
│  │ │ │   * Quality/Drying Risk                                  │     │ │    │
│  │ │ │   * Inconclusive                                        │     │ │    │
│  │ │ └──────────────────────────────────────────────────────┘     │ │    │
│  │ │                                                                │ │    │
│  │ │ ┌──────────────────────────────────────────────────────┐     │ │    │
│  │ │ │ Scenario Development                                     │     │ │    │
│  │ │ │ - Build best/base/worst case scenarios                  │     │ │    │
│  │ │ │ - Define conditions and probabilities                    │     │ │    │
│  │ │ │ - Estimate outcomes for each scenario                    │     │ │    │
│  │ │ └──────────────────────────────────────────────────────┘     │ │    │
│  │ │                                                                │ │    │
│  │ │ ┌──────────────────────────────────────────────────────┐     │ │    │
│  │ │ │ Risk Assessment                                          │     │ │    │
│  │ │ │ - Identify minimum 3 key risks                           │     │ │    │
│  │ │ │ - Assess probability and impact                          │     │ │    │
│  │ │ │ - Define mitigation strategies                            │     │ │    │
│  │ │ └──────────────────────────────────────────────────────┘     │ │    │
│  │ │                                                                │ │    │
│  │ │ ┌──────────────────────────────────────────────────────┐     │ │    │
│  │ │ │ Evidence Chain Construction                             │     │ │    │
│  │ │ │ - Link each claim to ≥1 cited source                    │     │ │    │
│  │ │ │ - Flag analyst judgments explicitly                      │     │ │    │
│  │ │ │ - Ensure traceability for all assertions                 │     │ │    │
│  │ │ └──────────────────────────────────────────────────────┘     │ │    │
│  │ │                                                                │ │    │
│  │ │ ┌──────────────────────────────────────────────────────┐     │ │    │
│  │ │ │ Disclosure Preparation                                   │     │ │    │
│  │ │ │ - Prepend mandatory notice before conclusion            │     │ │    │
│  │ │ │ - List all limitations and assumptions                  │     │ │    │
│  │ │ │ - Disclose data availability issues                     │     │ │    │
│  │ │ └──────────────────────────────────────────────────────┘     │ │    │
│  │ │                                                                │ │    │
│  │ │ ┌──────────────────────────────────────────────────────┐     │ │    │
│  │ │ │ Recommendation Formulation                              │     │ │    │
│  │ │ │ - Define recommended next steps                         │     │    │
│  │ │ │ - Specify actions and priorities                         │     │ │    │
│  │ │ │ - Include monitoring requirements                         │     │ │    │
│  │ │ └──────────────────────────────────────────────────────┘     │ │    │
│  │ │                                                                │ │    │
│  │ │ OUTPUTS:                                                       │ │    │
│  │ │ - conclusion: [category]                                       │    │
│  │ │ - scenarios: [best, base, worst]                              │    │
│  │ │ - key_risks: [{risk, probability, impact, mitigation}]         │    │
│  │ │ - evidence_chain: [{claim, sources}]                           │    │
│  │ │ - remediation: [recommended actions]                            │    │
│  │ │ - disclosure: [mandatory notice]                                │    │
│  │ └──────────────────────────────────────────────────────────────┘ │    │
│  │                                                                    │    │
│  │ QUALITY GATE: Conclusion is exactly one of declared categories;   │    │
│  │               disclosure appears before conclusion                 │    │
│  └────────────────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────────────┘
                                      │
                                      ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                          STEP 6: QUALITY GATE ENFORCEMENT                     │
│  ┌────────────────────────────────────────────────────────────────────┐    │
│  │ Main Harness Quality Control                                       │    │
│  │ ┌──────────────────────────────────────────────────────────────┐ │    │
│  │ │ Universal Gates (U1-U6)                                       │ │    │
│  │ │                                                                │ │    │
│  │ │ U1: ≥3 sources cited, ≥1 academic/authoritative               │ │    │
│  │ │     Auto-Fix: Fetch from knowledge base / evidence collector   │ │    │
│  │ │     Enforcement: Append missing sources before delivery        │ │    │
│  │ │                                                                │ │    │
│  │ │ U2: Disclosure/limitations before recommendation               │ │    │
│  │ │     Auto-Fix: Prepend standard disclosure                      │ │    │
│  │ │     Enforcement: Block output until disclosure present         │ │    │
│  │ │                                                                │ │    │
│  │ │ U3: Evidence hierarchy stated per source (Tier 1-4)            │ │    │
│  │ │     Auto-Fix: Annotate source tiers                            │ │    │
│  │ │     Enforcement: Tag each source with tier label               │ │    │
│  │ │                                                                │ │    │
│  │ │ U4: Language matches user preference                            │ │    │
│  │ │     Auto-Fix: Translate output                                  │ │    │
│  │ │     Enforcement: Run Pre-Flight language detection            │ │    │
│  │ │                                                                │ │    │
│  │ │ U5: Output uses declared template (all sections)               │ │    │
│  │ │     Auto-Fix: Reformat to template                             │ │    │
│  │ │     Enforcement: Check mandatory sections present              │ │    │
│  │ │                                                                │ │    │
│  │ │ U6: Every claim traceable to ≥1 source or flagged             │ │    │
│  │ │     Auto-Fix: Flag unsupported claims                           │ │    │
│  │ │     Enforcement: Mark each claim with source or [judgment]      │ │    │
│  │ └──────────────────────────────────────────────────────────────┘ │    │
│  │                                                                │     │    │
│  │ ┌──────────────────────────────────────────────────────────────┐ │    │
│  │ │ Domain Gates (G1-G4)                                         │ │    │
│  │ │                                                                │ │    │
│  │ │ G1: Drying kinetics modeled (moisture ratio)                  │ │    │
│  │ │     Auto-Fix: Model kinetics                                  │ │    │
│  │ │     Enforcement: Require for output                           │ │    │
│  │ │                                                                │ │    │
│  │ │ G2: Collector/airflow sized                                    │ │    │
│  │ │     Auto-Fix: Size collector/airflow                          │ │    │
│  │ │     Enforcement: Require for output                           │ │    │
│  │ │                                                                │ │    │
│  │ │ G3: T/RH for quality set                                      │ │    │
│  │ │     Auto-Fix: Set T/RH                                        │ │    │
│  │ │     Enforcement: Require for output                           │ │    │
│  │ │                                                                │ │    │
│  │ │ G4: Heat-pump/backup & economics                               │ │    │
│  │ │     Auto-Fix: Add backup/economics                             │ │    │
│  │ │     Enforcement: Require for output                           │ │    │
│  │ └──────────────────────────────────────────────────────────────┘ │    │
│  │                                                                    │    │
│  │ Enforcement Protocol:                                             │    │
│  │ - Apply each gate in order                                        │    │
│  │ - On failure, run Auto-Fix                                        │    │
│  │ - After 2 failed retries, emit explicit limitation notice          │    │
│  │ - Continue to next gate                                          │    │
│  │ - Final gate check before output delivery                         │    │
│  │                                                                    │    │
│  │ ┌──────────────────────────────────────────────────────────────┐ │    │
│  │ │ Graceful Degradation Levels                                   │ │    │
│  │ │                                                                │ │    │
│  │ │ Level 0: All primary sources reachable                        │ │    │
│  │ │         → Full evidenced analysis                              │ │    │
│  │ │                                                                │ │    │
│  │ │ Level 1: Some primary sources fail                            │ │    │
│  │ │         → Use secondary sources + flag substitutions            │ │    │
│  │ │                                                                │ │    │
│  │ │ Level 2: Most live sources fail                               │ │    │
│  │ │         → Knowledge base only + flag "historical context"       │ │    │
│  │ │                                                                │ │    │
│  │ │ Level 3: Required input missing/stale                          │ │    │
│  │ │         → Proceed with available + mark "DATA UNAVAILABLE"      │ │    │
│  │ │                                                                │ │    │
│  │ │ Level 4: All sources + knowledge base fail                     │ │    │
│  │ │         → Emit "DATA UNAVAILABLE" notice (no fabrication)       │ │    │
│  │ └──────────────────────────────────────────────────────────────┘ │    │
│  └────────────────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────────────┘
                                      │
                                      ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                          FINAL OUTPUT DELIVERY                                │
│                                                                             │
│  ┌────────────────────────────────────────────────────────────────────┐    │
│  │ Structured Report                                                   │    │
│  │ - Executive Summary                                                  │    │
│  │ - Inputs & Scope                                                     │    │
│  │ - Evidence Collected (with sources, dates, tiers)                    │    │
│  │ - Analysis / Scorecard                                              │    │
│  │ - Action / Control Plan                                              │    │
│  │ - Academic & Research Evidence (3-5 citations)                      │    │
│  │ - ⚠️ Disclosure / Limitations (mandatory before conclusion)           │    │
│  │ - Recommendation / Conclusion                                        │    │
│  │ - Post-Execution Gate Checklist                                     │    │
│  └────────────────────────────────────────────────────────────────────┘    │
│                                                                             │
│  ┌────────────────────────────────────────────────────────────────────┐    │
│  │ Post-Execution Verification                                         │    │
│  │ - [U1] ✓ ≥3 sources cited, ≥1 academic/authoritative               │    │
│  │ - [U2] ✓ Disclosure/limitations present                            │    │
│  │ - [U3] ✓ Evidence hierarchy stated                                  │    │
│  │ - [U4] ✓ Language matches preference                               │    │
│  │ - [U5] ✓ Output uses template                                      │    │
│  │ - [U6] ✓ Claims traceable to sources                               │    │
│  │ - [G1] ✓ Drying kinetics modeled                                   │    │
│  │ - [G2] ✓ Collector/airflow sized                                   │    │
│  │ - [G3] ✓ T/RH for quality set                                      │    │
│  │ - [G4] ✓ Heat-pump/backup & economics                              │    │
│  │                                                                    │    │
│  │ Degradation Level: [0-4]                                           │    │
│  │ Limitations Flagged: [X]                                           │    │
│  └────────────────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────────────┘

---

## Knowledge Pipeline Integration Diagram

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                         KNOWLEDGE UPDATE PIPELINE                                │
└─────────────────────────────────────────────────────────────────────────────────┘
                                      │
                                      ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                          SCHEDULED CRAWL                                        │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ Cron Schedules                                                            │  │
│  │                                                                            │  │
│  │ Weekly Academic Update (Mondays 8:00 AM):                                 │  │
│  │ 0 8 * * 1 python tools/knowledge_updater.py >> logs/knowledge_update.log │  │
│  │                                                                            │  │
│  │ Daily News Update (Daily 7:00 AM):                                         │  │
│  │ 0 7 * * * python tools/knowledge_updater.py --news-only \                │  │
│  │              >> logs/knowledge_news.log 2>&1                               │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────────┘
                                      │
                                      ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                          DATA SOURCES                                          │
│  ┌──────────────────────┐  ┌──────────────────────┐  ┌──────────────────────┐ │
│  │   ArXiv API          │  │  Semantic Scholar    │  │   RSS Feeds          │ │
│  │   (Academic Papers)  │  │  (Citation DB)       │  │   (News/Updates)     │ │
│  │                      │  │                      │  │                      │ │
│  │ - physics.flu-dyn   │  │ - Title/Authors      │  │ - Industry news      │ │
│  │ - physics.chem-ph  │  │ - Venue/Year         │  │ - Product updates    │ │
│  │ - cs.AI             │  │ - Citations          │  │ - Regulatory changes │ │
│  │ - cs.CE             │  │ - External IDs       │  │ - Market data        │ │
│  └──────────────────────┘  └──────────────────────┘  └──────────────────────┘ │
│              │                         │                         │             │
│              └─────────────────────────┴─────────────────────────┘            │
│                                      │                                            │
│                                      ▼                                            │
│                        ┌──────────────────────────────┐                             │
│                        │  Candidate Entries          │                             │
│                        │  [Title, Authors, Year, ...] │                             │
│                        └──────────────────────────────┘                             │
└─────────────────────────────────────────────────────────────────────────────────┘
                                      │
                                      ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                          DEDUPLICATION & SCORING                                │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ SHA256 Deduplication                                                      │  │
│  │ - Hash DOI/URL (case-insensitive, whitespace-trimmed)                     │  │
│  │ - Check against existing hashes in SECOND-KNOWLEDGE-BRAIN.md              │  │
│  │ - Skip already-present entries                                            │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
│                                      │                                          │
│                                      ▼                                          │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ Composite Scoring (0-10 scale)                                           │  │
│  │ Score = (recency × 0.4) + (relevance × 0.4) + (citation × 0.2)           │  │
│  │                                                                            │  │
│  │ Recency: max(0, 1 - days_old / 730) [2-year window]                      │  │
│  │ Relevance: keyword_hits / total_keywords                                  │  │
│  │ Citation: log1p(citations) / log1p(1000)                                 │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
│                                      │                                          │
│                                      ▼                                          │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ Ranking & Selection                                                      │  │
│  │ - Sort by relevance score (descending)                                  │  │
│  │ - Select top N entries (max_new_entries_per_run = 20)                    │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────────┘
                                      │
                                      ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                          APPEND TO KNOWLEDGE BASE                              │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ Format Entry                                                              │  │
│  │ ### YYYY-MM-DD — Title                                                    │  │
│  │ - **Authors:** Author1, Author2, Author3                                  │  │
│  │ - **Year:** YYYY                                                          │  │
│  │ - **Venue:** Journal/Conference                                           │  │
│  │ - **DOI/URL:** https://doi.org/...                                        │  │
│  │ - **Relevance Score:** X.XX/10                                            │  │
│  │ - **Tier:** 1-4                                                           │  │
│  │ - **Key Finding:** Abstract excerpt                                        │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
│                                      │                                          │
│                                      ▼                                          │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ Append to SECOND-KNOWLEDGE-BRAIN.md                                       │  │
│  │ - Locate "## 7. Knowledge Update Log" section                            │  │
│  │ - If not exists, create section                                          │  │
│  │ - Append formatted entries                                                │  │
│  │ - Write atomically to prevent corruption                                  │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────────┘
                                      │
                                      ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                          COMPLETION & LOGGING                                   │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ Statistics Logging                                                        │  │
│  │ - Total candidates fetched                                                │  │
│  │ - Total new entries added                                                 │  │
│  │ - Entries by source                                                       │  │
│  │ - Failed sources                                                          │  │
│  │ - Duration and timestamps                                                  │  │
│  │ - Errors encountered                                                      │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
│                                      │                                          │
│                                      ▼                                          │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ Lifecycle Event Emission                                                  │  │
│  │ - Emit LifecycleEvent.KNOWLEDGE_UPDATE                                   │  │
│  │ - Hook system monitoring                                                  │  │
│  │ - Performance tracking                                                    │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
│                                      │                                          │
│                                      ▼                                          │
│                    ┌──────────────────────────────┐                             │
│                    │ READY FOR NEXT ANALYSIS      │                             │
│                    │ Knowledge base updated with   │                             │
│                    │ latest domain evidence       │                             │
│                    └──────────────────────────────┘                             │
└─────────────────────────────────────────────────────────────────────────────────┘

---

## Configuration & Hooks Integration Diagram

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                    CONFIGURATION MANAGEMENT SYSTEM                               │
└─────────────────────────────────────────────────────────────────────────────────┘
                                      │
                                      ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                          CONFIGURATION HIERARCHY                                │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ Environment Variables (Override All)                                    │  │
│  │ - ENVIRONMENT, LOG_LEVEL, LLM_MODEL, etc.                                │  │
│  │ - Feature flags, API endpoints, timeouts                                 │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
│                                      │                                          │
│                                      ▼                                          │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ SkillConfig (config/settings.py)                                        │  │
│  │ - LLMConfig: Model parameters, caching                                    │  │
│  │ - KnowledgeConfig: Crawl schedules, scoring                              │  │
│  │ - APIConfig: Endpoints, retries                                          │  │
│  │ - FeatureFlags: Enable/disable capabilities                             │  │
│  │ - QualityGateConfig: Enforcement parameters                             │  │
│  │ - PathConfig: File system paths                                           │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
│                                      │                                          │
│                                      ▼                                          │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ Type-Safe Validation                                                      │  │
│  │ - Range checks on numerical parameters                                   │  │
│  │ - Path existence validation                                               │  │
│  │ - Enum validation for categorical values                                  │  │
│  │ - Cross-field constraint validation                                       │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────────┘
                                      │
                                      ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                          LIFECYCLE HOOKS SYSTEM                                │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ HookManager (config/hooks.py)                                            │  │
│  │ - Event registration and emission                                        │  │
│  │ - Priority-based execution                                                │  │
│  │ - One-time hook support                                                   │  │
│  │ - Event history tracking                                                  │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
│                                      │                                          │
│                                      ▼                                          │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ Lifecycle Events                                                          │  │
│  │ - SKILL_INVOKED: When main skill starts                                  │  │
│  │ - SUB_SKILL_START: Before each sub-skill                                 │  │
│  │ - SUB_SKILL_COMPLETE: After successful sub-skill                         │  │
│  │ - SUB_SKILL_ERROR: On sub-skill failure                                  │  │
│  │ - QUALITY_GATE_PASS: After gate check succeeds                           │  │
│  │ - QUALITY_GATE_FAIL: When gate check fails                                │  │
│  │ - AUTO_FIX_ATTEMPT: During auto-fix execution                            │  │
│  │ - DEGRADATION_CHANGE: When degradation level changes                     │  │
│  │ - KNOWLEDGE_UPDATE: After knowledge crawl                                 │  │
│  │ - OUTPUT_GENERATED: When final report is ready                            │  │
│  │ - SKILL_COMPLETE: On successful completion                                │  │
│  │ - SKILL_ERROR: On unrecoverable error                                     │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
│                                      │                                          │
│                                      ▼                                          │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ Built-in Hooks                                                            │  │
│  │ - log_invocation: Log skill invocations                                   │  │
│  │ - log_error: Log sub-skill errors                                         │  │
│  │ - track_quality_gate_failures: Monitor gate performance                   │  │
│  │ - log_degradation_changes: Track data availability                        │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
│                                      │                                          │
│                                      ▼                                          │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ Custom Hooks (User-Defined)                                              │  │
│  │ - @on(LifecycleEvent.SUB_SKILL_START)                                   │  │
│  │ - def custom_monitoring(context): ...                                     │  │
│  │ - Register custom callbacks for monitoring, logging, analytics             │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────────┘

---

## Error Recovery & Degradation Flow Diagram

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                    ERROR HANDLING & GRACEFUL DEGRADATION                       │
└─────────────────────────────────────────────────────────────────────────────────┘
                                      │
                                      ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                          ERROR DETECTION                                       │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ Error Types                                                              │  │
│  │ - SOURCE_TIMEOUT: No response in 30s                                     │  │
│  │ - INVALID_INPUT: Out-of-range / schema mismatch                           │  │
│  │ - MISSING_INPUT: Required field absent                                    │  │
│  │ - STALE_READING: Timestamp too old                                        │  │
│  │ - KNOWLEDGE_BASE_MISS: No matches in KB                                   │  │
│  │ - CONFLICTING_ACTIONS: Mutually exclusive requirements                    │  │
│  │ - ENVELOPE_UNAVAILABLE: No setpoint for object/stage                      │  │
│  │ - OBJECT_CLASS_AMBIGUOUS: Classification unclear                          │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────────┘
                                      │
                                      ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                          RECOVERY PROTOCOL                                     │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ SOURCE_TIMEOUT                                                            │  │
│  │ - Retry with alternate source (max 3 retries)                             │  │
│  │ - Fallback to secondary aggregate sources                                 │  │
│  │ - If all fail, use knowledge base + flag "historical context"             │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ INVALID_INPUT                                                              │  │
│  │ - Ask user to confirm value (max 2 retries)                               │  │
│  │ - If no response, proceed with reasonable assumption + flag              │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ MISSING_INPUT                                                              │  │
│  │ - Proceed with available variables                                       │  │
│  │ - Mark missing field as "DATA UNAVAILABLE"                               │  │
│  │ - Do not fabricate or estimate missing values                             │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ STALE_READING                                                              │  │
│  │ - Flag with timestamp                                                    │  │
│  │ - Request user confirmation or refresh                                    │  │
│  │ - Proceed with flag if no response                                        │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ KNOWLEDGE_BASE_MISS                                                        │  │
│  │ - WebSearch gap-fill (max 2 queries)                                     │  │
│  │ - Queue topic for next crawl run                                         │  │
│  │ - If no results, flag gap in disclosure                                  │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ CONFLICTING_ACTIONS                                                        │  │
│  │ - Apply stated precedence rules                                          │  │
│  │ - Document conflict in disclosure                                         │  │
│  │ - Ask user for resolution if critical                                     │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ ENVELOPE_UNAVAILABLE                                                        │  │
│  │ - Use genus/category fallback + flag                                     │  │
│  │ - If no category available, mark "DATA UNAVAILABLE"                      │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ OBJECT_CLASS_AMBIGUOUS                                                    │  │
│  │ - Ask user to confirm classification (max 2 retries)                     │  │
│  │ - If no response, use most likely class + flag                           │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────────┘
                                      │
                                      ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                          DEGRADATION LEVEL ADJUSTMENT                          │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ Level 0 → Level 1                                                         │  │
│  │ Trigger: Some primary sources fail                                        │  │
│  │ Action: Use secondary sources + flag each substitution                   │  │
│  │ Banner: "LIMITATION NOTICE - Level 1: Some data sources substituted"       │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ Level 1 → Level 2                                                         │  │
│  │ Trigger: Most live sources fail                                           │  │
│  │ Action: Knowledge base only + flag "historical context as of [date]"      │  │
│  │ Banner: "LIMITATION NOTICE - Level 2: Using historical data"              │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ Level 2 → Level 3                                                         │  │
│  │ Trigger: Required input variable missing/stale                            │  │
│  │ Action: Proceed with available variables + mark missing "DATA UNAVAILABLE"│  │
│  │ Banner: "LIMITATION NOTICE - Level 3: Partial data availability"          │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────────┐  │
│  │ Level 3 → Level 4                                                         │  │
│  │ Trigger: All sources AND knowledge base fail                             │  │
│  │ Action: Emit "DATA UNAVAILABLE" notice (no analysis)                      │  │
│  │ Banner: "DATA UNAVAILABLE - Unable to perform analysis"                  │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────────┘

---

**Notes:**
- All diagrams use ASCII art for compatibility and ease of maintenance
- Follow standard flowchart conventions: rectangles for processes, diamonds for decisions, cylinders for data storage
- Arrows indicate data flow and execution sequence
- Parallel paths indicate simultaneous operations
- Feedback loops are shown with return arrows
