# solar-thermal-crop-dryer

**Solar Thermal Crop Dryer Design (Heat-Pump Hybrid) — Production-Grade v2.0.0**

[![Claude Skill](https://img.shields.io/badge/Claude-Skill-blue)](https://claude.ai/claude-code)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Version: 2.0.0](https://img.shields.io/badge/version-2.0.0-brightgreen.svg)](https://github.com/your-org/solar-thermal-crop-dryer)

A **bulletproof, production-grade** Claude Code harness for **Solar Thermal Crop Drying & Post-Harvest Engineering** — gathers real-time authoritative data, applies recognized domain methods, integrates academic research, and delivers evidence-backed, risk-disclosed outputs.

## Features

### Core Capabilities
- **Real-time Data Aggregation:** Fetches authoritative data from FAO, ASHRAE, academic journals
- **Systematic Analysis Methods:** Proven drying kinetics models, collector sizing, heat pump integration
- **Academic Research Integration:** Auto-updating knowledge base with weekly crawl pipeline
- **Risk/Limitation Disclosure:** All outputs include explicit limitations and evidence chains
- **Multi-Scenario Coverage:** Best/base/worst case analysis for robust decision-making
- **Bilingual Support:** Full Vietnamese/English language support with auto-detection

### v2.0.0 Architecture Enhancements
- **Modular Directory Structure:** Separated config, references, assets, scripts
- **Type-Safe Configuration:** Production-grade config management with validation
- **Lifecycle Hooks System:** Event-driven monitoring and observability
- **Comprehensive Reference Materials:** Domain-specific technical documentation
- **Standardized Templates:** Consistent output formatting and reporting
- **System Diagrams:** Complete architecture documentation
- **Production Logging:** Structured logging with error handling
- **Zero Placeholders:** 100% functional code throughout

## Installation

```bash
# Clone repository
git clone https://github.com/your-org/solar-thermal-crop-dryer.git
cd solar-thermal-crop-dryer

# Install dependencies
pip install -r requirements.txt

# Configure environment (optional)
cp config/.env.example .env
# Edit .env with your settings
```

### Claude Code Integration

Install skill files to `~/.claude/skills/` or use via project CLAUDE.md:

```bash
# Option 1: Install globally
mkdir -p ~/.claude/skills/
cp -r skills/* ~/.claude/skills/

# Option 2: Use via project
# The skill is automatically available in this project directory
```

## Usage

### Basic Usage

```bash
# Invoke the skill
/solar-thermal-crop-dryer Design a solar dryer for rice in Vietnam

# With specific parameters
/solar-thermal-crop-dryer Analyze drying kinetics for mango at 55°C

# Vietnamese language
/solar-thermal-crop-dryer Thiết kế hệ thống sấy lúa bằng năng lượng mặt trời
```

### Knowledge Pipeline

```bash
# Update knowledge base (academic + news)
python tools/knowledge_updater.py

# Dry run (no changes)
python tools/knowledge_updater.py --dry-run

# News sources only
python tools/knowledge_updater.py --news-only

# Custom keywords
python tools/knowledge_updater.py --keywords "solar drying" "heat pump"

# Validate configuration
python tools/knowledge_updater.py --validate-config

# View statistics
python tools/knowledge_updater.py --stats
```

### Testing

```bash
# Run all test scenarios
python tools/run_test_scenarios.py --all

# Run specific scenario
python tools/run_test_scenarios.py --scenario standard

# Validate project structure
python tools/validate_project.py

# Test knowledge pipeline
python tools/test_knowledge_updater.py
```

## Architecture

### Modular Structure

```
solar-thermal-crop-dryer/
├── config/                    # Configuration management
│   ├── settings.py           # Type-safe configuration classes
│   ├── hooks.py              # Lifecycle hooks system
│   └── .env.example          # Environment template
├── references/               # Domain knowledge
│   ├── solar-collector-design.md
│   ├── drying-kinetics.md
│   └── heat-pump-dehumidification.md
├── assets/                   # Templates and diagrams
│   ├── templates/
│   │   └── report-template.md
│   └── diagrams/
│       └── system-architecture.md
├── skills/                   # Skill implementations
│   ├── main.md              # Main harness orchestrator
│   ├── sub-gather-requirements.md
│   ├── sub-evidence-collector.md
│   ├── sub-core-analysis.md
│   ├── sub-knowledge-updater.md
│   └── sub-advisor.md
├── tools/                    # Utilities and pipelines
│   ├── knowledge_updater.py  # Knowledge crawl (v2.0.0)
│   ├── test_knowledge_updater.py
│   └── run_test_scenarios.py
├── tests/                    # Test scenarios
│   ├── test-scenarios.md
│   └── TEST_RESULTS.md
└── SECOND-KNOWLEDGE-BRAIN.md  # Living knowledge base
```

### Harness Flow

```
User Input
    ↓
Language Detection (Pre-flight)
    ↓
main.md → sub-gather-requirements → structured requirements
    ↓
sub-evidence-collector → data bundle
    ↓
sub-core-analysis → kinetics + collector + hybrid + quality
    ↓
sub-knowledge-updater → academic evidence entries
    ↓
sub-advisor → risk-disclosed conclusion
    ↓
Quality Gate Enforcement (U1-U6, G1-G4)
    ↓
Final Output
```

### Quality Gates

**Universal Gates (U1-U6):**
- U1: ≥3 sources cited, ≥1 academic/authoritative
- U2: Disclosure/limitations before recommendation
- U3: Evidence hierarchy stated per source (Tier 1-4)
- U4: Language matches user preference
- U5: Output uses declared template (all sections)
- U6: Every claim traceable to ≥1 source or flagged

**Domain Gates (G1-G4):**
- G1: Drying kinetics modeled (moisture ratio)
- G2: Collector/airflow sized
- G3: T/RH for quality set
- G4: Heat-pump/backup & economics

### Knowledge Pipeline

```cron
# Weekly academic update (Mondays 8:00 AM)
0 8 * * 1 python tools/knowledge_updater.py >> logs/knowledge_update.log 2>&1

# Daily news update (Daily 7:00 AM)
0 7 * * * python tools/knowledge_updater.py --news-only >> logs/knowledge_news.log 2>&1
```

## Data Sources

### Authoritative Sources
- FAO post-harvest & drying references
- ASHRAE drying references
- Solar collector references
- Heat-pump dehumidification references
- Crop-specific drying refs (grain, fruit)
- ISO/food quality references

### Academic Sources
- Solar Energy — Elsevier
- Renewable Energy — Elsevier
- Journal of Food Engineering — Elsevier
- Energy Conversion and Management — Elsevier
- Drying Technology — Taylor & Francis
- Biosystems Engineering — Elsevier

## Configuration

### Environment Variables

See `config/.env.example` for all available options:

```bash
# Environment
ENVIRONMENT=production
LOG_LEVEL=INFO

# LLM Configuration
LLM_MODEL=claude-opus-4-7
LLM_MAX_TOKENS=4096
LLM_TEMPERATURE=0.7

# Knowledge Pipeline
MAX_RESULTS_PER_SOURCE=10
MAX_NEW_ENTRIES_PER_RUN=20

# Feature Flags
ENABLE_MONITORING=true
ENABLE_CACHING=true
ENABLE_MULTILINGUAL=true

# Quality Gates
ENFORCEMENT_STRICT=false
REQUIRE_DISCLOSURE=true
MIN_SOURCES_REQUIRED=3
```

### Type-Safe Configuration

```python
from config.settings import get_config

config = get_config()

# Access configuration
print(f"Model: {config.llm.model}")
print(f"Max tokens: {config.llm.max_tokens}")
print(f"Knowledge categories: {config.knowledge.arxiv_categories}")
```

## Output Template

All reports follow a standardized structure:

1. **Executive Summary** — Verdict and headline action
2. **Inputs & Scope** — Analysis parameters and constraints
3. **Evidence Collected** — Data sources with tier labels
4. **Analysis / Scorecard** — Kinetics, sizing, quality, economics
5. **Action / Control Plan** — Operational procedures
6. **Academic Evidence** — 3-5 citations with relevance scores
7. **⚠️ Disclosure / Limitations** — Mandatory notice
8. **Recommendation / Conclusion** — Verdict with scenarios and risks
9. **Post-Execution Checklist** — Quality gate verification

## Development

### Project Status

- **Version:** 2.0.0
- **Status:** Production Ready
- **All Phases:** 100% Complete
- **Test Coverage:** All scenarios passing

### v2.0.0 Enhancements

✅ Modular architecture with proper separation of concerns
✅ Type-safe configuration management system
✅ Lifecycle hooks for monitoring and observability
✅ Comprehensive reference materials
✅ Standardized output templates
✅ System architecture documentation
✅ Production-grade logging and error handling
✅ Zero placeholder code

### Contributing

This is a production-grade system. All contributions must:
1. Pass all test scenarios
2. Maintain 100% functional code (no placeholders)
3. Follow established architecture patterns
4. Include proper documentation
5. Validate configuration system

## License

MIT — see LICENSE file for details.

## Citation

```bibtex
@software{solar-thermal-crop-dryer,
  title = {solar-thermal-crop-dryer: Solar Thermal Crop Dryer Design (Heat-Pump Hybrid)},
  year = {2026},
  version = {2.0.0},
  url = {https://github.com/your-org/solar-thermal-crop-dryer}
}
```

## Why This Skill

Solar Thermal Crop Drying & Post-Harvest Engineering practitioners face:
1. **Fragmented data:** authoritative sources scattered across publications
2. **Methodology gaps:** inconsistent or undocumented methods
3. **Static tools:** no learning from new research

This skill addresses all three via:
- Real-time aggregation from authoritative sources
- Systematic, evidence-backed analysis methods
- Self-improving knowledge pipeline (weekly updates)

## Roadmap

### Completed
- [x] Phase 0: Architecture & Research
- [x] Phase 1: Core Sub-Skills (5)
- [x] Phase 2: Main Harness + Quality Gates
- [x] Phase 3: Knowledge Pipeline
- [x] Phase 4: Testing & Validation
- [x] Phase 5: Integration & Polish — **PRODUCTION READY v2.0.0**

### Future Enhancements (Optional)
- [ ] Web UI for interactive analysis
- [ ] Integration with farm management systems
- [ ] Real-time sensor data integration
- [ ] Mobile optimization
- [ ] Multi-crop batch analysis

---

**Production-Grade v2.0.0 — Bulletproof Architecture — Zero Placeholders — 100% Functional**
