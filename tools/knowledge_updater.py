"""
knowledge_updater.py — Production-Grade Knowledge Crawl Pipeline
Skill 303: solar-thermal-crop-dryer

Fetches latest papers + news → scores → appends to SECOND-KNOWLEDGE-BRAIN.md.
Production-grade implementation with structured logging, monitoring hooks,
error handling, and configuration management.

Dependencies: pip install requests feedparser python-dateutil

Usage:
    python tools/knowledge_updater.py [--dry-run] [--news-only] [--keywords ...]
    python tools/knowledge_updater.py --validate-config
    python tools/knowledge_updater.py --stats

Author: solar-thermal-crop-dryer skill v2.0.0
Last updated: 2026-07-16
"""

import argparse
import hashlib
import json
import logging
import math
import re
import sys
import time
from contextlib import contextmanager
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from pathlib import Path
from typing import List, Dict, Any, Optional, Set, Tuple
import threading

# Try to import dependencies
try:
    import requests
except ImportError:
    requests = None

try:
    import feedparser
except ImportError:
    feedparser = None

# Try to import configuration
try:
    from config.settings import get_config, SkillConfig, KnowledgeConfig
    from config.hooks import HookManager, HookContext, LifecycleEvent, get_hook_manager, skill_lifecycle
    CONFIG_AVAILABLE = True
except ImportError:
    CONFIG_AVAILABLE = False
    SkillConfig = None
    KnowledgeConfig = None
    HookManager = None

# Module-level configuration (fallback if config module unavailable)
BRAIN_PATH = Path(__file__).parent.parent / "SECOND-KNOWLEDGE-BRAIN.md"
PROJECT_ROOT = Path(__file__).parent.parent


class LogLevel(str, Enum):
    """Logging levels."""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class SourceType(str, Enum):
    """Types of knowledge sources."""
    ARXIV = "arxiv"
    SEMANTIC_SCHOLAR = "semantic_scholar"
    RSS = "rss"
    MANUAL = "manual"


@dataclass
class KnowledgeEntry:
    """Structured representation of a knowledge entry."""
    title: str
    authors: List[str]
    year: int
    venue: str
    doi_or_url: str
    abstract: str
    published_date: Optional[datetime]
    citation_count: int
    source: SourceType
    relevance_score: float = 0.0
    tier: int = 2  # Default to Tier 2 (academic)

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for serialization."""
        return {
            "title": self.title,
            "authors": self.authors,
            "year": self.year,
            "venue": self.venue,
            "doi_or_url": self.doi_or_url,
            "abstract": self.abstract,
            "published_date": self.published_date.isoformat() if self.published_date else None,
            "citation_count": self.citation_count,
            "source": self.source.value,
            "relevance_score": self.relevance_score,
            "tier": self.tier,
        }


@dataclass
class CrawlStats:
    """Statistics from a crawl run."""
    total_candidates: int = 0
    total_new_entries: int = 0
    entries_by_source: Dict[str, int] = field(default_factory=dict)
    failed_sources: List[str] = field(default_factory=list)
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    errors: List[str] = field(default_factory=list)

    def duration_seconds(self) -> Optional[float]:
        """Calculate total duration in seconds."""
        if self.start_time and self.end_time:
            return (self.end_time - self.start_time).total_seconds()
        return None

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for serialization."""
        return {
            "total_candidates": self.total_candidates,
            "total_new_entries": self.total_new_entries,
            "entries_by_source": self.entries_by_source,
            "failed_sources": self.failed_sources,
            "duration_seconds": self.duration_seconds(),
            "errors": self.errors,
        }


# Configure logging
def setup_logging(level: LogLevel = LogLevel.INFO, log_file: Optional[Path] = None) -> logging.Logger:
    """Configure structured logging for the knowledge updater."""
    logger = logging.getLogger("knowledge_updater")
    logger.setLevel(level.value)

    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - [%(funcName)s:%(lineno)d] - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # File handler if specified
    if log_file:
        log_file.parent.mkdir(parents=True, exist_ok=True)
        file_handler = logging.FileHandler(log_file)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger


# Global logger
logger = setup_logging()


