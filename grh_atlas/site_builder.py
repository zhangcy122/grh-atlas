"""Static site & JSON compiler for GRH Atlas (`docs/index.html`, `docs/data/atlas.json`, `docs/data/atlas.js`)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from grh_atlas.audit import build_proof_spine, generate_blueprint_markdown, parse_references_md
from grh_atlas.collapse import CollapseAnalyzer
from grh_atlas.edition_diff import compare_editions
from grh_atlas.indexer import index_lean_repo
from grh_atlas.keynote_builder import render_keynote_html


def build_atlas_payload(grh_lean_root: Path) -> tuple[dict[str, Any], str]:
    """Build the complete JSON payload and Markdown blueprint from a local `grh-lean` checkout."""
    grh_lean_root = Path(grh_lean_root).resolve()
    grh_src = grh_lean_root / "grh" / "src"
    indexed = index_lean_repo(grh_src, root_module="Main")

    modules = indexed["modules"]
    mod_ids = sorted(modules.keys())
    id_to_idx = {m: i for i, m in enumerate(mod_ids)}

    analyzer = CollapseAnalyzer(mod_ids, indexed["edges"], root_module="Main")
    impacts = analyzer.compute_all_impacts()
    bottlenecks_new = analyzer.rank_bottlenecks(modules, prefix="New.", top_k=20)
    bottlenecks_lib = analyzer.rank_bottlenecks(modules, prefix="Lib.", top_k=15)

    refs = parse_references_md(grh_lean_root / "grh" / "REFERENCES.md")
    ed_diff = compare_editions(grh_lean_root)
    spine = build_proof_spine(grh_src, indexed, impacts)

    compact_nodes: list[dict[str, Any]] = []
    for mod_id in mod_ids:
        n = modules[mod_id]
        imp = impacts[mod_id]
        # Keep top declarations (theorems first, then defs/structures/lemmas) up to 8 per file
        prio = {"theorem": 0, "structure": 1, "class": 2, "def": 3, "inductive": 4, "abbrev": 5, "lemma": 6}
        sorted_decls = sorted(n.decls, key=lambda d: (prio.get(d.kind, 9), d.line))[:8]
        compact_nodes.append(
            {
                "id": n.id,
                "path": n.rel_path,
                "domain": n.domain,
                "group": n.top_group,
                "title": n.title,
                "layer": n.layer,
                "lines": n.lines,
                "nonblank": n.nonblank_lines,
                "decls": len(n.decls),
                "theorems": n.decl_counts.get("theorem", 0),
                "lemmas": n.decl_counts.get("lemma", 0),
                "defs": n.decl_counts.get("def", 0),
                "in_deg": n.in_degree,
                "out_deg": n.out_degree,
                "collapse": imp["collapse_count"],
                "collapse_pct": imp["collapse_pct"],
                "dist_main": imp["distance_to_main"],
                "top_decls": [{"k": d.kind, "n": d.name, "l": d.line} for d in sorted_decls],
            }
        )

    compact_edges = [[id_to_idx[u], id_to_idx[v]] for u, v in indexed["edges"] if u in id_to_idx and v in id_to_idx]

    # Precompute domain summary list
    domain_list = [
        {"domain": dom, **stats} for dom, stats in indexed["domains"].items()
    ]

    payload: dict[str, Any] = {
        "meta": indexed["meta"],
        "domains": domain_list,
        "nodes": compact_nodes,
        "edges": compact_edges,
        "spine": spine,
        "bottlenecks": {
            "new": bottlenecks_new,
            "lib": bottlenecks_lib,
        },
        "audit": refs,
        "editions": ed_diff,
    }

    blueprint_md = generate_blueprint_markdown(indexed, spine, refs, bottlenecks_new, ed_diff)
    return payload, blueprint_md


def render_robots_txt(base_url: str = "https://zhangcy122.github.io/grh-atlas") -> str:
    """Return a deterministic robots.txt pointing crawlers to sitemap.xml."""
    clean_base = base_url.rstrip("/")
    return (
        "User-agent: *\n"
        "Allow: /\n"
        f"Sitemap: {clean_base}/sitemap.xml\n"
    )


def render_sitemap_xml(base_url: str = "https://zhangcy122.github.io/grh-atlas") -> str:
    """Return a standard XML sitemap indexing the Keynote, Observatory, and Blueprint."""
    clean_base = base_url.rstrip("/")
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        "  <url>\n"
        f"    <loc>{clean_base}/</loc>\n"
        "    <priority>1.0</priority>\n"
        "  </url>\n"
        "  <url>\n"
        f"    <loc>{clean_base}/observatory.html</loc>\n"
        "    <priority>0.9</priority>\n"
        "  </url>\n"
        "  <url>\n"
        f"    <loc>{clean_base}/BLUEPRINT.md</loc>\n"
        "    <priority>0.7</priority>\n"
        "  </url>\n"
        "</urlset>\n"
    )


def compile_static_site(grh_lean_root: Path, out_dir: Path) -> dict[str, Any]:
    """Write `docs/index.html`, `docs/observatory.html`, `robots.txt`, `sitemap.xml`, `atlas.json`, `atlas.js`, and `BLUEPRINT.md`."""
    out_dir = Path(out_dir).resolve()
    data_dir = out_dir / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    payload, blueprint_md = build_atlas_payload(grh_lean_root)

    json_str = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    (data_dir / "atlas.json").write_text(json_str, encoding="utf-8")
    (data_dir / "atlas.js").write_text(f"window.GRH_ATLAS_DATA = {json_str};\n", encoding="utf-8")
    (out_dir / "BLUEPRINT.md").write_text(blueprint_md, encoding="utf-8")
    (out_dir / "index.html").write_text(render_keynote_html(), encoding="utf-8")
    (out_dir / "observatory.html").write_text(render_observatory_html(), encoding="utf-8")
    (out_dir / "robots.txt").write_text(render_robots_txt(), encoding="utf-8")
    (out_dir / "sitemap.xml").write_text(render_sitemap_xml(), encoding="utf-8")

    return {
        "out_dir": str(out_dir),
        "nodes": len(payload["nodes"]),
        "edges": len(payload["edges"]),
        "atlas_json_bytes": (data_dir / "atlas.json").stat().st_size,
        "blueprint_bytes": (out_dir / "BLUEPRINT.md").stat().st_size,
        "index_html_bytes": (out_dir / "index.html").stat().st_size,
        "observatory_html_bytes": (out_dir / "observatory.html").stat().st_size,
        "robots_txt_bytes": (out_dir / "robots.txt").stat().st_size,
        "sitemap_xml_bytes": (out_dir / "sitemap.xml").stat().st_size,
    }


def render_observatory_html() -> str:
    """Return the self-contained, responsive interactive observatory HTML (`docs/observatory.html`)."""
    return """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
  <title>GRH Atlas Observatory — 53-Layer Lean 4 Riemann Hypothesis Proof Explorer (lsernau/grh-lean)</title>
  <meta name="description" content="Explore all 803 Lean 4 modules, 23,009+ formal declarations, and 53 dependency layers of the Riemann Hypothesis &amp; Generalized Riemann Hypothesis proof (lsernau/grh-lean), with live collapse simulation and audit blueprint." />
  <link rel="canonical" href="https://zhangcy122.github.io/grh-atlas/observatory.html" />
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%23050811'/%3E%3Ccircle cx='32' cy='32' r='22' fill='none' stroke='%2338bdf8' stroke-width='2.5' opacity='0.5'/%3E%3Cpath d='M32 10l4.5 17.5L54 32l-17.5 4.5L32 54l-4.5-17.5L10 32l17.5-4.5z' fill='%23f5c451'/%3E%3C/svg%3E" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="https://zhangcy122.github.io/grh-atlas/observatory.html" />
  <meta property="og:title" content="GRH Atlas Observatory — 53-Layer Lean 4 Riemann Hypothesis Proof Explorer (lsernau/grh-lean)" />
  <meta property="og:description" content="Click any module across 803 Lean 4 files and 23,009+ declarations to simulate live domino collapse up to Main.lean, inspect the 38-line TCB, and audit 228 literature citations." />
  <meta property="og:image" content="https://zhangcy122.github.io/grh-atlas/og-preview.png" />
  <meta property="og:image:width" content="1280" />
  <meta property="og:image:height" content="640" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="GRH Atlas Observatory — Lean 4 Riemann Hypothesis Proof Explorer (lsernau/grh-lean)" />
  <meta name="twitter:description" content="Interactive 803-module dependency constellation, live domino collapse simulator, and source-pinned audit blueprint for the 477k-line Lean 4 proof of GRH." />
  <meta name="twitter:image" content="https://zhangcy122.github.io/grh-atlas/og-preview.png" />
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "WebApplication",
    "name": "GRH Atlas Deep Observatory",
    "url": "https://zhangcy122.github.io/grh-atlas/observatory.html",
    "applicationCategory": "EducationalApplication",
    "operatingSystem": "Any",
    "description": "Interactive 53-layer Lean 4 dependency constellation, live reverse-BFS collapse simulator, 38-line TCB viewer, and 228-citation audit index for the 477k-line Riemann Hypothesis & GRH proof (lsernau/grh-lean).",
    "codeRepository": "https://github.com/zhangcy122/grh-atlas",
    "isBasedOn": "https://github.com/lsernau/grh-lean",
    "about": [
      "Riemann Hypothesis",
      "Generalized Riemann Hypothesis",
      "Lean 4",
      "Formal Verification"
    ]
  }
  </script>
  <style>
    :root {
      --bg-0: #050811;
      --bg-1: #0b1020;
      --bg-2: #121a30;
      --bg-3: #192340;
      --border: rgba(148, 163, 184, 0.16);
      --border-hi: rgba(56, 189, 248, 0.45);
      --text-0: #f8fafc;
      --text-1: #cbd5e1;
      --text-2: #94a3b8;
      --gold: #f5c451;
      --cyan: #38bdf8;
      --indigo: #818cf8;
      --emerald: #34d399;
      --crimson: #f43f5e;
      --amber: #fb923c;
      --mono: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Monaco, Consolas, monospace;
      --sans: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", Roboto, sans-serif;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    html, body {
      background: radial-gradient(circle at 20% 0%, #0f1b38 0%, var(--bg-0) 55%);
      color: var(--text-0);
      font-family: var(--sans);
      min-height: 100vh;
      line-height: 1.55;
      -webkit-font-smoothing: antialiased;
    }
    a { color: var(--cyan); text-decoration: none; }
    a:hover { text-decoration: underline; }
    .container { max-width: 1440px; margin: 0 auto; padding: 20px 24px 64px; }

    /* Header */
    .hero {
      display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end;
      gap: 20px; padding: 20px 0 24px; border-bottom: 1px solid var(--border);
    }
    .brand-eyebrow {
      font-family: var(--mono); font-size: 11px; letter-spacing: 0.16em; text-transform: uppercase;
      color: var(--gold); display: inline-flex; align-items: center; gap: 8px;
    }
    .brand-dot {
      width: 8px; height: 8px; border-radius: 50%; background: var(--gold);
      box-shadow: 0 0 12px var(--gold);
    }
    h1 {
      font-size: clamp(26px, 3.6vw, 40px); font-weight: 800; letter-spacing: -0.03em;
      margin-top: 6px; background: linear-gradient(110deg, #fff 10%, #bae6fd 55%, #f5c451 100%);
      -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    }
    .subtitle { color: var(--text-2); font-size: 14.5px; max-width: 720px; margin-top: 6px; }
    .hero-actions { display: flex; gap: 10px; flex-wrap: wrap; }
    .btn {
      display: inline-flex; align-items: center; gap: 7px; padding: 9px 14px;
      border-radius: 9px; font-size: 13px; font-weight: 600; cursor: pointer;
      border: 1px solid var(--border); background: var(--bg-2); color: var(--text-0);
      transition: all 0.16s ease;
    }
    .btn:hover { border-color: var(--border-hi); background: var(--bg-3); text-decoration: none; }
    .btn-primary {
      background: linear-gradient(135deg, rgba(56,189,248,0.22), rgba(129,140,248,0.22));
      border-color: rgba(56,189,248,0.5); color: #e0f2fe;
    }
    .btn-danger {
      background: rgba(244,63,94,0.14); border-color: rgba(244,63,94,0.45); color: #fecdd3;
    }
    .btn-danger:hover { background: rgba(244,63,94,0.26); }

    /* KPI Ribbon */
    .kpi-grid {
      display: grid; grid-template-columns: repeat(auto-fit, minmax(185px, 1fr));
      gap: 12px; margin: 20px 0 22px;
    }
    .kpi {
      background: rgba(15, 22, 42, 0.78); backdrop-filter: blur(10px);
      border: 1px solid var(--border); border-radius: 12px; padding: 14px 16px;
    }
    .kpi-label { font-size: 11px; text-transform: uppercase; letter-spacing: 0.08em; color: var(--text-2); font-family: var(--mono); }
    .kpi-val { font-size: 24px; font-weight: 800; margin-top: 4px; letter-spacing: -0.02em; }
    .kpi-sub { font-size: 12px; color: var(--text-2); margin-top: 2px; }
    .c-gold { color: var(--gold); }
    .c-cyan { color: var(--cyan); }
    .c-indigo { color: var(--indigo); }
    .c-emerald { color: var(--emerald); }
    .c-crimson { color: var(--crimson); }

    /* Tabs */
    .tabs {
      display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 18px;
      border-bottom: 1px solid var(--border); padding-bottom: 12px;
    }
    .tab-btn {
      padding: 9px 16px; border-radius: 9px; font-size: 13.5px; font-weight: 600;
      background: transparent; color: var(--text-2); border: 1px solid transparent;
      cursor: pointer; transition: all 0.15s ease;
    }
    .tab-btn:hover { color: var(--text-0); background: rgba(255,255,255,0.04); }
    .tab-btn.active {
      color: var(--text-0); background: var(--bg-2); border-color: var(--border-hi);
      box-shadow: 0 0 18px rgba(56, 189, 248, 0.14);
    }
    .panel { display: none; }
    .panel.active { display: block; }

    /* Constellation Workspace */
    .constellation-layout {
      display: grid; grid-template-columns: minmax(0, 1fr) 390px; gap: 16px;
      align-items: start;
    }
    .constellation-layout > *, .two-col > * { min-width: 0; }
    @media (max-width: 1080px) {
      .constellation-layout { grid-template-columns: 1fr; }
    }
    .card {
      background: rgba(11, 16, 32, 0.86); border: 1px solid var(--border);
      border-radius: 14px; padding: 16px; backdrop-filter: blur(12px); min-width: 0;
    }
    .toolbar {
      display: flex; flex-wrap: wrap; gap: 8px; align-items: center; margin-bottom: 12px;
    }
    .input, .select {
      background: var(--bg-0); color: var(--text-0); border: 1px solid var(--border);
      border-radius: 8px; padding: 8px 11px; font-size: 13px; outline: none;
    }
    .input:focus, .select:focus { border-color: var(--cyan); }
    .input { flex: 1; min-width: 180px; }
    .preset-bar { display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 12px; align-items: center; }
    .preset-label { font-size: 11px; font-family: var(--mono); color: var(--text-2); margin-right: 4px; }
    .chip {
      font-size: 11.5px; font-family: var(--mono); padding: 4px 9px; border-radius: 999px;
      border: 1px solid var(--border); background: var(--bg-2); color: var(--text-1);
      cursor: pointer; transition: all 0.15s;
    }
    .chip:hover { border-color: var(--crimson); color: #fff; background: rgba(244,63,94,0.2); }
    .chip-reset:hover { border-color: var(--cyan); background: rgba(56,189,248,0.2); }
    .chip.active { border-color: var(--cyan); background: rgba(56,189,248,0.22); color: #fff; }
    .insp-actions { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 10px; }
    .neighbor-chips { display: flex; flex-wrap: wrap; gap: 5px; max-height: 132px; overflow-y: auto; }
    .neighbor-chip { font-size: 11px; padding: 3px 8px; }
    .cit-card {
      background: var(--bg-0); border: 1px solid var(--border); border-radius: 8px;
      padding: 7px 9px; font-size: 11.5px; display: flex; flex-direction: column; gap: 5px;
    }
    .cit-chip-group { display: inline-flex; align-items: center; gap: 3px; margin: 2px 6px 2px 0; }
    .cit-src-link {
      font-family: var(--mono); font-size: 11px; padding: 3px 6px; border-radius: 6px;
      border: 1px solid var(--border); background: var(--bg-0); color: var(--cyan);
      text-decoration: none; line-height: 1.2;
    }
    .cit-src-link:hover { border-color: var(--border-hi); background: rgba(56,189,248,0.16); text-decoration: none; }
    .quick-chips { display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 10px; align-items: center; }

    .canvas-wrap {
      position: relative; width: 100%; height: 610px; border-radius: 10px;
      background: radial-gradient(ellipse at 50% 10%, #0d1630 0%, #050811 75%);
      border: 1px solid var(--border); overflow: hidden;
    }
    canvas#constellation { width: 100%; height: 100%; display: block; cursor: crosshair; }
    .canvas-legend {
      position: absolute; bottom: 10px; left: 12px; right: 12px;
      display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center;
      pointer-events: none; font-size: 11px; font-family: var(--mono); color: var(--text-2);
      background: rgba(5, 8, 17, 0.72); padding: 6px 10px; border-radius: 8px;
      border: 1px solid rgba(148,163,184,0.12);
    }
    .legend-items { display: flex; gap: 12px; flex-wrap: wrap; }
    .dot { display: inline-block; width: 9px; height: 9px; border-radius: 50%; margin-right: 5px; vertical-align: -1px; }
    .tooltip {
      position: absolute; pointer-events: none; z-index: 20; display: none;
      background: rgba(7, 11, 24, 0.96); border: 1px solid var(--border-hi);
      border-radius: 9px; padding: 9px 12px; font-size: 12px; max-width: 310px;
      box-shadow: 0 12px 32px rgba(0,0,0,0.6);
    }
    .tooltip .t-id { font-family: var(--mono); font-weight: 700; color: var(--cyan); font-size: 12px; word-break: break-all; }
    .tooltip .t-meta { color: var(--text-2); margin-top: 4px; font-family: var(--mono); font-size: 11px; }

    /* Inspector */
    .inspector-title { font-family: var(--mono); font-size: 14px; font-weight: 700; word-break: break-all; color: var(--text-0); }
    .badge {
      display: inline-flex; align-items: center; gap: 5px; padding: 3px 8px; border-radius: 999px;
      font-family: var(--mono); font-size: 11px; font-weight: 700;
    }
    .badge-red { background: rgba(244,63,94,0.18); color: #fda4af; border: 1px solid rgba(244,63,94,0.45); }
    .badge-green { background: rgba(52,211,153,0.14); color: #6ee7b7; border: 1px solid rgba(52,211,153,0.4); }
    .badge-gold { background: rgba(245,196,81,0.14); color: #fde68a; border: 1px solid rgba(245,196,81,0.4); }
    .badge-cyan { background: rgba(56,189,248,0.14); color: #7dd3fc; border: 1px solid rgba(56,189,248,0.4); }
    .stat-row { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin: 12px 0; }
    .mini-stat { background: var(--bg-0); border: 1px solid var(--border); border-radius: 8px; padding: 8px 10px; }
    .mini-stat .k { font-size: 10px; color: var(--text-2); font-family: var(--mono); text-transform: uppercase; }
    .mini-stat .v { font-size: 16px; font-weight: 700; margin-top: 2px; }
    .sec-h {
      font-size: 11px; font-family: var(--mono); text-transform: uppercase; letter-spacing: 0.08em;
      color: var(--text-2); margin: 14px 0 8px;
    }
    .chain-list { display: flex; flex-direction: column; gap: 5px; max-height: 220px; overflow-y: auto; }
    .chain-step {
      font-family: var(--mono); font-size: 11.5px; padding: 6px 9px; border-radius: 7px;
      background: rgba(244,63,94,0.08); border: 1px solid rgba(244,63,94,0.22);
      display: flex; justify-content: space-between; align-items: center; cursor: pointer;
    }
    .chain-step:hover { background: rgba(244,63,94,0.18); }
    .decl-list { display: flex; flex-direction: column; gap: 5px; max-height: 190px; overflow-y: auto; }
    .decl-item {
      font-family: var(--mono); font-size: 11.5px; padding: 6px 9px; border-radius: 7px;
      background: var(--bg-0); border: 1px solid var(--border); color: inherit;
      display: flex; justify-content: space-between; gap: 8px; text-decoration: none;
      transition: border-color 0.15s, background 0.15s;
    }
    a.decl-item:hover { border-color: var(--border-hi); background: rgba(56,189,248,0.08); text-decoration: none; }
    .decl-kind { color: var(--gold); flex-shrink: 0; }
    .decl-name { color: var(--text-0); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
    .decl-line { color: var(--text-2); flex-shrink: 0; }

    /* Spine & Scale Lab */
    .spine-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 280px), 1fr)); gap: 14px; }
    .spine-card {
      background: rgba(11,16,32,0.88); border: 1px solid var(--border); border-radius: 13px;
      padding: 16px; display: flex; flex-direction: column; justify-content: space-between; gap: 10px;
      min-width: 0; overflow-wrap: anywhere; word-break: break-word;
    }
    .spine-card > div { min-width: 0; max-width: 100%; }
    .spine-card span, .spine-card code { overflow-wrap: anywhere; word-break: break-word; }
    .formula-box {
      font-family: var(--mono); font-size: 12px; color: #bae6fd; background: #050914;
      border: 1px solid rgba(56,189,248,0.22); border-radius: 8px; padding: 9px 11px;
      overflow-x: auto;
    }
    .scale-lab {
      margin-top: 20px; background: linear-gradient(145deg, rgba(15,23,46,0.92), rgba(9,13,26,0.95));
      border: 1px solid var(--border-hi); border-radius: 14px; padding: 20px;
    }
    .sliders { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 220px), 1fr)); gap: 16px; margin: 14px 0; }
    .slider-box label { display: flex; justify-content: space-between; font-size: 12.5px; font-family: var(--mono); margin-bottom: 6px; color: var(--text-1); }
    input[type="range"] { width: 100%; accent-color: var(--cyan); cursor: pointer; }
    .verdict-banner {
      padding: 13px 16px; border-radius: 10px; font-family: var(--mono); font-size: 13px;
      display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px;
    }

    /* Tables & Audit */
    .two-col { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
    @media (max-width: 960px) { .two-col { grid-template-columns: 1fr; } }
    pre.code-block {
      background: #040710; border: 1px solid var(--border); border-radius: 10px;
      padding: 12px; font-family: var(--mono); font-size: 11.5px; color: #e2e8f0;
      overflow-x: auto; max-height: 310px; line-height: 1.5;
    }
    .table-wrap { overflow-x: auto; border: 1px solid var(--border); border-radius: 10px; max-height: 460px; }
    table { width: 100%; border-collapse: collapse; font-size: 12.5px; }
    th {
      position: sticky; top: 0; background: #0e162b; text-align: left; padding: 10px 12px;
      font-family: var(--mono); font-size: 11px; text-transform: uppercase; color: var(--text-2);
      border-bottom: 1px solid var(--border);
    }
    td { padding: 9px 12px; border-bottom: 1px solid rgba(148,163,184,0.08); vertical-align: top; }
    tr:hover td { background: rgba(56,189,248,0.05); }

    /* Bar charts for Edition Anatomy */
    .bar-row { margin-bottom: 12px; }
    .bar-head { display: flex; justify-content: space-between; font-size: 12.5px; font-family: var(--mono); margin-bottom: 4px; }
    .bar-track { height: 10px; background: var(--bg-0); border-radius: 999px; overflow: hidden; border: 1px solid var(--border); }
    .bar-fill { height: 100%; border-radius: 999px; }

    footer {
      margin-top: 40px; padding-top: 18px; border-top: 1px solid var(--border);
      display: flex; flex-wrap: wrap; justify-content: space-between; gap: 10px;
      font-size: 12px; color: var(--text-2); font-family: var(--mono);
    }
    @media (max-width: 640px) {
      html, body { overflow-x: hidden; }
      .container { padding: 14px 14px calc(48px + env(safe-area-inset-bottom)); overflow-x: hidden; }
      .hero { padding: 10px 0 16px; gap: 12px; }
      .subtitle { font-size: 13.5px; }
      .hero-actions { width: 100%; gap: 8px; }
      .hero-actions .btn { flex: 1 1 auto; justify-content: center; padding: 8px 10px; font-size: 12px; }
      .kpi-grid { grid-template-columns: repeat(2, 1fr); gap: 8px; margin: 14px 0 16px; }
      .kpi { padding: 10px 12px; }
      .kpi-val { font-size: 20px; }
      .kpi-sub { font-size: 11px; }
      .tabs { flex-wrap: nowrap; overflow-x: auto; -webkit-overflow-scrolling: touch; gap: 6px; padding-bottom: 8px; }
      .tab-btn { flex-shrink: 0; padding: 8px 12px; font-size: 12.5px; }
      .card { padding: 12px; }
      .toolbar { flex-direction: column; align-items: stretch; }
      .input, .select { width: 100%; min-width: 0; }
      .canvas-wrap { height: 380px; }
      .canvas-legend { font-size: 10px; padding: 5px 8px; gap: 6px; }
      .stat-row { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 6px; }
      .mini-stat { padding: 7px 6px; }
      .mini-stat .v { font-size: 14px; }
      .scale-lab { padding: 14px; }
      .verdict-banner { font-size: 12px; padding: 10px 12px; }
      th, td { padding: 7px 8px; font-size: 11.5px; }
    }
  </style>
</head>
<body>
  <div class="container">
    <header class="hero">
      <div>
        <div class="brand-eyebrow"><span class="brand-dot"></span> LEAN 4 FORMAL PROOF OBSERVATORY</div>
        <h1>GRH Atlas</h1>
        <p class="subtitle">
          Interactive 53-layer dependency observatory, live collapse simulator, and source-pinned human-review surface
          for the 477,124-line Lean 4 proof of the Riemann Hypothesis &amp; Generalized Riemann Hypothesis
          (<a href="https://github.com/lsernau/grh-lean" target="_blank" rel="noopener"><code>lsernau/grh-lean</code></a>).
        </p>
      </div>
      <div class="hero-actions">
        <a class="btn btn-primary" href="index.html">← Watch 10-Act Cinema Keynote</a>
        <a class="btn" href="BLUEPRINT.md" target="_blank" rel="noopener">Read Source-Pinned Blueprint</a>
        <a class="btn" href="https://github.com/zhangcy122/grh-atlas" target="_blank" rel="noopener">GitHub Repository</a>
      </div>
    </header>

    <section class="kpi-grid" id="kpi-grid"></section>

    <nav class="tabs" role="tablist">
      <button class="tab-btn active" data-tab="constellation">1. Constellation &amp; Collapse Simulator</button>
      <button class="tab-btn" data-tab="spine">2. 4-Layer Proof Spine &amp; Scale Lab</button>
      <button class="tab-btn" data-tab="audit">3. Human-Review Surface (TCB &amp; 228 Citations)</button>
      <button class="tab-btn" data-tab="editions">4. Edition Anatomy (4.23× Compression)</button>
    </nav>

    <!-- TAB 1: CONSTELLATION -->
    <section id="tab-constellation" class="panel active">
      <div class="constellation-layout">
        <div class="card">
          <div class="toolbar">
            <input id="search-input" class="input" type="text" placeholder="Search 803 Lean modules or theorems (e.g. MainInequality, Seesaw, Rows, Landau)..." />
            <select id="domain-filter" class="select">
              <option value="ALL">All Domains (803)</option>
            </select>
            <button id="btn-clear-collapse" class="btn">Reset View</button>
          </div>
          <div class="preset-bar">
            <span class="preset-label">SHOCKWAVE PRESETS:</span>
            <button class="chip" data-preset="New.Reduction.MainInequality">star_inequality</button>
            <button class="chip" data-preset="New.UpperBound.Objects.Rows">UpperBound.Rows</button>
            <button class="chip" data-preset="New.Spanning.SecondMoment.SpanningTheorem">Theorem B (Spanning)</button>
            <button class="chip" data-preset="New.Determinant.Twist.LongForms">Theorem C (LongForms)</button>
            <button class="chip" data-preset="New.Reduction.Zeros.Criterion">Landau Criterion</button>
            <button class="chip" data-preset="Lib.Base">Lib.Base (Core)</button>
          </div>
          <div class="canvas-wrap" id="canvas-wrap">
            <canvas id="constellation"></canvas>
            <div class="tooltip" id="tooltip"></div>
            <div class="canvas-legend">
              <div class="legend-items">
                <span><span class="dot" style="background:var(--gold)"></span>Root / Main (Layer 0)</span>
                <span><span class="dot" style="background:var(--cyan)"></span>New/* Proof (306)</span>
                <span><span class="dot" style="background:var(--indigo)"></span>Lib/* Background (495)</span>
                <span><span class="dot" style="background:var(--crimson)"></span>Collapsed Cascade</span>
              </div>
              <span>Click any star to simulate removal &amp; wave collapse → Main.lean</span>
            </div>
          </div>
        </div>

        <aside class="card" id="inspector">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:8px;">
            <span class="badge badge-cyan" id="insp-domain">SELECT A MODULE</span>
            <span class="badge badge-gold" id="insp-layer">LAYER —</span>
          </div>
          <div class="inspector-title" id="insp-title">Click any node in the 53-layer constellation</div>
          <p id="insp-subtitle" style="font-size:12.5px;color:var(--text-2);margin-top:4px;">
            Runs exact reverse-BFS on the 803-module import DAG to trace every downstream theorem broken if this file is removed.
          </p>

          <div class="insp-actions">
            <a id="insp-source-link" class="btn btn-primary" style="padding:5px 10px;font-size:11.5px;" href="https://github.com/lsernau/grh-lean/tree/main/grh/src" target="_blank" rel="noopener">View Lean Source ↗</a>
            <button type="button" id="btn-copy-permalink" class="btn" style="padding:5px 10px;font-size:11.5px;">Copy Permalink</button>
          </div>

          <div id="insp-status-box" style="margin-top:12px;"></div>

          <div class="stat-row">
            <div class="mini-stat"><div class="k">Lines</div><div class="v" id="insp-lines">—</div></div>
            <div class="mini-stat"><div class="k">Decls</div><div class="v" id="insp-decls">—</div></div>
            <div class="mini-stat"><div class="k">Collapse</div><div class="v c-crimson" id="insp-collapse">—</div></div>
          </div>

          <div class="sec-h">Shortest Collapse Path → Main.lean</div>
          <div class="chain-list" id="insp-chain"></div>

          <div class="sec-h">Key Formal Declarations (Source-Pinned)</div>
          <div class="decl-list" id="insp-decls-list"></div>

          <div class="sec-h" id="insp-imports-h">Direct Imports (Upstream)</div>
          <div class="neighbor-chips" id="insp-imports"></div>

          <div class="sec-h" id="insp-dependents-h">Direct Dependents (Downstream)</div>
          <div class="neighbor-chips" id="insp-dependents"></div>

          <div class="sec-h" id="insp-citations-h">REFERENCES.md Citations</div>
          <div class="decl-list" id="insp-citations"></div>
        </aside>
      </div>
    </section>

    <!-- TAB 2: SPINE & SCALE LAB -->
    <section id="tab-spine" class="panel">
      <div class="spine-grid" id="spine-grid"></div>

      <div class="scale-lab">
        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:10px;">
          <div>
            <span class="badge badge-gold">INTERACTIVE COUNTERFACTUAL SCALE LAB</span>
            <h2 style="font-size:20px;margin-top:6px;">Why <code>star_inequality</code> Needs Chain Length m ≈ √x and Spanning Density n/d ≥ 1/2</h2>
            <p style="font-size:13px;color:var(--text-2);margin-top:3px;">
              Adjust the theta-lift chain exponent α (where m = x<sup>α</sup>), spanning ratio n/d (Theorem B), and ε to watch the one-sided prime remainder exponent γ<sub>eff</sub> cross or fail the critical -1/2 + 7ε barrier.
            </p>
          </div>
          <button class="btn btn-primary" id="btn-reset-lab">Restore Proof Parameters</button>
        </div>

        <div class="sliders">
          <div class="slider-box">
            <label><span>Chain exponent α (m ≈ x<sup>α</sup>)</span><strong id="val-alpha" class="c-cyan">0.50</strong></label>
            <input type="range" id="sl-alpha" min="0.00" max="0.60" step="0.01" value="0.50" />
          </div>
          <div class="slider-box">
            <label><span>Theorem B Spanning Ratio (n / d)</span><strong id="val-span" class="c-cyan">0.99</strong></label>
            <input type="range" id="sl-span" min="0.01" max="1.00" step="0.01" value="0.99" />
          </div>
          <div class="slider-box">
            <label><span>Scale ε (0 &lt; ε &lt; 1/100)</span><strong id="val-eps" class="c-cyan">0.005</strong></label>
            <input type="range" id="sl-eps" min="0.001" max="0.009" step="0.001" value="0.005" />
          </div>
        </div>

        <div id="lab-verdict" class="verdict-banner"></div>
      </div>
    </section>

    <!-- TAB 3: HUMAN-REVIEW SURFACE -->
    <section id="tab-audit" class="panel">
      <div class="two-col" style="margin-bottom:18px;">
        <div class="card">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;gap:8px;">
            <h3 style="font-size:15px;">Trusted Computing Base — <a href="https://github.com/lsernau/grh-lean/blob/main/grh/src/Statements.lean" target="_blank" rel="noopener"><code>Statements.lean</code> ↗</a> (16 lines)</h3>
            <span class="badge badge-green">Imports ONLY Mathlib</span>
          </div>
          <pre class="code-block" id="tcb-statements"></pre>
        </div>
        <div class="card">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;gap:8px;">
            <h3 style="font-size:15px;">Top-Level Exports — <a href="https://github.com/lsernau/grh-lean/blob/main/grh/src/Main.lean" target="_blank" rel="noopener"><code>Main.lean</code> ↗</a> (22 lines)</h3>
            <span class="badge badge-gold">3 Standard Axioms Only</span>
          </div>
          <pre class="code-block" id="tcb-main"></pre>
        </div>
      </div>

      <div class="card" style="margin-bottom:18px;">
        <h3 style="font-size:15px;margin-bottom:10px;">Top 20 Load-Bearing Hubs in <code>New/*</code> (Priority Human-Audit Targets)</h3>
        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th>#</th><th>Module</th><th>Domain</th><th>Layer</th><th>Lines</th><th>In-Deg</th><th>Collapse Impact</th><th>Action</th>
              </tr>
            </thead>
            <tbody id="hubs-tbody"></tbody>
          </table>
        </div>
      </div>

      <div class="card">
        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:10px;margin-bottom:10px;">
          <div>
            <h3 style="font-size:15px;">Literature Citation Audit Index (<code>REFERENCES.md</code>)</h3>
            <p id="audit-summary-line" style="font-size:12.5px;color:var(--text-2);margin-top:2px;"></p>
          </div>
          <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center;">
            <input id="cit-search" class="input" style="min-width:200px;" type="text" placeholder="Filter citation or Lean module..." />
            <select id="cit-state" class="select">
              <option value="ALL">All States</option>
              <option value="not compared, no place given">Not Compared</option>
              <option value="work found, no place given">Work Found, No Place</option>
              <option value="place confirmed at second hand">Second-Hand Confirmed</option>
              <option value="compared, place confirmed">Confirmed (Exact Place)</option>
            </select>
            <select id="cit-sort" class="select">
              <option value="impact">Sort: Max Collapse Impact ↓</option>
              <option value="default">Sort: REFERENCES.md Order</option>
            </select>
            <button type="button" id="btn-copy-audit-permalink" class="btn" style="padding:7px 11px;font-size:12px;">Copy Permalink</button>
          </div>
        </div>
        <div class="quick-chips" id="cit-quick-filters"></div>
        <div class="table-wrap">
          <table>
            <thead>
              <tr><th>Citation</th><th>Verification State</th><th>Max Collapse Impact</th><th>Referenced Lean Modules</th></tr>
            </thead>
            <tbody id="cit-tbody"></tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- TAB 4: EDITION ANATOMY -->
    <section id="tab-editions" class="panel">
      <div class="two-col">
        <div class="card">
          <h3 style="font-size:16px;margin-bottom:6px;">Readable vs. Compact Edition Compression</h3>
          <p style="font-size:13px;color:var(--text-2);margin-bottom:16px;">
            Both editions prove the exact same five theorems with zero <code>sorry</code> and only standard axioms, yet <code>grh-compact</code> compresses the proof by <strong id="ed-ratio-text" class="c-gold">4.23×</strong>.
          </p>
          <div id="ed-group-bars"></div>
        </div>
        <div class="card">
          <h3 style="font-size:16px;margin-bottom:6px;">Domain Size Distribution (<code>grh/src</code> Top 14 Domains)</h3>
          <p style="font-size:13px;color:var(--text-2);margin-bottom:16px;">
            <code>New/Spanning</code> (Theorem B second-moment method) is the single largest proof folder, while <code>Lib/*</code> provides 495 background files with <strong>0 reverse imports</strong> into <code>New/*</code>.
          </p>
          <div id="domain-bars"></div>
        </div>
      </div>
    </section>

    <footer>
      <span>GRH Atlas · Static Lean 4 Dependency Observatory (Zero-Backend)</span>
      <span id="footer-stats"></span>
    </footer>
  </div>

  <!-- Local file:// fallback + HTTP fetch support -->
  <script src="data/atlas.js"></script>
  <script>
  (async function() {
    let DATA = window.GRH_ATLAS_DATA;
    if (!DATA) {
      const res = await fetch('data/atlas.json');
      DATA = await res.json();
    }

    const { meta, domains, nodes, edges, spine, bottlenecks, audit, editions } = DATA;
    const UPSTREAM_SRC_BASE = 'https://github.com/lsernau/grh-lean/blob/main/grh/src/';
    const VALID_TABS = new Set(['constellation', 'spine', 'audit', 'editions']);
    const stateAliasMap = {
      not_compared: 'not compared, no place given',
      unchecked: 'not compared, no place given',
      confirmed: 'compared, place confirmed',
      work_found: 'work found, no place given',
      second_hand: 'place confirmed at second hand',
    };
    const stateToAlias = {
      'not compared, no place given': 'not_compared',
      'compared, place confirmed': 'confirmed',
      'work found, no place given': 'work_found',
      'place confirmed at second hand': 'second_hand',
    };

    function escHtml(s) {
      return String(s ?? '')
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;')
        .replace(/'/g, '&#39;');
    }

    function refFileToModId(raw) {
      return String(raw || '').trim().replace(/\\.lean$/i, '').replace(/\\//g, '.');
    }

    const idToIdx = new Map();
    nodes.forEach((n, i) => idToIdx.set(n.id, i));

    // Build reverse adjacency list for instant client-side collapse simulation
    const revAdj = Array.from({ length: nodes.length }, () => []);
    const fwdAdj = Array.from({ length: nodes.length }, () => []);
    for (const [u, v] of edges) {
      fwdAdj[u].push(v);
      revAdj[v].push(u);
    }

    // Build O(1) reverse lookup map (moduleId -> REFERENCES.md entries) & max collapse impact per entry
    const modToCitations = new Map();
    function entryMaxCollapse(entry) {
      let maxC = 0;
      let maxPct = 0;
      for (const rawFile of (entry.files || [])) {
        const modId = refFileToModId(rawFile);
        const idx = idToIdx.get(modId);
        if (idx !== undefined) {
          const n = nodes[idx];
          if (n.collapse > maxC) {
            maxC = n.collapse;
            maxPct = n.collapse_pct;
          }
        }
      }
      return { count: maxC, pct: maxPct };
    }
    (audit.entries || []).forEach((entry, origIdx) => {
      const mc = entryMaxCollapse(entry);
      entry._origIdx = origIdx;
      entry._maxCollapse = mc.count;
      entry._maxCollapsePct = mc.pct;
      const seen = new Set();
      for (const rawFile of (entry.files || [])) {
        const modId = refFileToModId(rawFile);
        if (idToIdx.has(modId) && !seen.has(modId)) {
          seen.add(modId);
          if (!modToCitations.has(modId)) modToCitations.set(modId, []);
          modToCitations.get(modId).push(entry);
        }
      }
    });

    function simulateCollapse(targetIdx) {
      const dist = new Int32Array(nodes.length).fill(-1);
      const parent = new Int32Array(nodes.length).fill(-1);
      const queue = [targetIdx];
      dist[targetIdx] = 0;
      let head = 0;
      let maxWave = 0;
      while (head < queue.length) {
        const curr = queue[head++];
        const d = dist[curr];
        if (d > maxWave) maxWave = d;
        for (const nxt of revAdj[curr]) {
          if (dist[nxt] === -1) {
            dist[nxt] = d + 1;
            parent[nxt] = curr;
            queue.push(nxt);
          }
        }
      }
      const mainIdx = idToIdx.get('Main');
      const breaksMain = mainIdx !== undefined && dist[mainIdx] !== -1;
      const path = [];
      if (breaksMain) {
        let cur = mainIdx;
        while (cur !== -1) {
          path.push(cur);
          cur = parent[cur];
        }
        path.reverse();
      }
      return { dist, count: queue.length, pct: ((100 * queue.length) / nodes.length).toFixed(2), maxWave, breaksMain, path };
    }

    // 1. Render KPIs
    const kpis = [
      { label: 'Lean 4 Modules', val: meta.total_files.toLocaleString(), sub: `${meta.reachable_files}/${meta.total_files} reachable from Main`, cls: 'c-cyan' },
      { label: 'Formal Declarations', val: meta.total_declarations.toLocaleString(), sub: `${(meta.declaration_breakdown.lemma||0).toLocaleString()} lemmas · ${(meta.declaration_breakdown.theorem||0).toLocaleString()} theorems`, cls: 'c-gold' },
      { label: 'DAG Depth', val: `${meta.max_depth} Layers`, sub: `${meta.total_edges.toLocaleString()} local import edges · acyclic`, cls: 'c-indigo' },
      { label: 'Trusted Base (TCB)', val: `${meta.tcb_lines} Lines`, sub: `${meta.tcb_amplification.toLocaleString()}× proof amplification`, cls: 'c-emerald' },
      { label: 'Integrity Check', val: `${meta.sorry_count} sorry`, sub: `${meta.custom_axiom_count} custom axioms · ${meta.lib_to_new_imports} Lib→New`, cls: 'c-emerald' },
      { label: 'Edition Compression', val: `${editions.compression_ratio}×`, sub: `${(editions.grh.total_lines/1000).toFixed(1)}k → ${(editions.compact.total_lines/1000).toFixed(1)}k LOC`, cls: 'c-gold' },
    ];
    document.getElementById('kpi-grid').innerHTML = kpis.map(k => `
      <div class="kpi">
        <div class="kpi-label">${k.label}</div>
        <div class="kpi-val ${k.cls}">${k.val}</div>
        <div class="kpi-sub">${k.sub}</div>
      </div>
    `).join('');
    document.getElementById('footer-stats').textContent =
      `Indexed ${meta.total_files} files · ${meta.total_lines.toLocaleString()} lines · ${meta.total_declarations.toLocaleString()} declarations`;

    // 2. Tab switching & URL deep-link synchronization
    let activeTab = 'constellation';
    let isBooting = true;
    const tabBtns = document.querySelectorAll('.tab-btn');
    const panels = document.querySelectorAll('.panel');

    function buildPermalinkUrl(mode = 'auto') {
      const url = new URL(window.location.href);
      const params = new URLSearchParams();
      const targetTab = mode === 'module' ? 'constellation' : (mode === 'audit' ? 'audit' : activeTab);
      if (targetTab !== 'constellation') params.set('tab', targetTab);
      if (targetTab === 'constellation' && selectedIdx >= 0 && nodes[selectedIdx]) {
        params.set('module', nodes[selectedIdx].id);
      }
      if (targetTab === 'audit') {
        const stVal = document.getElementById('cit-state')?.value || 'ALL';
        const qVal = (document.getElementById('cit-search')?.value || '').trim();
        if (stVal !== 'ALL') params.set('state', stateToAlias[stVal] || stVal);
        if (qVal) params.set('cit', qVal);
      }
      const qs = params.toString();
      url.search = qs ? `?${qs}` : '';
      return url.toString();
    }

    function syncUrlState() {
      if (isBooting) return;
      try {
        const nextUrl = buildPermalinkUrl('auto');
        window.history.replaceState(null, '', nextUrl);
      } catch (_) {
        // Ignore SecurityError when opened directly over file://
      }
    }

    function copyPermalink(btn, mode = 'auto') {
      const permalink = buildPermalinkUrl(mode);
      const origLabel = btn.dataset.origLabel || btn.textContent;
      btn.dataset.origLabel = origLabel;
      const done = () => {
        btn.textContent = 'Copied ✓';
        setTimeout(() => { btn.textContent = origLabel; }, 1600);
      };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(permalink).then(done).catch(() => {
          const ta = document.createElement('textarea');
          ta.value = permalink;
          document.body.appendChild(ta);
          ta.select();
          try { document.execCommand('copy'); } catch (_) {}
          ta.remove();
          done();
        });
      } else {
        const ta = document.createElement('textarea');
        ta.value = permalink;
        document.body.appendChild(ta);
        ta.select();
        try { document.execCommand('copy'); } catch (_) {}
        ta.remove();
        done();
      }
    }

    function switchTab(name, sync = true) {
      if (!VALID_TABS.has(name)) return;
      activeTab = name;
      tabBtns.forEach(b => b.classList.toggle('active', b.dataset.tab === name));
      panels.forEach(p => p.classList.toggle('active', p.id === 'tab-' + name));
      if (name === 'constellation') resizeAndDraw();
      if (sync) syncUrlState();
    }
    tabBtns.forEach(b => b.addEventListener('click', () => switchTab(b.dataset.tab)));

    // 3. Constellation Layout & Canvas Engine
    const domainSelect = document.getElementById('domain-filter');
    domains.forEach(d => {
      const opt = document.createElement('option');
      opt.value = d.domain;
      opt.textContent = `${d.domain} (${d.files} files)`;
      domainSelect.appendChild(opt);
    });

    // Deterministic horizontal ordering: Root center, New/* left-center, Lib/* right
    const domainOrder = [
      'Root',
      'New/Reduction', 'New/Derivatives', 'New/UpperBound', 'New/Spanning',
      'New/Determinant', 'New/OneLift', 'New/Congruences', 'New/Appendix',
      'Lib/Analytic', 'Lib/CM', 'Lib/Weil', 'Lib/SiegelWeil', 'Lib/DiscreteSeries',
      'Lib/Adelic', 'Lib/Shimura', 'Lib/GaloisRep', 'Lib/Cohomology',
      'Lib/PadicHodge', 'Lib/PadicComparison', 'Lib/ClassField', 'Lib/Cyclotomic',
      'Lib/GLn', 'Lib/LocalGL', 'Lib/General'
    ];
    const domRank = new Map(domainOrder.map((d, i) => [d, i]));

    // Group nodes by layer for crisp starry constellation coordinates (normalized 0..1)
    const byLayer = new Map();
    nodes.forEach((n, idx) => {
      if (!byLayer.has(n.layer)) byLayer.set(n.layer, []);
      byLayer.get(n.layer).push(idx);
    });
    const maxLayer = Math.max(1, meta.max_depth);
    const coords = new Float32Array(nodes.length * 2);
    for (const [layer, idxs] of byLayer.entries()) {
      idxs.sort((a, b) => {
        const ra = domRank.get(nodes[a].domain) ?? 99;
        const rb = domRank.get(nodes[b].domain) ?? 99;
        if (ra !== rb) return ra - rb;
        return nodes[a].id.localeCompare(nodes[b].id);
      });
      const count = idxs.length;
      const yNorm = 0.045 + (layer / maxLayer) * 0.89;
      idxs.forEach((idx, pos) => {
        const xNorm = count === 1 ? 0.5 : 0.05 + (pos / (count - 1)) * 0.90;
        // Subtle deterministic jitter to avoid rigid grid lines
        const jY = ((idx * 17) % 11 - 5) * 0.0014;
        coords[idx * 2] = xNorm;
        coords[idx * 2 + 1] = Math.min(0.95, Math.max(0.03, yNorm + jY));
      });
    }

    const canvas = document.getElementById('constellation');
    const wrap = document.getElementById('canvas-wrap');
    const ctx = canvas.getContext('2d');
    const tooltip = document.getElementById('tooltip');

    let selectedIdx = -1;
    let hoverIdx = -1;
    let activeCollapse = null;
    let animWave = 999;
    let animFrame = null;
    let searchQuery = '';
    let domainFilter = 'ALL';

    function nodeMatchesFilter(idx) {
      const n = nodes[idx];
      if (domainFilter !== 'ALL' && n.domain !== domainFilter) return false;
      if (searchQuery) {
        const q = searchQuery.toLowerCase();
        const hitId = n.id.toLowerCase().includes(q) || n.title.toLowerCase().includes(q);
        const hitDecl = n.top_decls.some(d => d.n.toLowerCase().includes(q));
        return hitId || hitDecl;
      }
      return true;
    }

    function resizeAndDraw() {
      const rect = wrap.getBoundingClientRect();
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      canvas.width = Math.max(1, Math.floor(rect.width * dpr));
      canvas.height = Math.max(1, Math.floor(rect.height * dpr));
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      draw(rect.width, rect.height);
    }

    function draw(W, H) {
      ctx.clearRect(0, 0, W, H);

      // Subtle layer guide lines (every 10 layers)
      ctx.strokeStyle = 'rgba(148, 163, 184, 0.07)';
      ctx.fillStyle = 'rgba(148, 163, 184, 0.35)';
      ctx.font = '10px ui-monospace, monospace';
      for (let L = 0; L <= maxLayer; L += 10) {
        const y = (0.045 + (L / maxLayer) * 0.89) * H;
        ctx.beginPath();
        ctx.moveTo(0, y);
        ctx.lineTo(W, y);
        ctx.stroke();
        ctx.fillText(`L${L}`, 8, y - 3);
      }

      // Draw background edges (subtle)
      ctx.lineWidth = 0.65;
      for (let i = 0; i < edges.length; i++) {
        const [u, v] = edges[i];
        const x1 = coords[u * 2] * W, y1 = coords[u * 2 + 1] * H;
        const x2 = coords[v * 2] * W, y2 = coords[v * 2 + 1] * H;
        if (activeCollapse) {
          const du = activeCollapse.dist[u], dv = activeCollapse.dist[v];
          if (du !== -1 && dv !== -1 && du <= animWave && dv <= animWave) {
            ctx.strokeStyle = 'rgba(244, 63, 94, 0.24)';
            ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
            continue;
          }
          ctx.strokeStyle = 'rgba(148, 163, 184, 0.025)';
        } else {
          ctx.strokeStyle = 'rgba(148, 163, 184, 0.055)';
        }
        ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
      }

      // Highlight shortest failure path to Main.lean in bright gold/crimson
      if (activeCollapse && activeCollapse.path.length > 1) {
        ctx.lineWidth = 2.4;
        ctx.strokeStyle = '#f5c451';
        ctx.beginPath();
        for (let i = 0; i < activeCollapse.path.length; i++) {
          const idx = activeCollapse.path[i];
          const x = coords[idx * 2] * W, y = coords[idx * 2 + 1] * H;
          if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
        }
        ctx.stroke();
      }

      // Draw nodes
      const hasFilter = searchQuery !== '' || domainFilter !== 'ALL';
      for (let i = 0; i < nodes.length; i++) {
        const n = nodes[i];
        const x = coords[i * 2] * W;
        const y = coords[i * 2 + 1] * H;
        const matched = nodeMatchesFilter(i);
        let r = Math.min(7.5, 2.2 + Math.sqrt(n.in_deg) * 1.15);
        if (n.id === 'Main' || n.id === 'Statements') r = 7.2;

        let color = n.group === 'Root' ? '#f5c451' : (n.group === 'New' ? '#38bdf8' : '#818cf8');
        let alpha = matched ? 0.9 : 0.12;

        if (activeCollapse) {
          const d = activeCollapse.dist[i];
          if (d !== -1 && d <= animWave) {
            color = i === selectedIdx ? '#ffffff' : (d === Math.floor(animWave) ? '#fb7185' : '#f43f5e');
            alpha = 0.98;
            if (i === selectedIdx) r = 8.5;
          } else {
            alpha = hasFilter && matched ? 0.45 : 0.12;
          }
        }
        if (i === hoverIdx) {
          r += 2.5;
          alpha = 1.0;
        }

        ctx.globalAlpha = alpha;
        ctx.fillStyle = color;
        ctx.beginPath();
        ctx.arc(x, y, r, 0, Math.PI * 2);
        ctx.fill();

        if (i === selectedIdx || n.id === 'Main') {
          ctx.strokeStyle = i === selectedIdx ? '#f43f5e' : '#f5c451';
          ctx.lineWidth = 2;
          ctx.beginPath();
          ctx.arc(x, y, r + 3.5, 0, Math.PI * 2);
          ctx.stroke();
        }
      }
      ctx.globalAlpha = 1.0;
    }

    function selectNode(idx, animate = true) {
      if (idx < 0 || idx >= nodes.length) return;
      selectedIdx = idx;
      activeCollapse = simulateCollapse(idx);
      const n = nodes[idx];

      document.getElementById('insp-domain').textContent = n.domain;
      document.getElementById('insp-layer').textContent = `LAYER ${n.layer} / ${meta.max_depth}`;
      document.getElementById('insp-title').textContent = n.id;
      document.getElementById('insp-subtitle').textContent = `${n.title} — grh/src/${n.path}`;
      const srcLink = document.getElementById('insp-source-link');
      if (srcLink) srcLink.href = `${UPSTREAM_SRC_BASE}${encodeURI(n.path)}`;
      document.getElementById('insp-lines').textContent = n.lines.toLocaleString();
      document.getElementById('insp-decls').textContent = n.decls.toLocaleString();
      document.getElementById('insp-collapse').textContent = `${activeCollapse.count} (${activeCollapse.pct}%)`;

      const statusBox = document.getElementById('insp-status-box');
      if (activeCollapse.breaksMain) {
        statusBox.innerHTML = `<span class="badge badge-red">⚠ GRH / RH COLLAPSED · ${activeCollapse.maxWave} PROPAGATION WAVES TO MAIN.LEAN</span>`;
      } else {
        statusBox.innerHTML = `<span class="badge badge-green">ISOLATED FROM MAIN</span>`;
      }

      const chainEl = document.getElementById('insp-chain');
      chainEl.innerHTML = activeCollapse.path.map((pIdx, step) => {
        const pn = nodes[pIdx];
        const tag = step === 0 ? 'REMOVED' : (pn.id === 'Main' ? '5 THEOREMS BROKEN' : `WAVE +${step}`);
        return `<div class="chain-step" data-jump="${pIdx}"><span>${escHtml(pn.id)}</span><span style="color:var(--gold);font-size:10px;">${tag}</span></div>`;
      }).join('');
      chainEl.querySelectorAll('.chain-step').forEach(el => {
        el.addEventListener('click', () => selectNode(Number(el.dataset.jump), true));
      });

      const declEl = document.getElementById('insp-decls-list');
      if (n.top_decls.length) {
        declEl.innerHTML = n.top_decls.map(d => `
          <a class="decl-item" href="${UPSTREAM_SRC_BASE}${encodeURI(n.path)}#L${d.l}" target="_blank" rel="noopener" title="Open ${escHtml(d.n)} at grh/src/${escHtml(n.path)}#L${d.l}">
            <span class="decl-kind">${escHtml(d.k)}</span>
            <span class="decl-name">${escHtml(d.n)}</span>
            <span class="decl-line">L${d.l} ↗</span>
          </a>
        `).join('');
      } else {
        declEl.innerHTML = `<div class="decl-item"><span class="decl-kind">info</span><span class="decl-name">No named top declarations</span><span class="decl-line">L1</span></div>`;
      }

      // Direct Imports (Upstream) & Direct Dependents (Downstream)
      const directImports = [...fwdAdj[idx]].sort((a, b) => nodes[a].id.localeCompare(nodes[b].id));
      const directDependents = [...revAdj[idx]].sort((a, b) => nodes[a].id.localeCompare(nodes[b].id));
      document.getElementById('insp-imports-h').textContent = `Direct Imports (${directImports.length})`;
      document.getElementById('insp-dependents-h').textContent = `Direct Dependents (${directDependents.length})`;

      const impEl = document.getElementById('insp-imports');
      impEl.innerHTML = directImports.length
        ? directImports.map(mIdx => `<button type="button" class="chip neighbor-chip" data-jump-idx="${mIdx}">${escHtml(nodes[mIdx].id)}</button>`).join('')
        : `<span style="font-size:11.5px;color:var(--text-2);font-family:var(--mono);">None (leaf module in local DAG)</span>`;
      impEl.querySelectorAll('[data-jump-idx]').forEach(el => {
        el.addEventListener('click', () => selectNode(Number(el.dataset.jumpIdx), true));
      });

      const depEl = document.getElementById('insp-dependents');
      depEl.innerHTML = directDependents.length
        ? directDependents.map(mIdx => `<button type="button" class="chip neighbor-chip" data-jump-idx="${mIdx}">${escHtml(nodes[mIdx].id)}</button>`).join('')
        : `<span style="font-size:11.5px;color:var(--text-2);font-family:var(--mono);">None (root export)</span>`;
      depEl.querySelectorAll('[data-jump-idx]').forEach(el => {
        el.addEventListener('click', () => selectNode(Number(el.dataset.jumpIdx), true));
      });

      // Reverse-indexed REFERENCES.md citations for this module
      const linkedCits = modToCitations.get(n.id) || [];
      document.getElementById('insp-citations-h').textContent = `REFERENCES.md Citations (${linkedCits.length})`;
      const inspCitEl = document.getElementById('insp-citations');
      if (linkedCits.length) {
        inspCitEl.innerHTML = linkedCits.map(c => {
          const bCls = c.verified ? 'badge-green' : (c.state.includes('not compared') ? 'badge-red' : 'badge-gold');
          return `
            <div class="cit-card">
              <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;flex-wrap:wrap;">
                <span class="badge ${bCls}">${escHtml(c.state)}</span>
                <button type="button" class="chip neighbor-chip" data-open-cit="${escHtml(n.id)}">Audit Tab →</button>
              </div>
              <div style="color:var(--text-1);line-height:1.4;">${escHtml(c.citation)}</div>
            </div>
          `;
        }).join('');
        inspCitEl.querySelectorAll('[data-open-cit]').forEach(el => {
          el.addEventListener('click', () => {
            citState.value = 'ALL';
            citSearch.value = el.dataset.openCit || '';
            renderCitations();
            switchTab('audit');
          });
        });
      } else {
        inspCitEl.innerHTML = `<span style="font-size:11.5px;color:var(--text-2);font-family:var(--mono);">No direct REFERENCES.md entry indexed for this module.</span>`;
      }

      syncUrlState();

      if (animFrame) cancelAnimationFrame(animFrame);
      if (animate) {
        animWave = 0;
        const stepAnim = () => {
          animWave += Math.max(0.55, activeCollapse.maxWave / 26);
          resizeAndDraw();
          if (animWave < activeCollapse.maxWave + 1) {
            animFrame = requestAnimationFrame(stepAnim);
          } else {
            animWave = activeCollapse.maxWave + 1;
            resizeAndDraw();
          }
        };
        animFrame = requestAnimationFrame(stepAnim);
      } else {
        animWave = activeCollapse.maxWave + 1;
        resizeAndDraw();
      }
    }

    function findNearest(clientX, clientY) {
      const rect = canvas.getBoundingClientRect();
      const mx = clientX - rect.left, my = clientY - rect.top;
      let best = -1, bestD2 = 169; // 13px radius
      for (let i = 0; i < nodes.length; i++) {
        const dx = coords[i * 2] * rect.width - mx;
        const dy = coords[i * 2 + 1] * rect.height - my;
        const d2 = dx * dx + dy * dy;
        if (d2 < bestD2) { bestD2 = d2; best = i; }
      }
      return { idx: best, mx, my, rect };
    }

    canvas.addEventListener('mousemove', (e) => {
      const { idx, mx, my, rect } = findNearest(e.clientX, e.clientY);
      if (idx !== hoverIdx) {
        hoverIdx = idx;
        resizeAndDraw();
      }
      if (idx !== -1) {
        const n = nodes[idx];
        tooltip.style.display = 'block';
        tooltip.style.left = Math.min(rect.width - 320, mx + 14) + 'px';
        tooltip.style.top = Math.max(8, my - 12) + 'px';
        tooltip.innerHTML = `
          <div class="t-id">${n.id}</div>
          <div style="color:var(--text-1);margin-top:2px;">${n.title}</div>
          <div class="t-meta">Layer ${n.layer} · ${n.lines} lines · ${n.decls} decls · Collapse ${n.collapse} (${n.collapse_pct}%)</div>
        `;
      } else {
        tooltip.style.display = 'none';
      }
    });
    canvas.addEventListener('mouseleave', () => {
      hoverIdx = -1; tooltip.style.display = 'none'; resizeAndDraw();
    });
    canvas.addEventListener('click', (e) => {
      const { idx } = findNearest(e.clientX, e.clientY);
      if (idx !== -1) selectNode(idx, true);
    });

    document.getElementById('search-input').addEventListener('input', (e) => {
      searchQuery = e.target.value.trim();
      resizeAndDraw();
    });
    domainSelect.addEventListener('change', (e) => {
      domainFilter = e.target.value;
      resizeAndDraw();
    });
    document.getElementById('btn-clear-collapse').addEventListener('click', () => {
      selectedIdx = -1; activeCollapse = null; searchQuery = ''; domainFilter = 'ALL';
      document.getElementById('search-input').value = '';
      domainSelect.value = 'ALL';
      resizeAndDraw();
      syncUrlState();
    });
    document.getElementById('btn-copy-permalink').addEventListener('click', (e) => {
      copyPermalink(e.currentTarget, 'module');
    });
    document.querySelectorAll('[data-preset]').forEach(btn => {
      btn.addEventListener('click', () => {
        const idx = idToIdx.get(btn.dataset.preset);
        if (idx !== undefined) selectNode(idx, true);
      });
    });

    // 4. Populate Proof Spine & Scale Lab
    document.getElementById('spine-grid').innerHTML = spine.map(sp => `
      <div class="spine-card">
        <div>
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:6px;">
            <span class="badge badge-cyan">${sp.stage}</span>
            <a href="${UPSTREAM_SRC_BASE}${encodeURI(sp.file)}#L${sp.line}" target="_blank" rel="noopener" style="font-family:var(--mono);font-size:11px;color:var(--cyan);">grh/src/${sp.file}#L${sp.line} ↗</a>
          </div>
          <h3 style="font-size:15.5px;font-family:var(--mono);color:var(--text-0);">${sp.module}</h3>
          <p style="font-size:12.5px;color:var(--text-1);margin-top:6px;">${sp.role}</p>
        </div>
        <div class="formula-box">${sp.formula}</div>
        <div style="display:flex;justify-content:space-between;align-items:center;font-size:12px;font-family:var(--mono);">
          <span style="color:var(--text-2);">Collapse: <strong class="c-crimson">${sp.collapse_count}</strong> (${sp.collapse_pct}%)</span>
          <button class="btn btn-danger" style="padding:5px 10px;font-size:11.5px;" data-jump-mod="${sp.module}">Simulate Collapse →</button>
        </div>
      </div>
    `).join('');
    document.querySelectorAll('[data-jump-mod]').forEach(btn => {
      btn.addEventListener('click', () => {
        const idx = idToIdx.get(btn.dataset.jumpMod);
        switchTab('constellation');
        if (idx !== undefined) selectNode(idx, true);
      });
    });

    const slAlpha = document.getElementById('sl-alpha');
    const slSpan = document.getElementById('sl-span');
    const slEps = document.getElementById('sl-eps');
    function updateLab() {
      const alpha = parseFloat(slAlpha.value);
      const span = parseFloat(slSpan.value);
      const eps = parseFloat(slEps.value);
      document.getElementById('val-alpha').textContent = alpha.toFixed(2);
      document.getElementById('val-span').textContent = span.toFixed(2);
      document.getElementById('val-eps').textContent = eps.toFixed(3);
      const logX = 100.0;
      const gamma = -alpha + 6.0 * eps - Math.log(Math.max(1e-9, span)) / logX;
      const target = -0.5 + 7.0 * eps;
      const ok = gamma <= target && gamma < -0.4;
      const box = document.getElementById('lab-verdict');
      box.style.background = ok ? 'rgba(52,211,153,0.12)' : 'rgba(244,63,94,0.14)';
      box.style.border = ok ? '1px solid rgba(52,211,153,0.45)' : '1px solid rgba(244,63,94,0.45)';
      box.innerHTML = `
        <span>Effective prime-remainder bound: <strong>R<sub>q₀</sub>(x) ≤ C · x<sup>${gamma.toFixed(4)}</sup></strong> (GRH threshold: x<sup>${target.toFixed(4)}</sup>)</span>
        <span class="badge ${ok ? 'badge-green' : 'badge-red'}">${ok ? '✓ PIERCES -1/2 BARRIER → GRH HOLDS' : '✗ FAILS CRITICAL BARRIER'}</span>
      `;
    }
    [slAlpha, slSpan, slEps].forEach(el => el.addEventListener('input', updateLab));
    document.getElementById('btn-reset-lab').addEventListener('click', () => {
      slAlpha.value = '0.50'; slSpan.value = '0.99'; slEps.value = '0.005'; updateLab();
    });
    updateLab();

    // 5. Human-Review Surface (TCB, Bottlenecks, 228 Citations)
    document.getElementById('tcb-statements').textContent = meta.tcb_snippets['Statements.lean'] || '';
    document.getElementById('tcb-main').textContent = meta.tcb_snippets['Main.lean'] || '';

    document.getElementById('hubs-tbody').innerHTML = bottlenecks.new.map((h, i) => {
      const hIdx = idToIdx.get(h.id);
      const hPath = hIdx !== undefined ? nodes[hIdx].path : '';
      const srcAnchor = hPath ? ` <a class="cit-src-link" href="${UPSTREAM_SRC_BASE}${encodeURI(hPath)}" target="_blank" rel="noopener" title="Open grh/src/${escHtml(hPath)} on GitHub">↗</a>` : '';
      return `
      <tr>
        <td style="font-family:var(--mono);color:var(--text-2);">${i + 1}</td>
        <td style="font-family:var(--mono);color:var(--cyan);">${escHtml(h.id)}${srcAnchor}</td>
        <td style="font-family:var(--mono);">${escHtml(h.domain)}</td>
        <td style="font-family:var(--mono);">${h.layer}</td>
        <td style="font-family:var(--mono);">${h.lines.toLocaleString()}</td>
        <td style="font-family:var(--mono);">${h.in_degree}</td>
        <td style="font-family:var(--mono);color:var(--crimson);font-weight:700;">${h.collapse_count} (${h.collapse_pct}%)</td>
        <td><button class="chip" data-hub-jump="${escHtml(h.id)}">Collapse</button></td>
      </tr>
    `;
    }).join('');
    document.querySelectorAll('[data-hub-jump]').forEach(btn => {
      btn.addEventListener('click', () => {
        const idx = idToIdx.get(btn.dataset.hubJump);
        switchTab('constellation');
        if (idx !== undefined) selectNode(idx, true);
      });
    });

    document.getElementById('audit-summary-line').textContent =
      `${audit.total_checked} citations checked in REFERENCES.md: ${audit.confirmed_count} exact-place confirmed, ${audit.needs_review_count} need exact theorem/page confirmation, plus ${audit.unchecked_files_count} additional files not yet checked.`;

    const citTbody = document.getElementById('cit-tbody');
    const citSearch = document.getElementById('cit-search');
    const citState = document.getElementById('cit-state');
    const citSort = document.getElementById('cit-sort');
    const citQuickFilters = document.getElementById('cit-quick-filters');

    const stateCounts = audit.state_counts || {};
    const quickFilterDefs = [
      { value: 'ALL', label: `All (${audit.total_checked || 0})` },
      { value: 'not compared, no place given', label: `Not Compared (${stateCounts['not compared, no place given'] || 0})` },
      { value: 'work found, no place given', label: `Work Found, No Place (${stateCounts['work found, no place given'] || 0})` },
      { value: 'place confirmed at second hand', label: `Second-Hand (${stateCounts['place confirmed at second hand'] || 0})` },
      { value: 'compared, place confirmed', label: `Confirmed (${stateCounts['compared, place confirmed'] || 0})` },
    ];
    citQuickFilters.innerHTML = `<span class="preset-label">QUICK FILTERS:</span>` + quickFilterDefs.map(qf =>
      `<button type="button" class="chip" data-cit-quick="${escHtml(qf.value)}">${escHtml(qf.label)}</button>`
    ).join('');

    function syncQuickFilterChips() {
      const current = citState.value;
      citQuickFilters.querySelectorAll('[data-cit-quick]').forEach(btn => {
        btn.classList.toggle('active', btn.dataset.citQuick === current);
      });
    }

    citQuickFilters.addEventListener('click', (e) => {
      const btn = e.target.closest('[data-cit-quick]');
      if (!btn) return;
      citState.value = btn.dataset.citQuick;
      renderCitations();
      syncUrlState();
    });

    function renderCitations() {
      const q = citSearch.value.trim().toLowerCase();
      const st = citState.value;
      const sortMode = citSort ? citSort.value : 'impact';
      syncQuickFilterChips();

      const filtered = (audit.entries || []).filter(e => {
        if (st !== 'ALL' && e.state !== st) return false;
        if (q) {
          const modJoined = (e.files || []).map(refFileToModId).join(' ').toLowerCase();
          const rawJoined = (e.files || []).join(' ').toLowerCase();
          if (!e.citation.toLowerCase().includes(q) && !rawJoined.includes(q) && !modJoined.includes(q)) return false;
        }
        return true;
      });

      if (sortMode === 'impact') {
        filtered.sort((a, b) => (b._maxCollapse - a._maxCollapse) || (a._origIdx - b._origIdx));
      } else {
        filtered.sort((a, b) => a._origIdx - b._origIdx);
      }

      citTbody.innerHTML = filtered.map(e => {
        const bCls = e.verified ? 'badge-green' : (e.state.includes('not compared') ? 'badge-red' : 'badge-gold');
        const impactCls = e._maxCollapse >= 200 ? 'c-crimson' : (e._maxCollapse >= 50 ? 'c-gold' : 'c-cyan');
        const modHtml = (e.files || []).map(rawFile => {
          const modId = refFileToModId(rawFile);
          const idx = idToIdx.get(modId);
          if (idx !== undefined) {
            const n = nodes[idx];
            return `<span class="cit-chip-group"><button type="button" class="chip cit-mod-chip" data-cit-jump="${escHtml(modId)}" title="Simulate reverse-BFS collapse for ${escHtml(modId)} (Layer ${n.layer})">${escHtml(modId)} <span style="color:var(--text-2);">(${n.collapse})</span></button><a class="cit-src-link" href="${UPSTREAM_SRC_BASE}${encodeURI(n.path)}" target="_blank" rel="noopener" title="Open grh/src/${escHtml(n.path)} on GitHub">↗</a></span>`;
          }
          const fallbackPath = String(rawFile || '').trim().replace(/\\.lean$/i, '') + '.lean';
          return `<span class="cit-chip-group"><code style="font-size:11px;color:var(--text-2);">${escHtml(rawFile)}</code><a class="cit-src-link" href="${UPSTREAM_SRC_BASE}${encodeURI(fallbackPath)}" target="_blank" rel="noopener">↗</a></span>`;
        }).join('');
        return `
          <tr>
            <td>${escHtml(e.citation)}</td>
            <td><span class="badge ${bCls}">${escHtml(e.state)}</span></td>
            <td style="font-family:var(--mono);white-space:nowrap;"><strong class="${impactCls}">${e._maxCollapse}</strong> <span style="color:var(--text-2);">(${e._maxCollapsePct}%)</span></td>
            <td>${modHtml}</td>
          </tr>
        `;
      }).join('');
    }

    citTbody.addEventListener('click', (e) => {
      const btn = e.target.closest('[data-cit-jump]');
      if (!btn) return;
      const idx = idToIdx.get(btn.dataset.citJump);
      if (idx !== undefined) {
        switchTab('constellation', false);
        selectNode(idx, true);
      }
    });

    citSearch.addEventListener('input', () => { renderCitations(); syncUrlState(); });
    citState.addEventListener('change', () => { renderCitations(); syncUrlState(); });
    if (citSort) citSort.addEventListener('change', () => { renderCitations(); });
    const btnCopyAudit = document.getElementById('btn-copy-audit-permalink');
    if (btnCopyAudit) btnCopyAudit.addEventListener('click', (e) => { copyPermalink(e.currentTarget, 'audit'); });
    renderCitations();

    // 6. Edition Anatomy
    document.getElementById('ed-ratio-text').textContent = `${editions.compression_ratio}×`;
    const maxGrp = Math.max(...editions.group_comparison.map(g => g.grh_lines), 1);
    document.getElementById('ed-group-bars').innerHTML = editions.group_comparison.map(g => `
      <div class="bar-row">
        <div class="bar-head">
          <span><strong>${g.group}</strong> (${g.grh_files} → ${g.compact_files} files)</span>
          <span class="c-gold">${g.grh_lines.toLocaleString()} → ${g.compact_lines.toLocaleString()} LOC (${g.line_ratio}×)</span>
        </div>
        <div class="bar-track" style="margin-bottom:4px;">
          <div class="bar-fill" style="width:${(100*g.grh_lines/maxGrp).toFixed(1)}%;background:linear-gradient(90deg,var(--cyan),var(--indigo));"></div>
        </div>
        <div class="bar-track">
          <div class="bar-fill" style="width:${(100*g.compact_lines/maxGrp).toFixed(1)}%;background:var(--gold);"></div>
        </div>
      </div>
    `).join('') + `<p style="font-size:12px;color:var(--text-2);font-family:var(--mono);margin-top:14px;">Total saved: ${editions.lines_saved.toLocaleString()} lines (${editions.grh.declarations.toLocaleString()} → ${editions.compact.declarations.toLocaleString()} declarations)</p>`;

    const topDoms = domains.slice(0, 14);
    const maxDom = Math.max(...topDoms.map(d => d.lines), 1);
    document.getElementById('domain-bars').innerHTML = topDoms.map(d => `
      <div class="bar-row">
        <div class="bar-head">
          <span>${d.domain} (${d.files} files)</span>
          <span style="color:var(--text-1);">${d.lines.toLocaleString()} LOC</span>
        </div>
        <div class="bar-track">
          <div class="bar-fill" style="width:${(100*d.lines/maxDom).toFixed(1)}%;background:${d.domain.startsWith('New') ? 'var(--cyan)' : 'var(--indigo)'};"></div>
        </div>
      </div>
    `).join('');

    window.addEventListener('resize', resizeAndDraw);

    // Hydrate URL deep-link parameters (?tab=, ?module=, ?state=, ?cit=)
    const urlParams = new URLSearchParams(window.location.search);
    const paramTab = (urlParams.get('tab') || '').trim().toLowerCase();
    const paramModule = (urlParams.get('module') || '').trim();
    const paramStateRaw = (urlParams.get('state') || '').trim();
    const paramCit = (urlParams.get('cit') || '').trim();

    if (paramCit) {
      citSearch.value = paramCit;
    }
    if (paramStateRaw) {
      const normalizedState = stateAliasMap[paramStateRaw.toLowerCase()] || paramStateRaw;
      const validStates = new Set(Array.from(citState.options).map(o => o.value));
      if (validStates.has(normalizedState)) {
        citState.value = normalizedState;
      }
    }
    if (paramCit || paramStateRaw) {
      renderCitations();
    }

    // Start by highlighting the requested ?module= or default `New.UpperBound.Objects.Rows` (83-node / 10.34% cascade)
    const defaultIdx = idToIdx.get('New.UpperBound.Objects.Rows') ?? idToIdx.get('New.Reduction.MainInequality');
    const requestedIdx = paramModule && idToIdx.has(paramModule) ? idToIdx.get(paramModule) : undefined;
    const initIdx = requestedIdx !== undefined ? requestedIdx : defaultIdx;
    const landingOnNonConstellation = VALID_TABS.has(paramTab) && paramTab !== 'constellation';
    if (initIdx !== undefined) {
      selectNode(initIdx, !landingOnNonConstellation && requestedIdx === undefined);
    } else {
      resizeAndDraw();
    }
    if (VALID_TABS.has(paramTab)) {
      switchTab(paramTab, false);
    }
    isBooting = false;
  })();
  </script>
</body>
</html>
"""
