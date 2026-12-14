"""Automated tests for the Cyfonii GitHub Profile README Kit."""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

from scripts.generate_cyfonii_assets import generate_all

ROOT = Path(__file__).resolve().parent.parent
EXPECTED = [
    "cyfonii-hero.svg",
    "cyfonii-architecture.svg",
    "cyfonii-projects.svg",
    "cyfonii-roadmap.svg",
    "cyfonii-footer.svg",
]


@pytest.fixture(scope="session", autouse=True)
def build_svgs() -> list[Path]:
    return generate_all(ROOT)


@pytest.mark.parametrize("filename", EXPECTED)
def test_svg_valid_xml_and_theme(filename: str) -> None:
    path = ROOT / "assets" / filename
    assert path.exists()
    content = path.read_text(encoding="utf-8")
    root = ET.fromstring(content)
    assert root.tag.endswith("svg")
    assert "#070A29" in content
    ns = {"svg": "http://www.w3.org/2000/svg"}
    assert root.find("svg:title", ns) is not None
    assert root.find("svg:desc", ns) is not None


def test_readme_links_all_cyfonii_svgs() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    refs = re.findall(r'src="\./(assets/cyfonii-[^"]+\.svg)"', readme)
    assert len(refs) == len(EXPECTED)
    for rel in refs:
        assert (ROOT / rel).exists()