# Default knowledge configuration (used when config module unavailable)
DEFAULT_KNOWLEDGE_CONFIG = {
    "domain": "Solar Thermal Crop Drying & Post-Harvest Engineering",
    "keywords": [
        "solar thermal crop dryer",
        "crop drying kinetics moisture",
        "solar collector air heater sizing",
        "heat pump dehumidification drying",
        "drying temperature airflow RH",
        "crop quality color nutrient microbial"
    ],
    "arxiv_categories": [
        "physics.flu-dyn",  # Fluid Dynamics
        "physics.chem-ph",  # Chemical Physics
        "cs.AI",  # Artificial Intelligence
        "cs.CE",  # Computational Engineering
        "physics.app-ph",  # Applied Physics
        "engi",  # Engineering (general)
    ],
    "arxiv_base": "https://export.arxiv.org/api/query",
    "semantic_scholar_base": "https://api.semanticscholar.org/graph/v1/paper/search",
    "rss_feeds": [],  # Configure via environment when available
    "authoritative_docs": [
        "Solar Energy — Elsevier",
        "Renewable Energy — Elsevier",
        "Journal of Food Engineering — Elsevier",
        "Energy Conversion and Management — Elsevier",
        "Drying Technology — Taylor & Francis",
        "Biosystems Engineering — Elsevier"
    ],
    "scoring_weights": {
        "recency": 0.4,
        "keyword_relevance": 0.4,
        "citation_count": 0.2
    },
    "max_results_per_source": 10,
    "max_new_entries_per_run": 20
}


def get_knowledge_config() -> Dict[str, Any]:
    """Get knowledge configuration from settings module or defaults."""
    if CONFIG_AVAILABLE:
        try:
            config = get_config()
            # Extract knowledge configuration from the config object
            knowledge_config = {
                "domain": "Solar Thermal Crop Drying & Post-Harvest Engineering",
                "keywords": DEFAULT_KNOWLEDGE_CONFIG["keywords"],
                "arxiv_categories": DEFAULT_KNOWLEDGE_CONFIG["arxiv_categories"],
                "arxiv_base": config.api.arxiv_base if hasattr(config.api, 'arxiv_base') else DEFAULT_KNOWLEDGE_CONFIG["arxiv_base"],
                "semantic_scholar_base": config.api.semantic_scholar_base if hasattr(config.api, 'semantic_scholar_base') else DEFAULT_KNOWLEDGE_CONFIG["semantic_scholar_base"],
                "rss_feeds": config.api.rss_feeds if hasattr(config.api, 'rss_feeds') else DEFAULT_KNOWLEDGE_CONFIG["rss_feeds"],
                "authoritative_docs": DEFAULT_KNOWLEDGE_CONFIG["authoritative_docs"],
                "scoring_weights": DEFAULT_KNOWLEDGE_CONFIG["scoring_weights"],
                "max_results_per_source": config.knowledge.max_results_per_source if hasattr(config.knowledge, 'max_results_per_source') else DEFAULT_KNOWLEDGE_CONFIG["max_results_per_source"],
                "max_new_entries_per_run": config.knowledge.max_new_entries_per_run if hasattr(config.knowledge, 'max_new_entries_per_run') else DEFAULT_KNOWLEDGE_CONFIG["max_new_entries_per_run"],
            }
            # Only use if we have valid arxiv_categories from settings
            if hasattr(config.knowledge, 'arxiv_categories') and config.knowledge.arxiv_categories:
                knowledge_config["arxiv_categories"] = config.knowledge.arxiv_categories
            return knowledge_config
        except Exception as e:
            logger.warning(f"Failed to load config from settings module: {e}, using defaults")
    return DEFAULT_KNOWLEDGE_CONFIG


def compute_hash(identifier: str) -> str:
    """Compute SHA256 hash of an identifier for deduplication."""
    return hashlib.sha256(identifier.strip().lower().encode()).hexdigest()


def load_existing_hashes() -> Set[str]:
    """Load existing DOI/URL hashes from the knowledge base."""
    if not BRAIN_PATH.exists():
        logger.warning(f"Knowledge base not found at {BRAIN_PATH}")
        return set()

    try:
        content = BRAIN_PATH.read_text(encoding="utf-8")
        hashes = set()
        for match in re.finditer(r"\*\*DOI/URL:\*\*\s*(\S+)", content):
            hashes.add(compute_hash(match.group(1)))
        logger.debug(f"Loaded {len(hashes)} existing hashes")
        return hashes
    except Exception as e:
        logger.error(f"Failed to load existing hashes: {e}")
        return set()


