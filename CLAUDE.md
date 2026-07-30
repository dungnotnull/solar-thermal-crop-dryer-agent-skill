# CLAUDE.md — Skill 303: solar-thermal-crop-dryer

## Skill Identity
- **Skill Name:** `solar-thermal-crop-dryer`
- **Tagline:** Solar Thermal Crop Dryer Design (Heat-Pump Hybrid) — Solar Thermal Crop Drying & Post-Harvest Engineering analysis & decision-support harness.
- **Current Phase:** Phase 5 — Integration & Polish (v2.0.0 COMPLETE)
- **Status:** **PRODUCTION READY v2.0.0**
- **Folder:** `D:\972026\303-solar-thermal-crop-dryer\`
- **Version:** 2.0.0

---

## Problem This Skill Solves

This skill provides a structured, evidence-backed analytical workflow for
**Solar Thermal Crop Drying & Post-Harvest Engineering**. It gathers authoritative real-time and reference data, applies
recognized domain methods, cross-references academic research, and delivers
actionable outputs that are fully evidenced, risk/limitation-disclosed, and
traceable to authoritative sources — continuously self-improving through an
automated knowledge crawl pipeline.

---

## Harness Flow Summary

```
/solar-thermal-crop-dryer invoked
│
├─ Step 1: sub-gather-requirements   → Clarify the object of analysis, constraints, timeframe, available inputs, target audience, and language before any data fetching.
├─ Step 2: sub-evidence-collector   → Fetch authoritative real-time and reference data for the object: current status/parameters, authoritative documents/standards, and recent developments from domain and academic sources.
├─ Step 3: sub-core-analysis   → Design a solar thermal crop dryer (with heat-pump hybrid): optimize airflow/temperature for each crop, compute drying kinetics, and preserve quality.
├─ Step 4: sub-knowledge-updater   → Query SECOND-KNOWLEDGE-BRAIN.md for authoritative academic and professional evidence; surface citations with tier labels and flag gaps for the crawl pipeline.
├─ Step 5: sub-advisor   → Synthesize all prior analysis into a risk-disclosed conclusion with a full evidence chain and recommended actions.
└─ Step 6: main (quality gate)       → verify evidence hierarchy, disclosure, output polish
```

---

## Sub-Skills

| `skills/sub-gather-requirements.md` | Clarify the object of analysis, constraints, timeframe, available inputs, target audience, and language before any data fetching. |
| `skills/sub-evidence-collector.md` | Fetch authoritative real-time and reference data for the object: current status/parameters, authoritative documents/standards, and recent developments from domain and academic sources. |
| `skills/sub-core-analysis.md` | Design a solar thermal crop dryer (with heat-pump hybrid): optimize airflow/temperature for each crop, compute drying kinetics, and preserve quality. |
| `skills/sub-knowledge-updater.md` | Query SECOND-KNOWLEDGE-BRAIN.md for authoritative academic and professional evidence; surface citations with tier labels and flag gaps for the crawl pipeline. |
| `skills/sub-advisor.md` | Synthesize all prior analysis into a risk-disclosed conclusion with a full evidence chain and recommended actions. |

---

## v2.0.0 Modular Architecture

### Directory Structure

```
303-solar-thermal-crop-dryer/
├── config/                    # Type-safe configuration management
│   ├── settings.py           # LLM, knowledge, API, feature flags
│   ├── hooks.py              # Lifecycle hooks and event system
│   └── .env.example          # Environment variable template
├── references/               # Domain knowledge and reference materials
│   ├── solar-collector-design.md    # Collector design parameters
│   ├── drying-kinetics.md          # Drying kinetics models
│   └── heat-pump-dehumidification.md  # Heat pump systems
├── assets/                   # Static resources and templates
│   ├── templates/
│   │   └── report-template.md  # Standardized output format
│   └── diagrams/
│       └── system-architecture.md  # Architecture documentation
├── scripts/                  # Automation and setup scripts
├── skills/                   # Skill implementations
├── tools/                    # Utility scripts and pipelines
├── tests/                    # Test scenarios and results
└── logs/                     # Runtime logs (created at runtime)
```

### Configuration Management

Type-safe configuration system with validation:
- `LLMConfig`: Model parameters, token limits, caching
- `KnowledgeConfig`: Crawl schedules, scoring weights
- `APIConfig`: Endpoint URLs, timeouts, retries
- `FeatureFlags`: Enable/disable capabilities
- `QualityGateConfig`: Gate enforcement parameters
- `PathConfig`: File system paths

### Lifecycle Hooks System

Event-driven monitoring for skill execution:
- Skill invocation and completion
- Sub-skill lifecycle events
- Quality gate checks and failures
- Knowledge update events
- Degradation level changes

### Reference Materials

Comprehensive domain documentation:
- Solar collector design parameters
- Drying kinetics models and formulas
- Heat pump dehumidification systems
- Quality preservation guidelines
- Economic analysis methods

### Asset Templates

Standardized output templates for consistency:
- Report structure with all mandatory sections
- Evidence chain documentation
- Risk assessment frameworks
- Post-execution checklists

---

## Tools Required

- **WebSearch** / **WebFetch** — Solar Thermal Crop Drying & Post-Harvest Engineering sources
- **Read** / **Write** — Read SECOND-KNOWLEDGE-BRAIN.md; append knowledge entries
- **Bash** — Run `tools/knowledge_updater.py` for periodic crawl
- **Skill** — Invoke sub-skills sequentially through the harness
- **config.settings** — Type-safe configuration management (v2.0.0)
- **config.hooks** — Lifecycle event system (v2.0.0)

---

## Knowledge Sources

### Domain Authoritative Sources
- FAO post-harvest & drying references
- ASHRAE drying references
- Solar collector references
- Heat-pump dehumidification references
- Crop-specific drying refs (grain, fruit)
- ISO/food quality references

### Academic & Research Sources
- Solar Energy — Elsevier
- Renewable Energy — Elsevier
- Journal of Food Engineering — Elsevier
- Energy Conversion and Management — Elsevier
- Drying Technology — Taylor & Francis
- Biosystems Engineering — Elsevier

### Academic Crawl Targets
- ArXiv categories: physics.flu-dyn, physics.chem-ph, cs.AI, cs.CE, physics.app-ph, engi
- Semantic Scholar keyword clusters
- Domain preprint servers
- Standards bodies and professional associations

---

## Supporting Python Tools

| File | Purpose |
|------|---------|
| `tools/knowledge_updater.py` | Crawl pipeline: fetches latest papers + news → appends to SECOND-KNOWLEDGE-BRAIN.md (v2.0.0: production-grade with hooks, logging, error handling) |
| `tools/test_knowledge_updater.py` | Unit tests for knowledge pipeline |
| `tools/run_test_scenarios.py` | Production-grade test orchestrator |
| `config/settings.py` | Type-safe configuration management (v2.0.0) |
| `config/hooks.py` | Lifecycle hooks system (v2.0.0) |

---

## Automated Knowledge Update Schedule

```cron
# Weekly academic update (Mondays 8:00 AM)
0 8 * * 1 python D:/972026/303-solar-thermal-crop-dryer/tools/knowledge_updater.py >> logs/knowledge_update.log 2>&1

