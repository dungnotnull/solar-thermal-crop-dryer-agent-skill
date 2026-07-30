"""
settings.py — Type-Safe Configuration Management
Production-grade configuration system with validation, environment variable support,
and type safety for the solar-thermal-crop-dryer skill.

This module implements:
- Type-safe configuration classes with validation
- Environment variable integration
- Feature flag management
- LLM parameter configuration
- Runtime validation with clear error messages
"""

from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import List, Optional, Dict, Any, Literal
from os import environ
import sys


class LogLevel(str, Enum):
    """Logging levels for the skill system."""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class Environment(str, Enum):
    """Environment types for deployment configuration."""
    DEVELOPMENT = "development"
    TESTING = "testing"
    PRODUCTION = "production"


@dataclass(frozen=True)
class LLMConfig:
    """Configuration for LLM parameters and behavior."""
    model: str = "claude-opus-4-7"
    max_tokens: int = 4096
    temperature: float = 0.7
    timeout_seconds: int = 120
    max_retries: int = 3
    cache_enabled: bool = True
    cache_ttl_seconds: int = 3600

    def __post_init__(self):
        """Validate LLM configuration parameters."""
        if not 0 <= self.temperature <= 2:
            raise ValueError(f"temperature must be between 0 and 2, got {self.temperature}")
        if self.max_tokens <= 0:
            raise ValueError(f"max_tokens must be positive, got {self.max_tokens}")
        if self.timeout_seconds <= 0:
            raise ValueError(f"timeout_seconds must be positive, got {self.timeout_seconds}")


@dataclass(frozen=True)
class KnowledgeConfig:
    """Configuration for the knowledge update pipeline."""
    arxiv_categories: List[str] = field(default_factory=lambda: [
        "physics.flu-dyn",  # Fluid Dynamics
        "physics.chem-ph",  # Chemical Physics
        "cs.AI",  # Artificial Intelligence
        "cs.CE",  # Computational Engineering
    ])
    max_results_per_source: int = 10
    max_new_entries_per_run: int = 20
    weekly_schedule_day: int = 0  # Monday
    weekly_schedule_hour: int = 8
    daily_schedule_hour: int = 7
    scoring_weights: Dict[str, float] = field(default_factory=lambda: {
        "recency": 0.4,
        "keyword_relevance": 0.4,
        "citation_count": 0.2
    })

    def __post_init__(self):
        """Validate knowledge configuration parameters."""
        if self.max_results_per_source <= 0:
            raise ValueError(f"max_results_per_source must be positive, got {self.max_results_per_source}")
        if self.max_new_entries_per_run <= 0:
            raise ValueError(f"max_new_entries_per_run must be positive, got {self.max_new_entries_per_run}")
        if not 0 <= self.weekly_schedule_day <= 6:
            raise ValueError(f"weekly_schedule_day must be 0-6, got {self.weekly_schedule_day}")
        if not 0 <= self.weekly_schedule_hour <= 23:
            raise ValueError(f"weekly_schedule_hour must be 0-23, got {self.weekly_schedule_hour}")
        weight_sum = sum(self.scoring_weights.values())
        if abs(weight_sum - 1.0) > 0.01:
            raise ValueError(f"scoring_weights must sum to ~1.0, got {weight_sum}")


@dataclass(frozen=True)
class APIConfig:
    """Configuration for external API endpoints."""
    semantic_scholar_base: str = "https://api.semanticscholar.org/graph/v1/paper/search"
    arxiv_base: str = "https://export.arxiv.org/api/query"
    request_timeout: int = 30
    max_retries: int = 3
    retry_delay: float = 2.0

    def __post_init__(self):
        """Validate API configuration parameters."""
        if self.request_timeout <= 0:
            raise ValueError(f"request_timeout must be positive, got {self.request_timeout}")
        if self.max_retries < 0:
            raise ValueError(f"max_retries must be non-negative, got {self.max_retries}")


@dataclass(frozen=True)
class FeatureFlags:
    """Feature flag configuration for skill behavior."""
    enable_rss_feeds: bool = False  # Disabled until configured
    enable_arxiv_crawl: bool = True
    enable_semantic_scholar: bool = True
    enable_auto_fix: bool = True
    enable_graceful_degradation: bool = True
    enable_multilingual: bool = True
    enable_caching: bool = True
    enable_monitoring: bool = True