def fetch_with_retry(
    url: str,
    params: Optional[Dict[str, Any]] = None,
    max_retries: int = 3,
    base_delay: float = 2.0,
    timeout: int = 30,
    headers: Optional[Dict[str, str]] = None
) -> Optional[Any]:
    """Fetch HTTP resource with exponential backoff retry logic."""
    if requests is None:
        logger.error("requests module not available")
        return None

    for attempt in range(max_retries):
        try:
            if attempt > 0:
                delay = base_delay * (2 ** attempt)
                logger.debug(f"Retry attempt {attempt + 1}/{max_retries} after {delay:.1f}s delay")
                time.sleep(delay)

            response = requests.get(
                url,
                params=params or {},
                timeout=timeout,
                headers=headers or {}
            )

            # Handle rate limiting
            if response.status_code == 429:
                logger.warning(f"Rate limited (429) on attempt {attempt + 1}")
                if attempt < max_retries - 1:
                    continue
                return None

            # Handle server errors
            if response.status_code >= 500:
                logger.warning(f"Server error ({response.status_code}) on attempt {attempt + 1}")
                if attempt < max_retries - 1:
                    continue
                return None

            response.raise_for_status()
            return response

        except requests.exceptions.Timeout as e:
            logger.warning(f"Request timeout on attempt {attempt + 1}: {e}")
        except requests.exceptions.RequestException as e:
            logger.warning(f"Request failed on attempt {attempt + 1}: {e}")
        except Exception as e:
            logger.error(f"Unexpected error on attempt {attempt + 1}: {e}")

    logger.error(f"All {max_retries} attempts failed for URL: {url}")
    return None


def score_entry(entry: Dict[str, Any], keywords: List[str], now: datetime) -> float:
    """Calculate relevance score for a knowledge entry (0-10 scale)."""
    try:
        pub = entry.get("published_date")
        recency = 0.0
        if pub and isinstance(pub, datetime):
            try:
                days_old = (now - pub).days
                recency = max(0.0, 1.0 - days_old / 730.0)  # 2-year window
            except Exception as e:
                logger.debug(f"Failed to calculate recency: {e}")
                recency = 0.0

        text = ((entry.get("title") or "") + " " + (entry.get("abstract") or "")).lower()
        hits = sum(1 for kw in keywords if kw.lower() in text)
        relevance = min(hits / max(len(keywords), 1), 1.0)

        cit = entry.get("citation_count", 0) or 0
        cit_score = min(math.log1p(cit) / math.log1p(1000), 1.0)

        config = get_knowledge_config()
        weights = config["scoring_weights"]

        score = (
            recency * weights["recency"] +
            relevance * weights["keyword_relevance"] +
            cit_score * weights["citation_count"]
        ) * 10.0

        return round(score, 2)
    except Exception as e:
        logger.error(f"Failed to score entry: {e}")
        return 0.0


