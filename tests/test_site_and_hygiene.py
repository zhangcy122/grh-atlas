"""Tests for static observatory compilation, CLI, and public repository hygiene."""

from __future__ import annotations

import json
import re
import xml.etree.ElementTree as ET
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
    assert (out_dir / "observatory.html").is_file()
    assert (out_dir / "BLUEPRINT.md").is_file()
    assert (out_dir / "robots.txt").is_file()
    assert (out_dir / "sitemap.xml").is_file()
    assert (out_dir / "data" / "atlas.json").is_file()
    assert (out_dir / "data" / "atlas.js").is_file()
    assert receipt["robots_txt_bytes"] > 0
    assert receipt["sitemap_xml_bytes"] > 0

    robots_txt = (out_dir / "robots.txt").read_text(encoding="utf-8")
    assert "User-agent: *" in robots_txt
    assert "Allow: /" in robots_txt
    assert "Sitemap: https://zhangcy122.github.io/grh-atlas/sitemap.xml" in robots_txt

    sitemap_xml = (out_dir / "sitemap.xml").read_text(encoding="utf-8")
    sitemap_root = ET.fromstring(sitemap_xml)
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    sitemap_locs = {el.text for el in sitemap_root.findall("sm:url/sm:loc", ns)}
    assert "https://zhangcy122.github.io/grh-atlas/" in sitemap_locs
    assert "https://zhangcy122.github.io/grh-atlas/observatory.html" in sitemap_locs
    assert "https://zhangcy122.github.io/grh-atlas/BLUEPRINT.md" in sitemap_locs

    payload = json.loads((out_dir / "data" / "atlas.json").read_text(encoding="utf-8"))
    assert payload["meta"]["total_files"] == 803
    assert len(payload["spine"]) == 7
    assert payload["audit"]["total_checked"] == 228

    rc = cli_main(["collapse", "--source", str(REAL_GRH_ROOT), "New.Reduction.MainInequality"])
    assert rc == 0

    keynote_html = (out_dir / "index.html").read_text(encoding="utf-8")
    assert 'property="og:image"' in keynote_html
    assert 'name="twitter:card"' in keynote_html
    assert 'rel="icon"' in keynote_html
    assert "window.GRH_KEYNOTE" in keynote_html
    assert 'data-act="9"' in keynote_html
    assert 'id="btn-mode"' in keynote_html
    assert 'id="cinema-subtitle"' in keynote_html
    assert "setMode:" in keynote_html
    assert 'href="media/grh-atlas-cinema-1080p.mp4"' in keynote_html
    assert 'href="og-preview.png"' in keynote_html

    # Verify mobile responsive shell contracts in Keynote HTML
    assert "viewport-fit=cover" in keynote_html
    assert "100dvh" in keynote_html
    assert "safe-area-inset" in keynote_html
    assert 'id="btn-more-mobile"' in keynote_html
    assert "stage-grid-nebula" in keynote_html
    assert 'style="grid-template-columns: 0.88fr 1.32fr;"' not in keynote_html
    assert "touchstart" in keynote_html and "touchend" in keynote_html

    # Verify documentary narrative arc, interactive intuition labs & takeaway cards
    assert 'id="prime-coin-slider"' in keynote_html
    assert 'id="btn-cancel-squeeze"' in keynote_html
    assert 'id="judge-btns"' in keynote_html
    assert 'id="btn-copy-takeaways"' in keynote_html
    assert keynote_html.count('class="takeaway-card"') == 3
    assert "setPrimeRange:" in keynote_html
    assert "setCancelState," in keynote_html

    # Verify Layperson Chinese copy stays completely free of unexplained PhD jargon & hollow clichés
    lay_zh_match = re.search(r"layperson:\s*\{\s*zh:\s*\{(.*?)\n\s*\},\s*en:", keynote_html, re.S)
    assert lay_zh_match is not None, "Expected layperson.zh dictionary in Keynote HTML"
    lay_zh_block = lay_zh_match.group(1)
    forbidden_layperson_jargon = [
        "自守形式", "扭曲格", "Petersson", "Bessel", "Galois",
        "Selmer", "p-进", "Hodge", "Hecke", "阿基米德",
        "酉群", "同余分母", "Theta", "Landau", "二次扭曲",
        "TCB", "BFS", "Mathlib", "Re(s)", "star_inequality", "mainAmount",
    ]
    leaked_jargon = [t for t in forbidden_layperson_jargon if t in lay_zh_block]
    assert leaked_jargon == [], f"Layperson Chinese mode must avoid unexplained jargon: {leaked_jargon}"

    # Verify real historical/2026 drama anchors & forward cliffhanger subtitles (no copy-paste clichés)
    for anchor in ("1859", "Levent Alpöge", "Claude", "Anthropic", "抛硬币"):
        assert anchor in lay_zh_block, f"Missing documentary anchor '{anchor}' in layperson.zh"
    for cliche in ("一句话秒懂：", "比 99% 的人更懂", "恭喜！你已经看懂了全貌", "有人写出了"):
        assert cliche not in lay_zh_block, f"Forbidden hollow cliché '{cliche}' leaked into layperson.zh"
    subs = [
        m.group(1)
        for m in re.finditer(r"sub[0-8]:\s*'((?:\\'|[^'])*)'", lay_zh_block)
    ]
    assert len(subs) == 9
    assert sum(1 for s in subs if "→" in s) >= 8, "Transition subtitles must pull the narrative forward"

    obs_html = (out_dir / "observatory.html").read_text(encoding="utf-8")
    assert "idToIdx.get('New.UpperBound.Objects.Rows')" in obs_html
    assert "minmax(min(100%, 280px), 1fr)" in obs_html
    assert "@media (max-width: 640px)" in obs_html

    # Verify SEO canonical, JSON-LD, high-intent title keywords, and topbar Star CTA
    keynote_title = re.search(r"<title>(.*?)</title>", keynote_html, re.S)
    assert keynote_title is not None
    assert "Riemann Hypothesis" in keynote_title.group(1)
    assert "lsernau/grh-lean" in keynote_title.group(1)
    assert '<link rel="canonical" href="https://zhangcy122.github.io/grh-atlas/" />' in keynote_html

    topbar_match = re.search(r'<header class="topbar">(.*?)</header>', keynote_html, re.S)
    assert topbar_match is not None
    assert 'id="btn-top-github"' in topbar_match.group(1)
    assert 'href="https://github.com/zhangcy122/grh-atlas"' in topbar_match.group(1)

    keynote_ld_match = re.search(
        r'<script type="application/ld\+json">(.*?)</script>', keynote_html, re.S
    )
    assert keynote_ld_match is not None
    keynote_ld = json.loads(keynote_ld_match.group(1))
    assert keynote_ld["@type"] == "WebApplication"
    assert keynote_ld["url"] == "https://zhangcy122.github.io/grh-atlas/"
    assert keynote_ld["codeRepository"] == "https://github.com/zhangcy122/grh-atlas"
    assert "Riemann Hypothesis" in keynote_ld["about"]

    obs_title = re.search(r"<title>(.*?)</title>", obs_html, re.S)
    assert obs_title is not None
    assert "Riemann Hypothesis" in obs_title.group(1)
    assert "lsernau/grh-lean" in obs_title.group(1)
    assert '<link rel="canonical" href="https://zhangcy122.github.io/grh-atlas/observatory.html" />' in obs_html
    assert 'property="og:url" content="https://zhangcy122.github.io/grh-atlas/observatory.html"' in obs_html
    obs_ld_match = re.search(
        r'<script type="application/ld\+json">(.*?)</script>', obs_html, re.S
    )
    assert obs_ld_match is not None
    obs_ld = json.loads(obs_ld_match.group(1))
    assert obs_ld["@type"] == "WebApplication"
    assert obs_ld["url"] == "https://zhangcy122.github.io/grh-atlas/observatory.html"

    # Verify URL deep-linking, upstream source anchors, and bidirectional citation-to-DAG bridge
    for marker in (
        "URLSearchParams(window.location.search)",
        "history.replaceState",
        "stateAliasMap",
        "not_compared",
        'id="btn-copy-permalink"',
        'id="btn-copy-audit-permalink"',
        "https://github.com/lsernau/grh-lean/blob/main/grh/src/",
        'id="insp-source-link"',
        "#L${d.l}",
        'id="insp-imports"',
        'id="insp-dependents"',
        'id="insp-citations"',
        'id="cit-quick-filters"',
        'id="cit-sort"',
        "refFileToModId",
        "modToCitations",
        "data-cit-jump",
    ):
        assert marker in obs_html, f"Missing Observatory reviewer contract marker: {marker}"

    # Verify suffix-safe REFERENCES.md -> 803-module exact resolution (253 / 253)
    node_map = {n["id"]: n for n in payload["nodes"]}
    normalized_refs = [
        (raw_file, (raw_file.strip()[:-5] if raw_file.strip().lower().endswith(".lean") else raw_file.strip()).replace("/", "."))
        for entry in payload["audit"]["entries"]
        for raw_file in entry["files"]
    ]
    unresolved_refs = [raw_file for raw_file, mod_id in normalized_refs if mod_id not in node_map]
    resolved_mods = [mod_id for _, mod_id in normalized_refs if mod_id in node_map]
    assert unresolved_refs == [], f"Unresolved REFERENCES.md file paths: {unresolved_refs}"
    assert len(resolved_mods) == 253
    assert node_map["Lib.Adelic.Reduction.FiniteVolume"]["collapse"] == 320
    assert node_map["Lib.DiscreteSeries.Holomorphic.HighestVectorExtension"]["collapse"] == 282

    # Verify zero residual 'ledger' wording in freshly compiled observatory & blueprint
    blueprint_text = (out_dir / "BLUEPRINT.md").read_text(encoding="utf-8")
    assert "ledger" not in obs_html.lower()
    assert "ledger" not in blueprint_text.lower()


