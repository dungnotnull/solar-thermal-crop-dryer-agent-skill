---
name: solar-thermal-crop-dryer
description: Solar Thermal Crop Dryer Design (Heat-Pump Hybrid) — Production-grade evidence-backed analysis harness for Solar Thermal Crop Drying & Post-Harvest Engineering. Use whenever user asks about solar drying, crop dryer design, heat pump dehumidification, drying kinetics, post-harvest engineering, or agricultural thermal processing.
version: 2.0.0
compatibility: python>=3.11, claude-code>=1.0
---

# Solar Thermal Crop Dryer Design Skill — Production Registry

## Overview

This document defines the complete skill registry for `solar-thermal-crop-dryer`, a production-grade, evidence-backed analytical harness for Solar Thermal Crop Drying & Post-Harvest Engineering. It provides authoritative domain analysis through a systematic workflow integrating real-time data, academic research, and recognized engineering methods.

## Skill Architecture

### Hierarchy Design

```
solar-thermal-crop-dryer (main harness)
│
├─ sub-gather-requirements      [Intake Specialist]
│  └─ Clarify object, scope, constraints, timeframe, inputs, audience, language
│
├─ sub-evidence-collector       [Data Librarian]
│  └─ Fetch real-time data, authoritative docs, standards, recent developments
│
├─ sub-core-analysis            [Domain Engineer]
│  └─ Model drying kinetics, size collector/airflow, design hybrid system, optimize quality
│
├─ sub-knowledge-updater        [Research Librarian]
│  └─ Query knowledge base, surface citations with tiers, flag gaps for crawl pipeline
│
└─ sub-advisor                  [Senior Advisor]
   └─ Synthesize analysis, risk-disclosed conclusion, evidence chain, recommendations
```

### Execution Model

The harness follows a **sequential execution protocol with quality gate enforcement**:

1. **Pre-flight**: Language detection → Output localization
2. **Sequential processing**: Each sub-skill must complete before the next begins
3. **Quality gates**: 6 universal (U1-U6) + 4 domain (G1-G4) with auto-fix logic
4. **Graceful degradation**: Fallback chains when primary sources fail
5. **Final verification**: Template compliance, evidence traceability, disclosure presence

### Skill Registration Protocol

#### Resolution Mechanism

Skills are resolved through the `Skill()` tool invocation using the `name` field from YAML frontmatter:

```python
Skill('sub-gather-requirements')  # Resolves to skills/sub-gather-requirements.md
```

#### Registration Schema

Each skill MUST include:

```yaml
---
name: {unique-identifier}           # Used for Skill() resolution
description: {trigger description}  # Determines when Claude invokes the skill
---
```

The `description` field is the PRIMARY triggering mechanism. It should:
- State what the skill does
- Include context for when to use it
- Be "pushy" enough to ensure proper triggering
- Cover domain-specific use cases

#### Execution Flow

```
User Input
    ↓
Language Detection (Pre-flight)
    ↓
main.md → Skill('sub-gather-requirements')
    ↓ (gate: object confirmed)
sub-evidence-collector
    ↓ (gate: authoritative data retrieved)
sub-core-analysis
    ↓ (gate: analysis completed)
sub-knowledge-updater
    ↓ (gate: academic evidence surfaced)
sub-advisor
    ↓ (gate: valid conclusion with disclosure)
Quality Gate Enforcement (U1-U6, G1-G4)
    ↓
Final Output
```

## Input/Output Schemas

### Sub-Skill Input Schema

```typescript
interface SkillInput {
  role: string;           // Persona for the sub-skill
  workflow: Workflow[];   // Sequential processing steps
  tools: Tool[];         // Available tools (WebSearch, Read, etc.)
  output_format: string; // Expected output template
  quality_gates: Gate[]; // Validation criteria
}

interface Workflow {
  step: number;
  description: string;
  action: string;
}

interface Tool {
  name: string;
  purpose: string;
}

interface Gate {
  id: string;
  check: string;
  enforcement: "strict" | "flexible";
}
```

### Sub-Skill Output Schema

```typescript
interface SkillOutput {
  step: number;
  status: "complete" | "degraded" | "failed";
  data: Record<string, any>;
  gates_passed: string[];
  gates_failed: string[];
  limitations?: string[];
  timestamp: string;
}
```

### Main Harness Output Schema