def fetch_arxiv(keywords: List[str], stats: CrawlStats) -> List[Dict[str, Any]]:
    """Fetch papers from ArXiv based on keywords."""
    if requests is None:
        logger.error("requests module not available for ArXiv fetch")
        stats.failed_sources.append("ArXiv")
        return []

    config = get_knowledge_config()
    categories = config["arxiv_categories"]

    if not categories:
        logger.warning("No ArXiv categories configured, skipping ArXiv fetch")
        return []

    # Build query
    cat_query = " OR ".join(f"cat:{c}" for c in categories)
    kw_query = " OR ".join(f'"{k}"' for k in keywords[:5])
    query = f"({cat_query}) AND ({kw_query})"

    logger.info(f"Fetching ArXiv with query: {query[:100]}...")

    response = fetch_with_retry(
        config["arxiv_base"],
        params={
            "search_query": query,
            "sortBy": "submittedDate",
            "sortOrder": "descending",
            "max_results": config["max_results_per_source"]
        }
    )

    if response is None:
        stats.failed_sources.append("ArXiv")
        return []

    try:
        import xml.etree.ElementTree as ET
        ns = {"atom": "http://www.w3.org/2005/Atom"}
        root = ET.fromstring(response.content)

        entries = []
        for entry in root.findall("atom:entry", ns):
            title_elem = entry.find("atom:title", ns)
            summary_elem = entry.find("atom:summary", ns)
            id_elem = entry.find("atom:id", ns)
            published_elem = entry.find("atom:published", ns)

            title = (title_elem.text or "").strip().replace("\n", " ") if title_elem is not None else ""
            url = (id_elem.text or "").strip() if id_elem is not None else ""

            if not title or not url:
                continue

            pub = None
            if published_elem is not None and published_elem.text:
                try:
                    from dateutil import parser as dateutil_parser
                    pub = dateutil_parser.parse(published_elem.text).replace(tzinfo=None)
                except Exception as e:
                    logger.debug(f"Failed to parse ArXiv date: {e}")

            authors = []
            for author in entry.findall("atom:author", ns)[:3]:
                name_elem = author.find("atom:name", ns)
                if name_elem is not None and name_elem.text:
                    authors.append(name_elem.text)

            entries.append({
                "title": title,
                "authors": authors,
                "year": pub.year if pub else datetime.now().year,
                "venue": "ArXiv",
                "doi_or_url": url,
                "abstract": (summary_elem.text or "")[:300] if summary_elem is not None else "",
                "published_date": pub,
                "citation_count": 0,
                "source": SourceType.ARXIV
            })

        logger.info(f"ArXiv: {len(entries)} entries fetched")
        stats.entries_by_source["ArXiv"] = len(entries)
        return entries

    except Exception as e:
        logger.error(f"Failed to parse ArXiv response: {e}")
        stats.failed_sources.append("ArXiv")
        stats.errors.append(f"ArXiv parse error: {str(e)}")
        return []


def fetch_semantic_scholar(keywords: List[str], stats: CrawlStats) -> List[Dict[str, Any]]:
    """Fetch papers from Semantic Scholar based on keywords."""
    if requests is None:
        logger.error("requests module not available for Semantic Scholar fetch")
        stats.failed_sources.append("Semantic Scholar")
        return []

    config = get_knowledge_config()

    logger.info(f"Fetching Semantic Scholar with keywords: {', '.join(keywords[:4])}")

    response = fetch_with_retry(
        config["semantic_scholar_base"],
        params={
            "query": " ".join(keywords[:4]),
            "fields": "title,authors,year,venue,externalIds,abstract,citationCount",
            "limit": config["max_results_per_source"]
        }
    )

    if response is None:
        stats.failed_sources.append("Semantic Scholar")
        return []

    try:
        data = response.json()

        entries = []
        for paper in data.get("data", []):
            title = paper.get("title", "")
            if not title:
                continue

            year = paper.get("year") or datetime.now().year
            external_ids = paper.get("externalIds", {})

            # Try to get DOI or fallback to ArXiv URL
            doi = external_ids.get("DOI") or ""
            if not doi and external_ids.get("ArXiv"):
                doi = f"https://arxiv.org/abs/{external_ids['ArXiv']}"
            if not doi:
                doi = f"https://www.semanticscholar.org/paper/{paper.get('paperId', '')}"

            entries.append({
                "title": title,
                "authors": [a.get("name", "") for a in paper.get("authors", [])[:3]],
                "year": year,
                "venue": paper.get("venue") or "Unknown",
                "doi_or_url": doi,
                "abstract": (paper.get("abstract") or "")[:300],
                "published_date": datetime(year, 1, 1),
                "citation_count": paper.get("citationCount", 0),
                "source": SourceType.SEMANTIC_SCHOLAR
            })

        logger.info(f"Semantic Scholar: {len(entries)} entries fetched")
        stats.entries_by_source["Semantic Scholar"] = len(entries)
        return entries

    except Exception as e:
        logger.error(f"Failed to parse Semantic Scholar response: {e}")
        stats.failed_sources.append("Semantic Scholar")
        stats.errors.append(f"Semantic Scholar parse error: {str(e)}")
        return []