@dataclass(frozen=True)
class QualityGateConfig:
    """Configuration for quality gate enforcement."""
    max_auto_fix_retries: int = 2
    enforcement_strict: bool = False
    fail_on_unsupported_claim: bool = False
    require_disclosure: bool = True
    min_sources_required: int = 3
    min_academic_sources: int = 1

    def __post_init__(self):
        """Validate quality gate configuration."""
        if self.max_auto_fix_retries < 0:
            raise ValueError(f"max_auto_fix_retries must be non-negative, got {self.max_auto_fix_retries}")
        if self.min_sources_required < 0:
            raise ValueError(f"min_sources_required must be non-negative, got {self.min_sources_required}")
        if self.min_academic_sources < 0:
            raise ValueError(f"min_academic_sources must be non-negative, got {self.min_academic_sources}")
        if self.min_academic_sources > self.min_sources_required:
            raise ValueError(f"min_academic_sources cannot exceed min_sources_required")


@dataclass(frozen=True)
class PathConfig:
    """Configuration for file system paths."""
    project_root: Path = field(default_factory=lambda: Path(__file__).parent.parent)
    skills_dir: Path = field(default_factory=lambda: Path(__file__).parent.parent / "skills")
    knowledge_base: Path = field(default_factory=lambda: Path(__file__).parent.parent / "SECOND-KNOWLEDGE-BRAIN.md")
    tools_dir: Path = field(default_factory=lambda: Path(__file__).parent.parent / "tools")
    tests_dir: Path = field(default_factory=lambda: Path(__file__).parent.parent / "tests")
    references_dir: Path = field(default_factory=lambda: Path(__file__).parent.parent / "references")
    assets_dir: Path = field(default_factory=lambda: Path(__file__).parent.parent / "assets")
    logs_dir: Path = field(default_factory=lambda: Path(__file__).parent.parent / "logs")
    config_dir: Path = field(default_factory=lambda: Path(__file__).parent.parent / "config")

    def __post_init__(self):
        """Ensure paths are absolute Path objects."""
        object.__setattr__(self, 'project_root', self.project_root.resolve())
        object.__setattr__(self, 'skills_dir', self.skills_dir.resolve())
        object.__setattr__(self, 'knowledge_base', self.knowledge_base.resolve())
        object.__setattr__(self, 'tools_dir', self.tools_dir.resolve())
        object.__setattr__(self, 'tests_dir', self.tests_dir.resolve())
        object.__setattr__(self, 'references_dir', self.references_dir.resolve())
        object.__setattr__(self, 'assets_dir', self.assets_dir.resolve())
        object.__setattr__(self, 'logs_dir', self.logs_dir.resolve())
        object.__setattr__(self, 'config_dir', self.config_dir.resolve())


