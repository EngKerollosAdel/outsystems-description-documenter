
#!/usr/bin/env python3
"""
OutSystems Description Documenter - Repository Validator.

Checks repository structure, Skill metadata, coverage classifications,
test-plan mapping, documentation quality rules, official sources,
installation instructions, Markdown links, and GitHub Actions.

This validator checks repository consistency only. It does not prove
actual OutSystems 11 platform support or OML read/write capabilities.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse


REPOSITORY_URL = (
    "https://github.com/EngKerollosAdel/"
    "outsystems-description-documenter"
)

BASELINE_ELEMENT_TYPES = [
    "Database Entity",
    "Entity Attribute",
    "Static Entity",
    "Static Entity Record",
    "Structure",
    "Structure Attribute",
    "Entity Diagram",
    "Entity Relationship",
    "Application",
    "Module",
    "UI Flow",
    "Theme",
    "Site Property",
    "Client Variable",
    "Role",
    "Resource",
    "Screen",
    "Web Screen",
    "Block",
    "Web Block",
    "Screen Preparation",
    "Screen Action",
    "Action Input Parameter",
    "Action Output Parameter",
    "Local Variable",
    "UI Event",
    "Event Parameter",
    "Server Action",
    "Client Action",
    "Timer",
    "Process",
    "Entry",
    "Execute Process Activity",
    "SQL",
    "Human Activity",
    "Automatic Activity",
    "Consumed REST API Method",
    "Exposed REST API Method",
    "Consumed SOAP Web Service",
    "Exposed SOAP Web Service",
]

SUPPORT_STATUSES = {
    "SUPPORTED",
    "NOT_SUPPORTED",
    "CONDITIONAL",
    "VERSION_DEPENDENT",
    "UNVERIFIED",
}

ACCESS_STATUSES = {
    "VERIFIED",
    "NOT_AVAILABLE",
    "BLOCKED",
    "UNKNOWN",
    "NOT_APPLICABLE",
}

PROPERTY_STATUSES = {"YES", "NO", "UNKNOWN"}

REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "LICENSE",
    "references/official-sources.md",
    "references/description-quality-rules.md",
    "references/coverage-matrix.md",
    "references/outsystems-element-description-matrix.md",
    "examples/description-examples.md",
    "examples/action-comment-examples.md",
    "examples/sample-audit-report.md",
    "scripts/validate_repo.py",
    "tests/real-oml-test-plan.md",
    ".github/workflows/validate.yml",
]

README_INSTALL_PATHS = [
    ".agents/skills/outsystems-description-documenter",
    ".claude/skills/outsystems-description-documenter",
]

OFFICIAL_HOSTS = {
    "success.outsystems.com",
}

ERRORS: list[str] = []
WARNINGS: list[str] = []
ROOT = Path(__file__).resolve().parent.parent


def error(message: str) -> None:
    ERRORS.append(message)


def warning(message: str) -> None:
    WARNINGS.append(message)


def normalize(value: str) -> str:
    return re.sub(r"\s+", " ", value.strip().lower())


def normalize_status(value: str) -> str:
    value = value.strip()

    while True:
        previous = value
        value = value.strip("`*_ ")
        if value == previous:
            break

    return value.upper()


def normalize_element(value: str) -> str:
    return normalize(value)


def read_file(relative_path: str) -> str | None:
    path = ROOT / relative_path

    if not path.is_file():
        error(f"Missing required file: {relative_path}")
        return None

    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        error(f"Cannot read {relative_path}: {exc}")
        return None


def parse_table_row(line: str) -> list[str]:
    value = line.strip()

    if value.startswith("|"):
        value = value[1:]

    if value.endswith("|"):
        value = value[:-1]

    return [cell.strip() for cell in value.split("|")]


def is_separator(line: str) -> bool:
    cells = parse_table_row(line)

    return bool(cells) and all(
        re.fullmatch(r":?-{3,}:?", cell.replace(" ", ""))
        for cell in cells
    )


def parse_tables(content: str):
    lines = content.splitlines()
    index = 0

    while index + 1 < len(lines):
        if "|" not in lines[index]:
            index += 1
            continue

        if not is_separator(lines[index + 1]):
            index += 1
            continue

        headers = parse_table_row(lines[index])
        rows = []
        index += 2

        while index < len(lines) and "|" in lines[index]:
            if is_separator(lines[index]):
                index += 1
                continue

            cells = parse_table_row(lines[index])

            if len(cells) == len(headers):
                rows.append(cells)

            index += 1

        yield headers, rows


def find_table(content: str, required_headers: set[str]):
    for headers, rows in parse_tables(content):
        normalized = {normalize(header) for header in headers}

        if required_headers.issubset(normalized):
            return headers, rows

    return None


def check_required_files() -> None:
    for relative_path in REQUIRED_FILES:
        read_file(relative_path)


def check_utf8() -> None:
    for relative_path in REQUIRED_FILES:
        path = ROOT / relative_path

        if not path.is_file():
            continue

        try:
            path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            error(f"{relative_path}: UTF-8 error: {exc}")


def check_skill_metadata() -> None:
    content = read_file("SKILL.md")

    if content is None:
        return

    match = re.match(
        r"\A---\s*\n(.*?)\n---(?:\s*\n|\Z)",
        content,
        re.DOTALL,
    )

    if not match:
        error("SKILL.md has invalid or missing YAML frontmatter.")
        return

    frontmatter = match.group(1)

    if not re.search(
        r"(?m)^name:\s*outsystems-description-documenter\s*$",
        frontmatter,
    ):
        error("SKILL.md has an incorrect Skill name.")

    if not re.search(r"(?m)^description:\s*\S", frontmatter):
        error("SKILL.md is missing its description metadata.")

    if len(content.strip()) < 1000:
        error("SKILL.md appears incomplete.")


def check_coverage_matrix() -> None:
    content = read_file("references/coverage-matrix.md")

    if content is None:
        return

    required_headers = {
        "#",
        "element type",
        "description support",
        "evidence / context",
    }

    table = find_table(content, required_headers)

    if table is None:
        error(
            "Coverage Matrix must contain the columns: #, Element Type, "
            "Description Support, Evidence / Context."
        )
        return

    headers, rows = table
    indexes = {
        normalize(header): index
        for index, header in enumerate(headers)
    }

    element_index = indexes["element type"]
    support_index = indexes["description support"]
    evidence_index = indexes["evidence / context"]

    actual_elements = []
    status_counts: dict[str, int] = {}

    for number, cells in enumerate(rows, start=1):
        element = cells[element_index].strip()
        status = normalize_status(cells[support_index])
        evidence = cells[evidence_index].strip()

        if not element:
            error(f"Coverage Matrix row {number} has no element type.")
            continue

        actual_elements.append(normalize_element(element))

        if status not in SUPPORT_STATUSES:
            error(
                f"{element}: invalid Description Support status '{status}'."
            )
            continue

        status_counts[status] = status_counts.get(status, 0) + 1

        if not evidence:
            error(f"{element}: missing Evidence / Context.")

    expected = {
        normalize_element(element)
        for element in BASELINE_ELEMENT_TYPES
    }
    actual = set(actual_elements)

    if len(actual_elements) != len(actual):
        error("Coverage Matrix contains duplicate element types.")

    for element in sorted(expected - actual):
        error(f"Missing baseline element: {element}")

    for element in sorted(actual - expected):
        error(f"Unexpected baseline element: {element}")

    if len(actual_elements) != len(BASELINE_ELEMENT_TYPES):
        error(
            f"Expected {len(BASELINE_ELEMENT_TYPES)} element types; "
            f"found {len(actual_elements)}."
        )

    expected_counts = {
        "SUPPORTED": 18,
        "NOT_SUPPORTED": 0,
        "CONDITIONAL": 0,
        "VERSION_DEPENDENT": 0,
        "UNVERIFIED": 22,
    }

    for status, expected_count in expected_counts.items():
        actual_count = status_counts.get(status, 0)

        if actual_count != expected_count:
            error(
                f"Expected {expected_count} {status} classifications; "
                f"found {actual_count}."
            )

    print(
        f"Coverage: {len(actual_elements)} elements; "
        f"{status_counts.get('SUPPORTED', 0)} supported; "
        f"{status_counts.get('UNVERIFIED', 0)} unverified."
    )


def check_quality_rules() -> None:
    content = read_file("references/description-quality-rules.md")

    if content is None:
        return

    table = find_table(
        content,
        {"dimension", "weight", "evaluation"},
    )

    if table is None:
        error("Quality rules are missing the scoring dimensions table.")
        return

    headers, rows = table
    indexes = {
        normalize(header): index
        for index, header in enumerate(headers)
    }

    expected_dimensions = {
        "accuracy",
        "clarity",
        "relevance",
        "completeness",
        "conciseness",
    }

    actual_dimensions = set()
    total = 0

    for cells in rows:
        dimension = normalize(cells[indexes["dimension"]])
        weight = cells[indexes["weight"]].strip()

        if dimension not in expected_dimensions:
            continue

        actual_dimensions.add(dimension)
        match = re.fullmatch(r"(\d+)\s*%", weight)

        if not match:
            error(f"Invalid quality weight for {dimension}: {weight}")
            continue

        total += int(match.group(1))

    missing = expected_dimensions - actual_dimensions

    for dimension in sorted(missing):
        error(f"Missing quality dimension: {dimension}")

    if not missing and total != 100:
        error(f"Quality scoring weights total {total}%, not 100%.")


def check_documentation_files() -> None:
    paths = [
        "README.md",
        "SKILL.md",
        "examples/description-examples.md",
        "examples/action-comment-examples.md",
        "examples/sample-audit-report.md",
        "tests/real-oml-test-plan.md",
    ]

    for relative_path in paths:
        content = read_file(relative_path)

        if content is not None and len(content.strip()) < 100:
            error(f"{relative_path} appears incomplete.")


def check_test_plan() -> None:
    content = read_file("tests/real-oml-test-plan.md")

    if content is None:
        return

    table = find_table(
        content,
        {"test id", "element type", "expected result", "status"},
    )

    if table is None:
        error("Test Plan is missing its element coverage tests table.")
        return

    headers, rows = table
    indexes = {
        normalize(header): index
        for index, header in enumerate(headers)
    }

    actual = {}

    for cells in rows:
        test_id = cells[indexes["test id"]].strip()

        if not re.fullmatch(r"COV-\d{3}", test_id):
            continue

        if test_id in actual:
            error(f"Duplicate coverage test ID: {test_id}.")
            continue

        actual[test_id] = cells[indexes["element type"]].strip()

    for number, expected_element in enumerate(BASELINE_ELEMENT_TYPES, 1):
        test_id = f"COV-{number:03d}"
        actual_element = actual.get(test_id)

        if actual_element is None:
            error(f"Missing test case {test_id}: {expected_element}.")
            continue

        if normalize_element(actual_element) != normalize_element(
            expected_element
        ):
            error(
                f"{test_id}: expected '{expected_element}', "
                f"found '{actual_element}'."
            )

    for test_id in actual:
        number = int(test_id.split("-")[1])

        if number < 1 or number > len(BASELINE_ELEMENT_TYPES):
            error(f"Unexpected coverage test ID: {test_id}.")


def check_readme_installation() -> None:
    content = read_file("README.md")

    if content is None:
        return

    normalized = content.replace("\\", "/").lower()

    if REPOSITORY_URL.lower() not in normalized:
        error("README.md is missing the repository URL.")

    for path in README_INSTALL_PATHS:
        if path.lower() not in normalized:
            error(f"README.md is missing installation path: {path}")


def check_official_sources() -> None:
    content = read_file("references/official-sources.md")

    if content is None:
        return

    urls = re.findall(
        r"https?://[^\s<>)\]]+",
        content,
        re.IGNORECASE,
    )

    if not urls:
        error("official-sources.md contains no URLs.")
        return

    valid_count = 0

    for raw_url in urls:
        url = raw_url.rstrip(".,;:'\"`")
        parsed = urlparse(url)
        hostname = (parsed.hostname or "").lower()

        if parsed.scheme not in {"http", "https"}:
            error(f"Invalid source URL scheme: {url}")
            continue

        if hostname not in OFFICIAL_HOSTS:
            error(f"Non-official OutSystems source: {url}")
            continue

        if not re.search(
            r"/documentation/11(?:/|$)",
            parsed.path,
            re.IGNORECASE,
        ):
            error(f"Source is not an OutSystems 11 documentation URL: {url}")
            continue

        valid_count += 1

    if valid_count == 0:
        error("No valid official OutSystems 11 documentation URLs found.")

    print(f"Official documentation URLs checked: {valid_count}.")


def check_local_markdown_links() -> None:
    markdown_files = [
        path
        for path in ROOT.rglob("*.md")
        if not any(
            part in {".git", ".venv", "venv", "__pycache__"}
            for part in path.parts
        )
    ]

    pattern = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")

    for markdown_file in markdown_files:
        try:
            content = markdown_file.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue

        for match in pattern.finditer(content):
            target = match.group(1).strip()

            if not target:
                continue

            if target.startswith(
                ("<", "http://", "https://", "mailto:", "tel:")
            ):
                continue

            target = target.split("#", 1)[0].split("?", 1)[0]

            if not target:
                continue

            target = unquote(target)
            resolved = (markdown_file.parent / target).resolve()

            if not resolved.exists():
                error(
                    f"Broken Markdown link in "
                    f"{markdown_file.relative_to(ROOT)}: {target}"
                )


def check_workflow() -> None:
    content = read_file(".github/workflows/validate.yml")

    if content is None:
        return

    required_fragments = [
        "actions/checkout@",
        "actions/setup-python@",
        "python-version:",
        "python -m py_compile scripts/validate_repo.py",
        "python scripts/validate_repo.py --root .",
        "git diff --check",
    ]

    for fragment in required_fragments:
        if fragment not in content:
            error(
                f"Workflow is missing required configuration: {fragment}"
            )

    if not re.search(r"(?m)^jobs:\s*$", content):
        error("Workflow is missing the top-level jobs section.")

    if not re.search(r"(?m)^  repository-validation:\s*$", content):
        error("Workflow is missing repository-validation job.")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate the OutSystems Description Documenter repo."
    )
    parser.add_argument(
        "--root",
        default=".",
        help="Repository root directory (default: current directory).",
    )
    args = parser.parse_args()

    global ROOT
    ROOT = Path(args.root).resolve()

    if not ROOT.is_dir():
        print(f"ERROR: Repository root does not exist: {ROOT}")
        return 2

    print("=" * 65)
    print("OutSystems Description Documenter - Repository Validation")
    print(f"Repository root: {ROOT}")
    print("=" * 65)

    checks = [
        ("Required repository files", check_required_files),
        ("UTF-8 integrity", check_utf8),
        ("Skill metadata", check_skill_metadata),
        ("Coverage Matrix", check_coverage_matrix),
        ("Description quality rules", check_quality_rules),
        ("Documentation completeness", check_documentation_files),
        ("Test Plan mapping", check_test_plan),
        ("README installation", check_readme_installation),
        ("Official OutSystems sources", check_official_sources),
        ("Local Markdown links", check_local_markdown_links),
        ("GitHub Actions workflow", check_workflow),
    ]

    for name, check in checks:
        print(f"\nChecking: {name}")

        try:
            check()
        except Exception as exc:
            error(f"{name}: unexpected error: {exc}")

    print("\n" + "=" * 65)
    print("VALIDATION SUMMARY")
    print("=" * 65)
    print(f"Errors: {len(ERRORS)}")
    print(f"Warnings: {len(WARNINGS)}")

    if ERRORS:
        print("\nERRORS:")
        for item in ERRORS:
            print(f"- {item}")

    if WARNINGS:
        print("\nWARNINGS:")
        for item in WARNINGS:
            print(f"- {item}")

    if ERRORS:
        print("\nRepository validation FAILED.")
        return 1

    print("\nRepository validation PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
