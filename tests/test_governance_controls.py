from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_programme_authority_and_residual_risk_delegation_are_limited():
    charter = (ROOT / "03-implementation/pmp-charter.en.md").read_text(encoding="utf-8")
    committee = (ROOT / "05-governance/steering-committee.en.md").read_text(encoding="utf-8")
    assert "cannot unilaterally reallocate the EUR 10M budget" in charter
    assert "only risks within its written delegation" in committee


def test_cobit_domains_use_cobit_2019_names():
    doc = (ROOT / "02-architecture/cobit-governance.en.md").read_text(encoding="utf-8")
    assert "Build, Acquire and Implement" in doc
    assert "Monitor, Evaluate and Assess" in doc