@dataclass(frozen=True)
class SkillConfig:
    """Main configuration container for the solar-thermal-crop-dryer skill."""
    environment: Environment = Environment.PRODUCTION
    log_level: LogLevel = LogLevel.INFO
    llm: LLMConfig = field(default_factory=LLMConfig)
    knowledge: KnowledgeConfig = field(default_factory=KnowledgeConfig)
    api: APIConfig = field(default_factory=APIConfig)
    features: FeatureFlags = field(default_factory=FeatureFlags)
    quality_gates: QualityGateConfig = field(default_factory=QualityGateConfig)
    paths: PathConfig = field(default_factory=PathConfig)

    def __post_init__(self):
        """Validate complete configuration."""
        if not self.paths.project_root.exists():
            raise ValueError(f"project_root does not exist: {self.paths.project_root}")

    @classmethod
    def from_environment(cls) -> 'SkillConfig':
        """Create configuration from environment variables with fallback to defaults."""
        # Get top-level config values
        environment_str = environ.get('ENVIRONMENT', 'PRODUCTION')
        try:
            environment = Environment[environment_str.upper()]
        except (ValueError, KeyError):
            environment = Environment.PRODUCTION

        log_level_str = environ.get('LOG_LEVEL', 'INFO')
        try:
            log_level = LogLevel[log_level_str.upper()]
        except (ValueError, KeyError):
            log_level = LogLevel.INFO

        # Build nested config objects
        llm_config = LLMConfig(
            model=environ.get('LLM_MODEL', 'claude-opus-4-7'),
            max_tokens=int(environ.get('LLM_MAX_TOKENS', '4096')),
            temperature=float(environ.get('LLM_TEMPERATURE', '0.7')),
            timeout_seconds=int(environ.get('LLM_TIMEOUT_SECONDS', '120')),
            max_retries=int(environ.get('LLM_MAX_RETRIES', '3')),
            cache_enabled=environ.get('LLM_CACHE_ENABLED', 'true').lower() in ('true', '1', 'yes'),
        )

        api_config = APIConfig(
            arxiv_base=environ.get('ARXIV_BASE', 'https://export.arxiv.org/api/query'),
            semantic_scholar_base=environ.get('SEMANTIC_SCHOLAR_BASE', 'https://api.semanticscholar.org/graph/v1/paper/search'),
            request_timeout=int(environ.get('REQUEST_TIMEOUT', '30')),
            max_retries=int(environ.get('MAX_RETRIES', '3')),
            retry_delay=float(environ.get('RETRY_DELAY', '2.0')),
        )

        knowledge_config = KnowledgeConfig(
            arxiv_categories=environ.get('ARXIV_CATEGORIES', '').split(',') if environ.get('ARXIV_CATEGORIES') else [],
            max_results_per_source=int(environ.get('MAX_RESULTS_PER_SOURCE', '10')),
            max_new_entries_per_run=int(environ.get('MAX_NEW_ENTRIES_PER_RUN', '20')),
        )

        features_config = FeatureFlags(
            enable_rss_feeds=environ.get('ENABLE_RSS_FEEDS', 'false').lower() in ('true', '1', 'yes'),
            enable_arxiv_crawl=environ.get('ENABLE_ARXIV_CRAWL', 'true').lower() in ('true', '1', 'yes'),
            enable_semantic_scholar=environ.get('ENABLE_SEMANTIC_SCHOLAR', 'true').lower() in ('true', '1', 'yes'),
            enable_auto_fix=environ.get('ENABLE_AUTO_FIX', 'true').lower() in ('true', '1', 'yes'),
            enable_graceful_degradation=environ.get('ENABLE_GRACEFUL_DEGRADATION', 'true').lower() in ('true', '1', 'yes'),
            enable_multilingual=environ.get('ENABLE_MULTILINGUAL', 'true').lower() in ('true', '1', 'yes'),
            enable_caching=environ.get('ENABLE_CACHING', 'true').lower() in ('true', '1', 'yes'),
            enable_monitoring=environ.get('ENABLE_MONITORING', 'true').lower() in ('true', '1', 'yes'),
        )

        quality_gates_config = QualityGateConfig(
            max_auto_fix_retries=int(environ.get('MAX_AUTO_FIX_RETRIES', '2')),
            enforcement_strict=environ.get('ENFORCEMENT_STRICT', 'false').lower() in ('true', '1', 'yes'),
            fail_on_unsupported_claim=environ.get('FAIL_ON_UNSUPPORTED_CLAIM', 'false').lower() in ('true', '1', 'yes'),
            require_disclosure=environ.get('REQUIRE_DISCLOSURE', 'true').lower() in ('true', '1', 'yes'),
            min_sources_required=int(environ.get('MIN_SOURCES_REQUIRED', '3')),
            min_academic_sources=int(environ.get('MIN_ACADEMIC_SOURCES', '1')),
        )

        paths_config = PathConfig()

        return cls(
            environment=environment,
            log_level=log_level,
            llm=llm_config,
            api=api_config,
            knowledge=knowledge_config,
            features=features_config,
            quality_gates=quality_gates_config,
            paths=paths_config,
        )

    def to_dict(self) -> Dict[str, Any]:
        """Export configuration as dictionary for serialization."""
        from dataclasses import asdict
        def convert_values(obj):
            if isinstance(obj, Path):
                return str(obj)
            elif isinstance(obj, Enum):
                return obj.value
            elif isinstance(obj, (list, dict)):
                if isinstance(obj, dict):
                    return {k: convert_values(v) for k, v in obj.items()}
                return [convert_values(v) for v in obj]
            return obj

        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'SkillConfig':
        """Import configuration from dictionary."""
        section_configs = {}

        for section_name, section_class in [
            ('llm', LLMConfig),
            ('knowledge', KnowledgeConfig),
            ('api', APIConfig),
            ('features', FeatureFlags),
            ('quality_gates', QualityGateConfig),
            ('paths', PathConfig),
        ]:
            if section_name in data:
                section_configs[section_name] = section_class(**data[section_name])

        remaining = {k: v for k, v in data.items() if k not in section_configs}
        return cls(**remaining, **section_configs)


def get_config() -> SkillConfig:
    """Get the current skill configuration instance."""
    return SkillConfig.from_environment()


def validate_config(config: SkillConfig) -> List[str]:
    """Validate configuration and return list of errors (empty if valid)."""
    errors = []

    # Check required paths exist
    if not config.paths.project_root.exists():
        errors.append(f"project_root does not exist: {config.paths.project_root}")
    if not config.paths.skills_dir.exists():
        errors.append(f"skills_dir does not exist: {config.paths.skills_dir}")
    if not config.paths.tools_dir.exists():
        errors.append(f"tools_dir does not exist: {config.paths.tools_dir}")

    # Validate feature flag combinations
    if config.features.enable_caching and not config.features.enable_monitoring:
        errors.append("enable_caching requires enable_monitoring")

    return errors


if __name__ == "__main__":
    # Configuration validation test
    config = get_config()
    errors = validate_config(config)

    if errors:
        print("Configuration validation errors:", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        sys.exit(1)
    else:
        print("Configuration is valid.")
        print(f"Environment: {config.environment.value}")
        print(f"Project root: {config.paths.project_root}")
        print(f"Skills directory: {config.paths.skills_dir}")