def test_reviewer_terminology_and_readme_deep_links():
    """Verify zero 'ledger' residual across reviewer source/docs and presence of README deep links."""
    readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    assert "observatory.html?tab=audit&state=not_compared" in readme
    assert "observatory.html?module=Lib.Adelic.Reduction.FiniteVolume" in readme

    checked_files = [
        REPO_ROOT / "grh_atlas" / "keynote_builder.py",
        REPO_ROOT / "grh_atlas" / "site_builder.py",
        REPO_ROOT / "grh_atlas" / "audit.py",
        REPO_ROOT / "README.md",
        REPO_ROOT / "docs" / "index.html",
        REPO_ROOT / "docs" / "observatory.html",
        REPO_ROOT / "docs" / "BLUEPRINT.md",
    ]
    for fp in checked_files:
        text = fp.read_text(encoding="utf-8")
        assert re.search(r"\bledger\b", text, re.I) is None, f"Residual 'ledger' term found in {fp.relative_to(REPO_ROOT)}"
        assert "23,009" not in text, f"Stale declaration count 23,009 found in {fp.relative_to(REPO_ROOT)}"

    banned_ai_terms = [
        r"\bseamlessly\b",
        r"\bparadigm\b",
        r"\bbroadcast-ready\b",
        r"\bdinner[- ]table\b",
        r"\bstumped humanity\b",
        r"\bchilling historic\b",
        r"范式",
        r"里程碑",
        r"掀翻棋盘",
        r"今晚餐桌上",
        r"认知底牌",
    ]
    for fp in (REPO_ROOT / "README.md", REPO_ROOT / "docs" / "index.html", REPO_ROOT / "docs" / "observatory.html", REPO_ROOT / "docs" / "BLUEPRINT.md"):
        text = fp.read_text(encoding="utf-8")
        for pat in banned_ai_terms:
            assert re.search(pat, text, re.I) is None, f"AI-ism pattern {pat} found in {fp.relative_to(REPO_ROOT)}"