```typescript
interface HarnessOutput {
  language: "Vietnamese" | "English" | "Other";
  degradation_level: 0 | 1 | 2 | 3 | 4;
  sections: {
    executive_summary: string;
    inputs_and_scope: Record<string, any>;
    evidence_collected: EvidenceEntry[];
    analysis_scorecard: Record<string, any>;
    action_plan: Action[];
    academic_evidence: Citation[];
    disclosure: string;
    conclusion: "Optimal Dryer" | "Conditional (backup)" | "Quality/Drying Risk" | "Inconclusive";
  };
  quality_gates: {
    universal: GateStatus[];
    domain: GateStatus[];
  };
  post_execution_checklist: string[];
}

interface EvidenceEntry {
  source: string;
  tier: 1 | 2 | 3 | 4;
  data: any;
  date_retrieved: string;
}

interface Citation {
  authors: string;
  year: number;
  title: string;
  venue: string;
  doi_or_url: string;
  tier: 1 | 2 | 3 | 4;
  relevance_score: number;
}
```

## Tool Definitions

### Core Tools

| Tool | Purpose | Usage |
|------|---------|-------|
| `WebSearch` | Fetch real-time domain news and reports | Live data acquisition |
| `WebFetch` | Scrape authoritative documents | Standards, guidelines |
| `Read` | Read files from filesystem | Knowledge base, references |
| `Write` | Append to knowledge base | Knowledge updates |
| `Bash` | Execute shell commands | Crawl pipeline execution |
| `Skill` | Invoke sub-skills | Harness orchestration |
| `Arithmetic` | Perform calculations | Drying kinetics, sizing |

### Tool Execution Handlers

#### WebSearch/WebFetch

```python
def fetch_domain_data(query: str, sources: List[str]) -> Dict[str, Any]:
    """
    Fetch data from authoritative Solar Thermal Crop Drying sources.

    Args:
        query: Search query string
        sources: List of source URLs/domain names

    Returns:
        Dict containing:
        - data: Retrieved content
        - source: Origin URL
        - tier: Evidence tier (1-4)
        - timestamp: Retrieval time
    """
```

#### Skill Invocation

```python
def invoke_sub_skill(skill_name: str, inputs: Dict[str, Any]) -> SkillOutput:
    """
    Invoke a sub-skill with proper error handling and validation.

    Args:
        skill_name: Name of sub-skill to invoke
        inputs: Input data for the sub-skill

    Returns:
        SkillOutput containing results and gate status
    """
```

## Configuration Management

### Settings Schema

See `config/settings.py` for complete configuration classes:

- `LLMConfig`: Model parameters, token limits, caching
- `KnowledgeConfig`: Crawl schedules, scoring weights
- `APIConfig`: Endpoint URLs, timeouts, retries
- `FeatureFlags`: Enable/disable capabilities
- `QualityGateConfig`: Gate enforcement parameters
- `PathConfig`: File system paths

### Environment Variables

Configuration can be overridden via environment variables (see `config/.env.example`):

```bash
ENVIRONMENT=production
LOG_LEVEL=INFO
LLM_MODEL=claude-opus-4-7
ENABLE_MONITORING=true
```

## Quality Gates Enforcement

### Universal Gates (U1-U6)

| Gate | Check | Auto-Fix | Enforcement |
|------|-------|----------|-------------|
| U1 | ≥3 sources cited, ≥1 academic/authoritative | Fetch from knowledge base | Append missing sources |
| U2 | Disclosure/limitations before recommendation | Prepend disclosure | Block until present |
| U3 | Evidence hierarchy stated per source | Annotate source tiers | Tag each source |
| U4 | Language matches user preference | Translate output | Run language detection |
| U5 | Output uses declared template | Reformat to template | Check sections present |
| U6 | Every claim traceable to source or flagged | Mark unsupported claims | Tag each claim |

### Domain Gates (G1-G4)

| Gate | Check | Auto-Fix | Enforcement |
|------|-------|----------|-------------|
| G1 | Drying kinetics modeled (moisture ratio) | Model kinetics | Require for output |
| G2 | Collector/airflow sized | Size components | Require for output |
| G3 | T/RH for quality set | Set parameters | Require for output |
| G4 | Heat-pump/backup & economics | Add backup analysis | Require for output |

## Error Handling & Graceful Degradation

### Degradation Levels