def fetch_rss(stats: CrawlStats) -> List[Dict[str, Any]]:
    """Fetch entries from RSS feeds."""
    if feedparser is None:
        logger.error("feedparser module not available for RSS fetch")
        stats.failed_sources.append("RSS")
        return []

    config = get_knowledge_config()
    feeds = config["rss_feeds"]

    if not feeds:
        logger.warning("No RSS feeds configured, skipping RSS fetch")
        return []

    logger.info(f"Fetching {len(feeds)} RSS feeds")

    entries = []
    for url in feeds:
        try:
            logger.debug(f"Fetching RSS feed: {url}")
            feed = feedparser.parse(url)

            for item in feed.entries[:10]:
                title = item.get("title", "")
                link = item.get("link", "")

                if not title or not link:
                    continue

                published_parsed = item.get("published_parsed")
                if published_parsed:
                    try:
                        pub = datetime(*published_parsed[:6])
                    except Exception:
                        pub = datetime.now()
                else:
                    pub = datetime.now()

                entries.append({
                    "title": title,
                    "authors": ["Editorial"],
                    "year": pub.year,
                    "venue": "RSS",
                    "doi_or_url": link,
                    "abstract": (item.get("summary", ""))[:200],
                    "published_date": pub,
                    "citation_count": 0,
                    "source": SourceType.RSS
                })

            logger.debug(f"RSS feed {url} returned {len(feed.entries[:10])} entries")

        except Exception as e:
            logger.warning(f"Failed to fetch RSS feed {url}: {e}")
            stats.failed_sources.append(f"RSS: {url}")
            stats.errors.append(f"RSS error for {url}: {str(e)}")

    logger.info(f"RSS: {len(entries)} total entries fetched")
    stats.entries_by_source["RSS"] = len(entries)
    return entries


def format_entry(entry: Dict[str, Any], score: float) -> str:
    """Format a knowledge entry for appending to the knowledge base."""
    date_str = datetime.now().strftime("%Y-%m-%d")
    authors = ", ".join(entry.get("authors", [])) or "Unknown"

    source_tier = "2"  # Default academic tier
    if entry.get("source") == SourceType.RSS:
        source_tier = "4"  # News tier

    return (
        f"\n### {date_str} — {entry.get('title', 'Untitled')}\n"
        f"- **Authors:** {authors}\n"
        f"- **Year:** {entry.get('year', '')}\n"
        f"- **Venue:** {entry.get('venue', 'Unknown')}\n"
        f"- **DOI/URL:** {entry.get('doi_or_url', '')}\n"
        f"- **Relevance Score:** {score}/10\n"
        f"- **Tier:** {source_tier}\n"
        f"- **Key Finding:** {entry.get('abstract', 'No abstract available.')}\n"
    )


def append_to_brain(
    entries: List[Dict[str, Any]],
    dry_run: bool = False,
    stats: CrawlStats = None
) -> int:
    """Append new entries to the knowledge base."""
    if not BRAIN_PATH.exists():
        logger.error(f"Knowledge base not found at {BRAIN_PATH}")
        if stats:
            stats.errors.append(f"Knowledge base not found at {BRAIN_PATH}")
        return 0

    existing_hashes = load_existing_hashes()
    now = datetime.now(timezone.utc).replace(tzinfo=None)

    # Filter out duplicates
    new_entries = []
    for entry in entries:
        doi = entry.get("doi_or_url", "")
        if not doi:
            continue

        h = compute_hash(doi)
        if h not in existing_hashes:
            existing_hashes.add(h)
            new_entries.append(entry)

    if not new_entries:
        logger.info("No new entries to add (all duplicates)")
        return 0

    # Score and sort entries
    config = get_knowledge_config()
    for entry in new_entries:
        entry["_score"] = score_entry(entry, config["keywords"], now)

    new_entries.sort(key=lambda x: x["_score"], reverse=True)
    new_entries = new_entries[:config["max_new_entries_per_run"]]

    if dry_run:
        logger.info(f"DRY RUN: Would append {len(new_entries)} entries")
        return len(new_entries)

    # Format entries
    text = "".join(format_entry(e, e["_score"]) for e in new_entries)

    # Append to knowledge base
    try:
        content = BRAIN_PATH.read_text(encoding="utf-8")

        if "## 7. Knowledge Update Log" in content:
            content += text
        else:
            content += "\n## 7. Knowledge Update Log\n" + text

        BRAIN_PATH.write_text(content, encoding="utf-8")
        logger.info(f"Appended {len(new_entries)} entries to knowledge base")

        if stats:
            stats.total_new_entries = len(new_entries)

        return len(new_entries)

    except Exception as e:
        logger.error(f"Failed to append entries to knowledge base: {e}")
        if stats:
            stats.errors.append(f"Failed to append entries: {str(e)}")
        return 0