def test_readme_upstream_anchor_and_architecture_sync():
    readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    assert "https://github.com/lsernau/grh-lean" in readme
    assert "Riemann Hypothesis" in readme
    assert "Levent Alpöge" in readme
    pkg_modules = sorted(
        p.name for p in (REPO_ROOT / "grh_atlas").glob("*.py") if not p.name.startswith("__")
    )
    assert len(pkg_modules) >= 8
    for mod in pkg_modules:
        assert mod in readme, f"README.md Architecture tree is missing module {mod}"


def test_ambient_wav_synthesis(tmp_path: Path):
    from grh_atlas.video_renderer import synthesize_ambient_wav

    wav = tmp_path / "pad.wav"
    synthesize_ambient_wav(wav, duration_sec=0.5)
    assert wav.is_file() and wav.stat().st_size > 40_000
    assert wav.read_bytes()[:4] == b"RIFF"


def test_og_preview_asset_present():
    og_png = REPO_ROOT / "docs" / "og-preview.png"
    assert og_png.is_file(), "docs/og-preview.png must exist for OpenGraph social previews"
    header = og_png.read_bytes()[:8]
    assert header == b"\x89PNG\r\n\x1a\n", "docs/og-preview.png must be a valid PNG image"
    assert og_png.stat().st_size > 10_000


def test_published_video_asset_present():
    for fname in ("grh-atlas-cinema-1080p.mp4", "grh-atlas-cinema-zh-1080p.mp4"):
        mp4 = REPO_ROOT / "docs" / "media" / fname
        assert mp4.is_file(), f"docs/media/{fname} must exist for GitHub Pages download"
        header = mp4.read_bytes()[4:8]
        assert header == b"ftyp", f"Published video {fname} must be a valid ISO MP4 container"
        assert mp4.stat().st_size > 500_000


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
                if fp.is_file() and fp.suffix in (".py", ".html", ".md", ".yml", ".yaml", ".json", ".js", ".txt", ".xml"):
                    scan_paths.append(fp)

    hits: list[str] = []
    for fp in scan_paths:
        text = fp.read_text(encoding="utf-8", errors="ignore")
        for pat in forbidden:
            if pat.search(text):
                hits.append(f"{fp.relative_to(REPO_ROOT)} matched {pat.pattern}")

    assert hits == [], f"Public hygiene violations detected: {hits}"
