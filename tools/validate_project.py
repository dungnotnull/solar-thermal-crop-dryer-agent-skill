"""
validate_project.py — Skill 303: solar-thermal-crop-dryer v2.0.0
Project structure validation against the 8-File Contract and v2.0.0 requirements.

Validates:
- 8-File Contract compliance
- Modular directory structure
- Configuration system
- Hooks system
- Reference materials
- Asset templates and diagrams
- Tool functionality
- Test coverage

Usage:
    python tools/validate_project.py
    python tools/validate_project.py --verbose
"""

import sys
import argparse
from pathlib import Path
from typing import List, Dict, Any, Tuple

# Colors for terminal output
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    RESET = '\033[0m'

    @staticmethod
    def ok(msg: str):
        return f"{Colors.GREEN}[OK]{Colors.RESET} {msg}"

    @staticmethod
    def fail(msg: str):
        return f"{Colors.RED}[FAIL]{Colors.RESET} {msg}"

    @staticmethod
    def warn(msg: str):
        return f"{Colors.YELLOW}[WARN]{Colors.RESET} {msg}"

    @staticmethod
    def info(msg: str):
        return f"{Colors.BLUE}[INFO]{Colors.RESET} {msg}"


class ProjectValidator:
    """Validates the solar-thermal-crop-dryer project structure."""

    def __init__(self, project_root: Path, verbose: bool = False):
        self.project_root = project_root
        self.verbose = verbose
        self.errors: List[str] = []
        self.warnings: List[str] = []
        self.passed_checks: List[str] = []

    def check_8_file_contract(self) -> bool:
        """Validate 8-File Contract compliance."""
        print("\n" + "=" * 60)
        print("Checking 8-File Contract Compliance")
        print("=" * 60)

        required_files = {
            "CLAUDE.md": "Skill identity and harness flow",
            "PROJECT-detail.md": "Full technical specification",
            "PROJECT-DEVELOPMENT-PHASE-TRACKING.md": "Build roadmap",
            "README.md": "Public-facing documentation",
            "skills/main.md": "Primary harness orchestrator",
            "SECOND-KNOWLEDGE-BRAIN.md": "Living knowledge base",
            "tools/knowledge_updater.py": "Knowledge crawl pipeline",
            "tests/test-scenarios.md": "Test scenarios definition",
        }

        all_present = True
        for file_path, description in required_files.items():
            full_path = self.project_root / file_path
            if full_path.exists():
                self.passed_checks.append(f"8-File Contract: {file_path} present")
                print(Colors.ok(f"{file_path} - {description}"))
            else:
                self.errors.append(f"8-File Contract: {file_path} missing")
                print(Colors.fail(f"{file_path} - MISSING"))
                all_present = False

        return all_present

    def check_modular_structure(self) -> bool:
        """Validate v2.0.0 modular directory structure."""
        print("\n" + "=" * 60)
        print("Checking v2.0.0 Modular Structure")
        print("=" * 60)

        required_dirs = {
            "config": "Configuration management",
            "references": "Domain knowledge materials",
            "assets": "Templates and diagrams",
            "skills": "Skill implementations",
            "tools": "Utility scripts",
            "tests": "Test scenarios and results",
        }

        required_files = {
            "config/settings.py": "Type-safe configuration system",
            "config/hooks.py": "Lifecycle hooks system",
            "config/.env.example": "Environment variable template",
            "SKILL.md": "Skill registry documentation",
        }

        all_present = True

        # Check directories
        for dir_name, description in required_dirs.items():
            dir_path = self.project_root / dir_name
            if dir_path.exists() and dir_path.is_dir():
                self.passed_checks.append(f"Modular Structure: {dir_name}/ directory exists")
                print(Colors.ok(f"{dir_name}/ - {description}"))
            else:
                self.errors.append(f"Modular Structure: {dir_name}/ directory missing")
                print(Colors.fail(f"{dir_name}/ - MISSING"))
                all_present = False

        # Check files
        for file_path, description in required_files.items():
            full_path = self.project_root / file_path
            if full_path.exists():
                self.passed_checks.append(f"Modular Structure: {file_path} present")
                print(Colors.ok(f"{file_path} - {description}"))
            else:
                self.errors.append(f"Modular Structure: {file_path} missing")
                print(Colors.fail(f"{file_path} - MISSING"))
                all_present = False

        return all_present

    def check_reference_materials(self) -> bool:
        """Validate comprehensive reference materials."""
        print("\n" + "=" * 60)
        print("Checking Reference Materials")
        print("=" * 60)

        required_refs = {
            "references/solar-collector-design.md": "Solar collector design parameters",
            "references/drying-kinetics.md": "Drying kinetics models and formulas",
            "references/heat-pump-dehumidification.md": "Heat pump systems documentation",
        }

        all_present = True
        for ref_path, description in required_refs.items():
            full_path = self.project_root / ref_path
            if full_path.exists():
                # Check if file has content
                content = full_path.read_text(encoding='utf-8', errors='ignore')
                if len(content) > 1000:  # Should have substantial content
                    self.passed_checks.append(f"References: {ref_path} present with content")
                    print(Colors.ok(f"{ref_path} - {description}"))
                else:
                    self.warnings.append(f"References: {ref_path} appears empty or minimal")
                    print(Colors.warn(f"{ref_path} - Minimal content"))
            else:
                self.errors.append(f"References: {ref_path} missing")
                print(Colors.fail(f"{ref_path} - MISSING"))
                all_present = False

        return all_present

    def check_asset_templates(self) -> bool:
        """Validate asset templates and diagrams."""
        print("\n" + "=" * 60)
        print("Checking Asset Templates and Diagrams")
        print("=" * 60)

        required_assets = {
            "assets/templates/report-template.md": "Standardized output template",
            "assets/diagrams/system-architecture.md": "System architecture documentation",
        }

        all_present = True
        for asset_path, description in required_assets.items():
            full_path = self.project_root / asset_path
            if full_path.exists():
                content = full_path.read_text(encoding='utf-8', errors='ignore')
                if len(content) > 500:
                    self.passed_checks.append(f"Assets: {asset_path} present with content")
                    print(Colors.ok(f"{asset_path} - {description}"))
                else:
                    self.warnings.append(f"Assets: {asset_path} appears minimal")
                    print(Colors.warn(f"{asset_path} - Minimal content"))
            else:
                self.errors.append(f"Assets: {asset_path} missing")
                print(Colors.fail(f"{asset_path} - MISSING"))
                all_present = False

        return all_present

    def check_sub_skills(self) -> bool:
        """Validate all sub-skill files exist and have proper structure."""
        print("\n" + "=" * 60)
        print("Checking Sub-Skills")
        print("=" * 60)

        required_sub_skills = {
            "skills/sub-gather-requirements.md": "Requirements gathering",
            "skills/sub-evidence-collector.md": "Evidence collection",
            "skills/sub-core-analysis.md": "Core analysis",
            "skills/sub-knowledge-updater.md": "Knowledge base queries",
            "skills/sub-advisor.md": "Advisory synthesis",
        }

        all_present = True
        for skill_path, description in required_sub_skills.items():
            full_path = self.project_root / skill_path
            if full_path.exists():
                content = full_path.read_text(encoding='utf-8', errors='ignore')
                # Check for proper frontmatter
                if content.startswith('---'):
                    self.passed_checks.append(f"Sub-skills: {skill_path} present with frontmatter")
                    print(Colors.ok(f"{skill_path} - {description}"))
                else:
                    self.warnings.append(f"Sub-skills: {skill_path} missing frontmatter")
                    print(Colors.warn(f"{skill_path} - Missing frontmatter"))
            else:
                self.errors.append(f"Sub-skills: {skill_path} missing")
                print(Colors.fail(f"{skill_path} - MISSING"))
                all_present = False

        return all_present

    def check_configuration_system(self) -> bool:
        """Validate configuration system is functional."""
        print("\n" + "=" * 60)
        print("Checking Configuration System")
        print("=" * 60)

        try:
            sys.path.insert(0, str(self.project_root))
            from config.settings import get_config, SkillConfig

            config = get_config()

            # Check if it's the right type
            if isinstance(config, dict):
                self.errors.append("Configuration system: get_config() returns dict instead of SkillConfig")
                print(Colors.fail("get_config() returns dict - broken"))
                return False

            # Check essential attributes
            essential_attrs = ['environment', 'log_level', 'llm', 'knowledge', 'api', 'features', 'quality_gates', 'paths']
            missing_attrs = []
            for attr in essential_attrs:
                if not hasattr(config, attr):
                    missing_attrs.append(attr)

            if missing_attrs:
                self.errors.append(f"Configuration system: Missing attributes: {missing_attrs}")
                print(Colors.fail(f"Missing config attributes: {missing_attrs}"))
                return False

            self.passed_checks.append("Configuration system: Functional")
            print(Colors.ok("Configuration system loads correctly"))
            print(Colors.info(f"  Environment: {config.environment.value}"))
            print(Colors.info(f"  Log Level: {config.log_level.value}"))
            return True

        except Exception as e:
            self.errors.append(f"Configuration system: Failed to load - {str(e)}")
            print(Colors.fail(f"Configuration system failed: {str(e)}"))
            return False

    def check_hooks_system(self) -> bool:
        """Validate hooks system is functional."""
        print("\n" + "=" * 60)
        print("Checking Hooks System")
        print("=" * 60)

        try:
            sys.path.insert(0, str(self.project_root))
            from config.hooks import get_hook_manager, HookManager, LifecycleEvent

            hook_manager = get_hook_manager()

            # Check if it's the right type
            if not isinstance(hook_manager, HookManager):
                self.errors.append("Hooks system: get_hook_manager() doesn't return HookManager")
                print(Colors.fail("Hook manager type incorrect"))
                return False

            # Test basic functionality
            stats = hook_manager.get_stats()
            if not isinstance(stats, dict):
                self.errors.append("Hooks system: get_stats() doesn't return dict")
                print(Colors.fail("Hook manager stats incorrect"))
                return False

            self.passed_checks.append("Hooks system: Functional")
            print(Colors.ok("Hooks system loads correctly"))
            print(Colors.info(f"  Total registrations: {stats.get('total_registrations', 0)}"))
            return True

        except Exception as e:
            self.errors.append(f"Hooks system: Failed to load - {str(e)}")
            print(Colors.fail(f"Hooks system failed: {str(e)}"))
            return False

    def check_knowledge_pipeline(self) -> bool:
        """Validate knowledge pipeline is functional."""
        print("\n" + "=" * 60)
        print("Checking Knowledge Pipeline")
        print("=" * 60)

        try:
            # Import and test knowledge pipeline using direct import
            if sys.version_info >= (3, 5):
                import importlib.util
                ku_path = self.project_root / "tools" / "knowledge_updater.py"
                spec = importlib.util.spec_from_file_location("knowledge_updater", ku_path)
                if spec and spec.loader:
                    ku = importlib.util.module_from_spec(spec)
                    sys.modules["knowledge_updater"] = ku
                    spec.loader.exec_module(ku)
                else:
                    raise ImportError(f"Could not load module from {ku_path}")
            else:
                sys.path.insert(0, str(self.project_root / "tools"))
                import knowledge_updater as ku

            # Test get_knowledge_config
            get_knowledge_config = ku.get_knowledge_config
            config = get_knowledge_config()

            if not isinstance(config, dict):
                self.errors.append("Knowledge pipeline: get_knowledge_config() doesn't return dict")
                print(Colors.fail("Knowledge config type incorrect"))
                return False

            # Check for ArXiv categories (not empty)
            arxiv_categories = config.get("arxiv_categories", [])
            if not arxiv_categories or len(arxiv_categories) == 0:
                self.errors.append("Knowledge pipeline: No ArXiv categories configured")
                print(Colors.fail("ArXiv categories not configured"))
                return False

            self.passed_checks.append("Knowledge pipeline: Functional")
            print(Colors.ok("Knowledge pipeline loads correctly"))
            print(Colors.info(f"  ArXiv categories: {len(arxiv_categories)}"))
            print(Colors.info(f"  Keywords: {len(config.get('keywords', []))}"))
            return True

        except Exception as e:
            self.errors.append(f"Knowledge pipeline: Failed to load - {str(e)}")
            print(Colors.fail(f"Knowledge pipeline failed: {str(e)}"))
            import traceback
            traceback.print_exc()
            return False

    def check_documentation_consistency(self) -> bool:
        """Check documentation consistency across files."""
        print("\n" + "=" * 60)
        print("Checking Documentation Consistency")
        print("=" * 60)

        issues = []

        # Check version consistency
        version_pattern = r"v?\d+\.\d+\.\d+"

        # Files that should contain version numbers
        files_to_check = [
            "CLAUDE.md",
            "README.md",
            "PROJECT-DEVELOPMENT-PHASE-TRACKING.md",
            "SKILL.md"
        ]

        versions_found = {}
        for file_name in files_to_check:
            file_path = self.project_root / file_name
            if file_path.exists():
                content = file_path.read_text(encoding='utf-8', errors='ignore')
                import re
                matches = re.findall(version_pattern, content)
                if matches:
                    # Get the first version found
                    version = matches[0].lstrip('v')
                    versions_found[file_name] = version
                    print(Colors.info(f"{file_name}: version {version}"))
                else:
                    issues.append(f"{file_name}: No version found")
                    print(Colors.warn(f"{file_name}: No version found"))

        # Check if all versions are consistent
        if len(set(versions_found.values())) > 1:
            issues.append(f"Version inconsistency across files: {versions_found}")
            print(Colors.fail("Version numbers inconsistent"))

        if issues:
            for issue in issues:
                self.warnings.append(f"Documentation: {issue}")
            return False
        else:
            self.passed_checks.append("Documentation: Versions consistent")
            print(Colors.ok("Documentation versions consistent"))
            return True

    def run_all_validations(self) -> bool:
        """Run all validation checks."""
        print(Colors.info("=" * 60))
        print(Colors.info("PROJECT VALIDATION: solar-thermal-crop-dryer v2.0.0"))
        print(Colors.info("=" * 60))

        results = []

        # Run all checks
        results.append(("8-File Contract", self.check_8_file_contract()))
        results.append(("Modular Structure", self.check_modular_structure()))
        results.append(("Reference Materials", self.check_reference_materials()))
        results.append(("Asset Templates", self.check_asset_templates()))
        results.append(("Sub-Skills", self.check_sub_skills()))
        results.append(("Configuration System", self.check_configuration_system()))
        results.append(("Hooks System", self.check_hooks_system()))
        results.append(("Knowledge Pipeline", self.check_knowledge_pipeline()))
        results.append(("Documentation Consistency", self.check_documentation_consistency()))

        # Summary
        print("\n" + "=" * 60)
        print("VALIDATION SUMMARY")
        print("=" * 60)

        passed = sum(1 for _, result in results if result)
        total = len(results)

        for check_name, result in results:
            status = Colors.ok("PASS") if result else Colors.fail("FAIL")
            print(f"{status}: {check_name}")

        print("\n" + "=" * 60)
        print(f"Total: {passed}/{total} checks passed")

        if self.errors:
            print(f"\n{Colors.RED}Errors ({len(self.errors)}):")
            for error in self.errors:
                print(f"  - {error}")

        if self.warnings:
            print(f"\n{Colors.YELLOW}Warnings ({len(self.warnings)}):")
            for warning in self.warnings:
                print(f"  - {warning}")

        if passed == total:
            print(f"\n{Colors.GREEN}[SUCCESS]{Colors.RESET} All validations passed!")
            print(f"{Colors.GREEN}Project is ready for go-live and open-source release.")
            return True
        else:
            print(f"\n{Colors.RED}[FAILURE]{Colors.RESET} Some validations failed.")
            print(f"{Colors.RED}Project is not ready for go-live.")
            return False


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Validate solar-thermal-crop-dryer project structure"
    )
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    parser.add_argument("--project-root", type=str, help="Project root directory")

    args = parser.parse_args()

    # Determine project root
    if args.project_root:
        project_root = Path(args.project_root)
    else:
        project_root = Path(__file__).resolve().parent.parent

    print(f"Validating project at: {project_root}")

    # Run validations
    validator = ProjectValidator(project_root, args.verbose)
    success = validator.run_all_validations()

    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()