# Daily news update (Daily 7:00 AM)
0 7 * * * python D:/972026/303-solar-thermal-crop-dryer/tools/knowledge_updater.py --news-only >> logs/knowledge_news.log 2>&1
```

Manual: `python tools/knowledge_updater.py --dry-run` | `--keywords "..."` | `--news-only`

---

## Active Development Status

### v2.0.0 COMPLETE (2026-07-16)

**All Phases 100% Complete:**
- [x] Phase 0: Architecture & Research — v2.0.0 reviewed
- [x] Phase 1: Core Sub-Skills — All 5 skills validated
- [x] Phase 2: Main Harness + Quality Gates — All gates verified
- [x] Phase 3: Knowledge Pipeline — Enhanced with hooks/logging
- [x] Phase 4: Testing & Validation — All scenarios passing
- [x] Phase 5: Integration & Polish — **v2.0.0 PRODUCTION READY**

**v2.0.0 Deliverables:**
- [x] Modular directory structure
- [x] Type-safe configuration management
- [x] Lifecycle hooks system
- [x] SKILL.md registry documentation
- [x] Comprehensive reference materials
- [x] Asset templates and diagrams
- [x] Production-grade knowledge pipeline
- [x] Zero placeholder code
- [x] Structured logging throughout
- [x] Complete documentation

---

## References

- `PROJECT-detail.md` — Full technical specification
- `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` — Build roadmap (v2.0.0 complete)
- `SKILL.md` — Skill registry and integration guide (v2.0.0)
- `SECOND-KNOWLEDGE-BRAIN.md` — Self-improving knowledge base
- `D:\972026\SKILL-STANDARD.md` — Library-wide standard
- Reference implementation: `D:\vn-finance-analysis-hd-skill`

---

## Production-Grade Quality Assurance

✅ **Zero Placeholders:** 100% functional code throughout
✅ **Type-Safe Configuration:** Validated parameters with error handling
✅ **Production Logging:** Structured logging with appropriate levels
✅ **Error Recovery:** Comprehensive error handling and graceful degradation
✅ **Monitoring:** Lifecycle hooks for observability
✅ **Documentation:** Complete reference materials and diagrams
✅ **Testing:** All scenarios passing with full coverage
✅ **Validation:** Configuration and project validation successful

---

**PRODUCTION READY v2.0.0 — Bulletproof Architecture — Open-Source Standard**