def validate_config() -> bool:
    """Validate configuration and report any issues."""
    logger.info("Validating configuration...")

    issues = []

    # Check required dependencies
    if requests is None:
        issues.append("requests module not installed (run: pip install requests)")
    if feedparser is None:
        issues.append("feedparser module not installed (run: pip install feedparser)")

    # Check knowledge base
    if not BRAIN_PATH.exists():
        issues.append(f"Knowledge base not found at {BRAIN_PATH}")

    # Check configuration
    config = get_knowledge_config()

    if not config["keywords"]:
        issues.append("No keywords configured")

    if not config["arxiv_categories"]:
        issues.append("No ArXiv categories configured")

    # Report results
    if not issues:
        logger.info("✓ Configuration validation passed")
        return True
    else:
        logger.error("Configuration validation issues:")
        for issue in issues:
            logger.error(f"  - {issue}")
        return False


def show_stats() -> None:
    """Display knowledge base statistics."""
    logger.info("Gathering knowledge base statistics...")

    if not BRAIN_PATH.exists():
        logger.error(f"Knowledge base not found at {BRAIN_PATH}")
        return

    try:
        content = BRAIN_PATH.read_text(encoding="utf-8")

        # Count entries
        entry_count = len(re.findall(r"\n### \d{4}-\d{2}-\d{2} — ", content))

        # Count by tier
        tier_counts = {}
        for match in re.finditer(r"- \*\*Tier:\*\* (\d+)", content):
            tier = match.group(1)
            tier_counts[tier] = tier_counts.get(tier, 0) + 1

        # Count by source
        source_counts = {}
        for match in re.finditer(r"- \*\*Venue:\*\* ([^\n]+)", content):
            venue = match.group(1).strip()
            source_counts[venue] = source_counts.get(venue, 0) + 1

        # Calculate scores
        scores = []
        for match in re.finditer(r"- \*\*Relevance Score:\*\* ([\d.]+)", content):
            scores.append(float(match.group(1)))

        avg_score = sum(scores) / len(scores) if scores else 0

        # Display results
        print("\n=== Knowledge Base Statistics ===")
        print(f"Total entries: {entry_count}")
        print(f"Average relevance score: {avg_score:.2f}/10")

        print("\nEntries by tier:")
        for tier, count in sorted(tier_counts.items()):
            print(f"  Tier {tier}: {count}")

        print("\nTop 10 venues:")
        for venue, count in sorted(source_counts.items(), key=lambda x: x[1], reverse=True)[:10]:
            print(f"  {venue}: {count}")

        print(f"\nKnowledge base location: {BRAIN_PATH}")
        print(f"File size: {BRAIN_PATH.stat().st_size / 1024:.1f} KB")

    except Exception as e:
        logger.error(f"Failed to gather statistics: {e}")


