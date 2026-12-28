from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_bilingual_context_and_retrospective_deliverables_are_present():
    required = (
        "01-context/context.en.md",
        "01-context/context.fr.md",
        "06-retrospective/measurable-results.en.md",
        "06-retrospective/measurable-results.fr.md",
        "06-retrospective/retrospective.en.md",
        "06-retrospective/retrospective.fr.md",
    )
    for relative_path in required:
        path = ROOT / relative_path
        assert path.is_file(), f"Missing required artifact: {relative_path}"
        assert len(path.read_text(encoding="utf-8-sig").strip()) >= 100, (
            f"Deliverable is empty or incomplete: {relative_path}"
        )


def test_readme_is_descriptive_and_no_markdown_deliverable_is_empty():
    readme = ROOT / "README.md"
    assert readme.is_file()
    assert len(readme.read_text(encoding="utf-8-sig").strip()) >= 500

    empty = [
        str(path.relative_to(ROOT))
        for path in ROOT.rglob("*.md")
        if ".git" not in path.parts
        and not path.read_text(encoding="utf-8-sig").strip()
    ]
    assert not empty, f"Empty Markdown deliverables: {empty}"


def test_bilingual_ma_due_diligence_and_integration_deliverables_are_present():
    required = (
        "05-governance/ma-enterprise-due-diligence-and-integration-governance.en.md",
        "05-governance/ma-enterprise-due-diligence-and-integration-governance.fr.md",
    )
    for relative_path in required:
        path = ROOT / relative_path
        assert path.is_file(), f"Missing M&A governance deliverable: {relative_path}"
        assert len(path.read_text(encoding="utf-8-sig").strip()) >= 500