```
Level 0: All primary sources reachable → Full evidenced analysis
Level 1: Some primary sources fail → Use secondary sources + flag
Level 2: Most live sources fail → Knowledge base only + flag
Level 3: Required input missing → Proceed with available + mark unavailable
Level 4: All sources fail → Emit DATA UNAVAILABLE notice
```

### Error Recovery

```python
class ErrorHandler:
    def handle_source_timeout(self, source: str, max_retries: int = 3):
        """Retry with alternate source or fallback chain"""

    def handle_invalid_input(self, field: str, value: Any, max_retries: int = 2):
        """Ask user to confirm or proceed with assumption"""

    def handle_missing_input(self, field: str):
        """Proceed with available data + flag DATA UNAVAILABLE"""

    def handle_knowledge_base_miss(self, query: str, max_gap_fills: int = 2):
        """WebSearch gap-fill + queue for crawl pipeline"""
```

## Knowledge Pipeline Integration

### Crawl Configuration

The knowledge update pipeline (`tools/knowledge_updater.py`) uses configuration from:

```python
KNOWLEDGE_CONFIG = {
    "domain": "Solar Thermal Crop Drying & Post-Harvest Engineering",
    "keywords": ["solar thermal crop dryer", ...],
    "arxiv_categories": ["physics.flu-dyn", ...],
    "rss_feeds": [],  # Configure via environment
    "scoring_weights": {"recency": 0.4, ...},
}
```

### Crawl Schedule

```cron
# Weekly academic update (Mondays 8:00 AM)
0 8 * * 1 python tools/knowledge_updater.py >> logs/knowledge_update.log 2>&1

# Daily news update (Daily 7:00 AM)
0 7 * * * python tools/knowledge_updater.py --news-only >> logs/knowledge_news.log 2>&1
```

## Validation Protocol

### Skill Validation

Skills are validated against:

1. **Frontmatter completeness**: `name`, `description` present
2. **Section completeness**: All required sections present
3. **Tool availability**: Declared tools are accessible
4. **Gate testability**: Quality gates have verifiable criteria
5. **Output format**: Template is well-formed and complete

### Configuration Validation

```python
def validate_config(config: SkillConfig) -> List[str]:
    """
    Returns empty list if valid, otherwise list of error messages.
    Checks:
    - Required paths exist
    - Feature flag combinations are valid
    - Numerical parameters are within bounds
    """
```

## Monitoring & Observability

### Logging Schema

```python
import logging

# Configure logging from settings.py
logging.basicConfig(
    level=config.log_level.value,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

# Usage in skills
logger = logging.getLogger(__name__)
logger.info("Starting analysis", extra={
    "skill": "sub-gather-requirements",
    "object": object_of_analysis,
    "language": detected_language
})
```

### Metrics Tracking

Key metrics for monitoring:

- Skill invocation rate
- Gate pass/fail rates
- Degradation level distribution
- Average execution time
- Knowledge update success rate
- Cache hit/miss ratio

## Extension Points

### Adding New Sub-Skills

1. Create `skills/sub-{name}.md` with proper frontmatter
2. Implement required sections (Role, Workflow, Tools, Output, Gates)
3. Register in `main.md` Sub-skills Available table
4. Add execution step in harness flow
5. Update `SKILL.md` registry documentation

### Adding New Quality Gates

1. Define gate criteria in sub-skill or main.md
2. Implement auto-fix logic if applicable
3. Add to quality gates table
4. Update enforcement protocol

### Adding New Data Sources

1. Update `KNOWLEDGE_CONFIG` in `tools/knowledge_updater.py`
2. Add to authoritative sources list in `SECOND-KNOWLEDGE-BRAIN.md`
3. Implement fetch handler if needed
4. Add to crawl targets

## References

- `PROJECT-detail.md` — Full technical specification
- `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` — Build roadmap
- `CLAUDE.md` — Skill identity and harness flow
- `skills/main.md` — Main harness implementation
- `config/settings.py` — Configuration system
- `tools/knowledge_updater.py` — Knowledge crawl pipeline
- `SECOND-KNOWLEDGE-BRAIN.md` — Self-improving knowledge base

## Version History

- **v2.0.0** (2026-07-16): Production-grade upgrade with modular architecture, type-safe configuration, hooks system, comprehensive validation
- **v1.0.0** (2026-07-10): Initial production release with 8-file contract

---

**This registry is the authoritative source for skill integration, execution, and validation. All modifications to the skill system must update this document accordingly.**