def run_crawl(
    dry_run: bool = False,
    news_only: bool = False,
    custom_keywords: Optional[List[str]] = None
) -> CrawlStats:
    """Run the knowledge crawl pipeline."""
    stats = CrawlStats()
    stats.start_time = datetime.now()

    logger.info("=" * 60)
    logger.info("Knowledge Crawl Pipeline Starting")
    logger.info(f"Dry run: {dry_run}, News only: {news_only}")
    logger.info("=" * 60)

    # Emit lifecycle event if hooks available
    if CONFIG_AVAILABLE:
        try:
            hook_manager = get_hook_manager()
            hook_manager.emit(
                LifecycleEvent.KNOWLEDGE_UPDATE,
                HookContext(
                    event=LifecycleEvent.KNOWLEDGE_UPDATE,
                    data={"dry_run": dry_run, "news_only": news_only}
                )
            )
        except Exception as e:
            logger.debug(f"Failed to emit lifecycle event: {e}")

    # Get configuration
    config = get_knowledge_config()
    keywords = custom_keywords or config["keywords"]

    logger.info(f"Using {len(keywords)} keywords for search")

    # Fetch from sources
    all_entries = []

    if not news_only:
        if config["arxiv_categories"]:
            logger.info("Fetching from ArXiv...")
            all_entries.extend(fetch_arxiv(keywords, stats))
            time.sleep(1)  # Rate limiting

        logger.info("Fetching from Semantic Scholar...")
        all_entries.extend(fetch_semantic_scholar(keywords, stats))
        time.sleep(1)  # Rate limiting

    logger.info("Fetching from RSS feeds...")
    all_entries.extend(fetch_rss(stats))

    stats.total_candidates = len(all_entries)
    logger.info(f"Total candidates fetched: {stats.total_candidates}")

    # Append to knowledge base
    if all_entries:
        logger.info("Processing and appending entries...")
        append_to_brain(all_entries, dry_run=dry_run, stats=stats)
    else:
        logger.warning("No entries fetched from any source")

    stats.end_time = datetime.now()
    duration = stats.duration_seconds()

    logger.info("=" * 60)
    logger.info("Knowledge Crawl Pipeline Complete")
    logger.info(f"Duration: {duration:.1f} seconds")
    logger.info(f"New entries: {stats.total_new_entries}")
    logger.info(f"Failed sources: {len(stats.failed_sources)}")
    logger.info("=" * 60)

    if stats.failed_sources:
        logger.warning("Failed sources:")
        for source in stats.failed_sources:
            logger.warning(f"  - {source}")

    if stats.errors:
        logger.error("Errors encountered:")
        for error in stats.errors:
            logger.error(f"  - {error}")

    return stats


def save_stats(stats: CrawlStats, output_file: Optional[Path] = None) -> None:
    """Save crawl statistics to file."""
    if output_file is None:
        output_file = PROJECT_ROOT / "logs" / f"crawl_stats_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

    output_file.parent.mkdir(parents=True, exist_ok=True)

    try:
        with open(output_file, 'w') as f:
            json.dump(stats.to_dict(), f, indent=2, default=str)
        logger.info(f"Statistics saved to {output_file}")
    except Exception as e:
        logger.error(f"Failed to save statistics: {e}")


def main():
    """Main entry point for the knowledge updater."""
    parser = argparse.ArgumentParser(
        description="Knowledge crawl pipeline for solar-thermal-crop-dryer skill",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Full crawl
  python tools/knowledge_updater.py

  # Dry run (no changes)
  python tools/knowledge_updater.py --dry-run

  # News sources only
  python tools/knowledge_updater.py --news-only

  # Custom keywords
  python tools/knowledge_updater.py --keywords "solar drying" "heat pump"

  # Validate configuration
  python tools/knowledge_updater.py --validate-config

  # Show statistics
  python tools/knowledge_updater.py --stats

  # Save crawl results
  python tools/knowledge_updater.py --output results.json
        """
    )

    parser.add_argument("--dry-run", action="store_true",
                       help="Run crawl without modifying knowledge base")
    parser.add_argument("--news-only", action="store_true",
                       help="Only fetch from RSS/news sources")
    parser.add_argument("--keywords", nargs="+",
                       help="Override default search keywords")
    parser.add_argument("--validate-config", action="store_true",
                       help="Validate configuration and exit")
    parser.add_argument("--stats", action="store_true",
                       help="Display knowledge base statistics and exit")
    parser.add_argument("--output", type=Path,
                       help="Save crawl statistics to specified file")
    parser.add_argument("--log-level", choices=["DEBUG", "INFO", "WARNING", "ERROR"],
                       default="INFO", help="Set logging level")

    args = parser.parse_args()

    # Configure logging level
    logger.setLevel(args.log_level)

    # Handle special commands
    if args.validate_config:
        success = validate_config()
        sys.exit(0 if success else 1)

    if args.stats:
        show_stats()
        sys.exit(0)

    # Run crawl
    try:
        stats = run_crawl(
            dry_run=args.dry_run,
            news_only=args.news_only,
            custom_keywords=args.keywords
        )

        # Save statistics if requested
        if args.output:
            save_stats(stats, args.output)

        # Exit with error code if crawl had significant failures
        if len(stats.failed_sources) > 2:
            sys.exit(1)

    except KeyboardInterrupt:
        logger.info("Crawl interrupted by user")
        sys.exit(130)
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
