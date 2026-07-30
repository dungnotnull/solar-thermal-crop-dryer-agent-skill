"""
test_knowledge_updater.py — Skill 303: solar-thermal-crop-dryer v2.0.0
Validation: hash dedup, scoring, entry formatting.
"""
import sys
import datetime
from pathlib import Path

# Explicitly import from the correct project location
project_root = Path(__file__).resolve().parent.parent

# Import the knowledge_updater module directly
spec = None
if sys.version_info >= (3, 5):
    import importlib.util
    ku_path = project_root / "tools" / "knowledge_updater.py"
    spec = importlib.util.spec_from_file_location("knowledge_updater", ku_path)
    if spec and spec.loader:
        ku = importlib.util.module_from_spec(spec)
        sys.modules["knowledge_updater"] = ku
        spec.loader.exec_module(ku)
    else:
        raise ImportError(f"Could not load module from {ku_path}")
else:
    # Fallback for older Python versions
    sys.path.insert(0, str(project_root / "tools"))
    import knowledge_updater as ku

print(f"[INFO] Successfully imported knowledge_updater from: {ku.__file__}")

# Get the functions we need
compute_hash = ku.compute_hash
score_entry = ku.score_entry
format_entry = ku.format_entry
get_knowledge_config = ku.get_knowledge_config


def test_hash():
    """Test hash deduplication."""
    a = compute_hash("https://x.com/1")
    b = compute_hash("https://x.com/1")
    assert a == b, "Same URL should produce same hash"
    assert compute_hash("https://x.com/2") != a, "Different URL should produce different hash"
    print("[OK] dedup hash")


def test_score():
    """Test entry scoring."""
    config = get_knowledge_config()

    e = {
        "title": config.get("domain", "Solar Thermal Crop Drying"),
        "abstract": config.get("domain", "Solar Thermal Crop Drying"),
        "published_date": datetime.datetime.now(),
        "citation_count": 10
    }

    keywords = config.get("keywords", ["solar", "drying", "crop"])
    s = score_entry(e, keywords, datetime.datetime.now())
    assert 0 <= s <= 10, f"Score should be between 0 and 10, got {s}"
    print(f"[OK] score={s}")


def test_format():
    """Test entry formatting."""
    entry = {
        "title": "Test Paper Title",
        "authors": ["Author One", "Author Two"],
        "year": 2026,
        "venue": "Test Venue",
        "doi_or_url": "https://doi.org/test",
        "abstract": "Test abstract for the paper"
    }

    txt = format_entry(entry, 5.0)
    assert "DOI/URL:" in txt, "Should contain DOI/URL field"
    assert "Relevance Score:" in txt, "Should contain relevance score field"
    assert "Test Paper Title" in txt, "Should contain title"
    print("[OK] format")


def test_config_loading():
    """Test configuration loading."""
    config = get_knowledge_config()
    assert "domain" in config, "Config should contain domain"
    assert "keywords" in config, "Config should contain keywords"
    assert "arxiv_categories" in config, "Config should contain arxiv_categories"
    print(f"[OK] config loaded with {len(config.get('arxiv_categories', []))} ArXiv categories")


def test_scoring_weights():
    """Test that scoring weights sum to 1.0."""
    config = get_knowledge_config()
    weights = config.get("scoring_weights", {})
    total = sum(weights.values())
    assert abs(total - 1.0) < 0.01, f"Scoring weights should sum to ~1.0, got {total}"
    print(f"[OK] scoring weights sum to {total}")


def test_arxiv_categories_configured():
    """Test that ArXiv categories are properly configured."""
    config = get_knowledge_config()
    categories = config.get("arxiv_categories", [])
    assert len(categories) > 0, "Should have ArXiv categories configured (not empty array)"
    print(f"[OK] {len(categories)} ArXiv categories configured")


def test_has_get_knowledge_config():
    """Test that get_knowledge_config function exists."""
    assert callable(get_knowledge_config), "get_knowledge_config should be callable"
    print("[OK] get_knowledge_config function exists")


def run_all_tests():
    """Run all tests."""
    print("=" * 60)
    print("Running Knowledge Updater Tests v2.0.0")
    print("=" * 60)

    tests = [
        test_has_get_knowledge_config,
        test_hash,
        test_score,
        test_format,
        test_config_loading,
        test_scoring_weights,
        test_arxiv_categories_configured,
    ]

    failed = []
    for test_func in tests:
        try:
            test_func()
        except AssertionError as e:
            print(f"[FAIL] {test_func.__name__}: {e}")
            failed.append(test_func.__name__)
        except Exception as e:
            print(f"[ERROR] {test_func.__name__}: {e}")
            import traceback
            traceback.print_exc()
            failed.append(test_func.__name__)

    print("=" * 60)
    if not failed:
        print("[PASS] All knowledge_updater tests passed")
        return 0
    else:
        print(f"[FAIL] {len(failed)} test(s) failed: {', '.join(failed)}")
        return 1


if __name__ == "__main__":
    sys.exit(run_all_tests())