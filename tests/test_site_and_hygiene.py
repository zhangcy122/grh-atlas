"""Tests for static observatory compilation, CLI, and public repository hygiene."""

from __future__ import annotations

import json
import re
from pathlib import Path
import pytest

from grh_atlas.cli import main as cli_main
from grh_atlas.site_builder import compile_static_site

REPO_ROOT = Path(__file__).resolve().parent.parent
REAL_GRH_ROOT = Path("/home/ubuntu/Projects/github/grh-lean")


@pytest.mark.skipif(not (REAL_GRH_ROOT / "grh").is_dir(), reason="Local grh-lean checkout not present")
def test_compile_static_site_and_cli(tmp_path: Path):
    out_dir = tmp_path / "docs"
    receipt = compile_static_site(REAL_GRH_ROOT, out_dir)
    assert receipt["nodes"] == 803
    assert receipt["edges"] >= 1700
    assert (out_dir / "index.html").is_file()
    assert (out_dir / "BLUEPRINT.md").is_file()
    assert (out_dir / "data" / "atlas.json").is_file()
    assert (out_dir / "data" / "atlas.js").is_file()

    payload = json.loads((out_dir / "data" / "atlas.json").read_text(encoding="utf-8"))
    assert payload["meta"]["total_files"] == 803
    assert len(payload["spine"]) == 7
    assert payload["audit"]["total_checked"] == 228

    rc = cli_main(["collapse", "--source", str(REAL_GRH_ROOT), "New.Reduction.MainInequality"])
    assert rc == 0

    html = (out_dir / "index.html").read_text(encoding="utf-8")
    assert 'property="og:image"' in html
    assert 'name="twitter:card"' in html
    assert 'rel="icon"' in html
    assert "idToIdx.get('New.UpperBound.Objects.Rows')" in html


def test_og_preview_asset_present():
    og_png = REPO_ROOT / "docs" / "og-preview.png"
    assert og_png.is_file(), "docs/og-preview.png must exist for OpenGraph social previews"
    header = og_png.read_bytes()[:8]
    assert header == b"\x89PNG\r\n\x1a\n", "docs/og-preview.png must be a valid PNG image"
    assert og_png.stat().st_size > 10_000


def test_public_repository_hygiene():
    """Verify no internal workflow terms leak into public repository deliverables."""
    # Construct patterns dynamically so the hygiene test remains self-clean
    forbidden = [
        re.compile(r"\b" + "c" + "aw" + r"\b", re.I),
        re.compile("code[-_ ]as[-_ ]" + "world", re.I),
        re.compile("proof[-_ ]as[-_ ]" + "world", re.I),
        re.compile("epistemic[-_ ]?" + "sandbox", re.I),
        re.compile("apache\\s+" + "age", re.I),
        re.compile(r"jupy\." + "md", re.I),
        re.compile("open" + "spec", re.I),
    ]
    scan_paths: list[Path] = []
    for rel in ("README.md", ".gitignore", "pyproject.toml"):
        p = REPO_ROOT / rel
        if p.is_file():
            scan_paths.append(p)
    for folder in ("grh_atlas", "docs", ".github"):
        d = REPO_ROOT / folder
        if d.is_dir():
            for fp in d.rglob("*"):
                if fp.is_file() and fp.suffix in (".py", ".html", ".md", ".yml", ".yaml", ".json", ".js"):
                    scan_paths.append(fp)

    hits: list[str] = []
    for fp in scan_paths:
        text = fp.read_text(encoding="utf-8", errors="ignore")
        for pat in forbidden:
            if pat.search(text):
                hits.append(f"{fp.relative_to(REPO_ROOT)} matched {pat.pattern}")

    assert hits == [], f"Public hygiene violations detected: {hits}"
