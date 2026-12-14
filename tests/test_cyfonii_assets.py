"""Automated tests for the upgraded Cyfonii GitHub Profile README Kit."""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

from scripts.generate_cyfonii_assets import generate_all

ROOT = Path(__file__).resolve().parent.parent
EXPECTED = [
    "cyfonii-hero.svg",
    "cyfonii-languages.svg",
    "cyfonii-architecture.svg",
    "cyfonii-projects.svg",
    "cyfonii-roadmap.svg",
    "cyfonii-footer.svg",
]
FORBIDDEN = ("CGPA", "7.04", "Arpana", "Children's Academy", "76.4%", "80.67%")


@pytest.fixture(scope="session", autouse=True)
def build_svgs() -> list[Path]:
    return generate_all(ROOT)


@pytest.mark.parametrize("filename", EXPECTED)
def test_svg_valid_xml_native_width_and_no_removed_fields(filename: str) -> None:
    path = ROOT / "assets" / filename
    assert path.exists()
    content = path.read_text(encoding="utf-8")
    root = ET.fromstring(content)
    assert root.tag.endswith("svg")
    assert root.attrib.get("width") == "900"
    for term in FORBIDDEN:
        assert term not in content, f"Removed term {term!r} still in {filename}"


def test_readme_links_all_svgs_and_omits_cgpa_and_school() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    refs = re.findall(r'src="\./(assets/cyfonii-[^"]+\.svg)"', readme)
    assert len(refs) == len(EXPECTED)
    for rel in refs:
        assert (ROOT / rel).exists()
    for term in FORBIDDEN:
        assert term not in readme
