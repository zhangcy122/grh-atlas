"""Command-line interface for GRH Atlas (`python3 -m grh_atlas`)."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from grh_atlas.audit import parse_references_md
from grh_atlas.collapse import CollapseAnalyzer
from grh_atlas.edition_diff import compare_editions
from grh_atlas.indexer import index_lean_repo
from grh_atlas.site_builder import compile_static_site
from grh_atlas.video_renderer import render_keynote_video


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="grh-atlas",
        description="Interactive dependency observatory & audit blueprint generator for grh-lean.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_build = sub.add_parser("build", help="Compile static observatory (`docs/index.html`, `atlas.json`, `BLUEPRINT.md`).")
    p_build.add_argument("--source", required=True, help="Path to local grh-lean checkout.")
    p_build.add_argument("--out", default="docs", help="Output directory (default: docs).")

    p_col = sub.add_parser("collapse", help="Simulate dependency collapse for a given Lean module.")
    p_col.add_argument("--source", required=True, help="Path to local grh-lean checkout.")
    p_col.add_argument("module", help="Lean module ID, e.g. New.Reduction.MainInequality.")

    p_aud = sub.add_parser("audit", help="Print citation & TCB human-review summary.")
    p_aud.add_argument("--source", required=True, help="Path to local grh-lean checkout.")

    p_diff = sub.add_parser("diff", help="Compare grh vs grh-compact editions.")
    p_diff.add_argument("--source", required=True, help="Path to local grh-lean checkout.")

    p_vid = sub.add_parser("render-video", help="Render 10-Act Keynote into a 1080p MP4 showcase video.")
    p_vid.add_argument("--html", default="docs/index.html", help="Path to compiled Keynote HTML.")
    p_vid.add_argument("--out", default="media/grh-atlas-cinema-1080p.mp4", help="Output MP4 path.")
    p_vid.add_argument("--lang", default="en", choices=["en", "zh"], help="Subtitle/slide language.")
    p_vid.add_argument("--mode", default="layperson", choices=["layperson", "expert"], help="Audience narrative mode.")
    p_vid.add_argument("--fps", type=int, default=15, help="Capture FPS (encoded at 30fps).")
    p_vid.add_argument("--sec-per-act", type=float, default=4.5, help="Seconds per act.")

    args = parser.parse_args(argv)
    if args.command == "render-video":
        receipt = render_keynote_video(
            html_path=Path(args.html),
            output_mp4=Path(args.out),
            fps=args.fps,
            sec_per_act=args.sec_per_act,
            lang=args.lang,
            mode=args.mode,
        )
        print(json.dumps(receipt, indent=2))
        return 0

    src_root = Path(args.source).resolve()

    if args.command == "build":
        receipt = compile_static_site(src_root, Path(args.out))
        print(json.dumps(receipt, indent=2))
        return 0

    if args.command == "collapse":
        indexed = index_lean_repo(src_root / "grh" / "src")
        analyzer = CollapseAnalyzer(sorted(indexed["modules"].keys()), indexed["edges"])
        res = analyzer.simulate_collapse(args.module)
        print(json.dumps(res, indent=2))
        return 0

    if args.command == "audit":
        indexed = index_lean_repo(src_root / "grh" / "src")
        refs = parse_references_md(src_root / "grh" / "REFERENCES.md")
        summary = {
            "tcb_lines": indexed["meta"]["tcb_lines"],
            "tcb_amplification": indexed["meta"]["tcb_amplification"],
            "sorry_count": indexed["meta"]["sorry_count"],
            "custom_axiom_count": indexed["meta"]["custom_axiom_count"],
            "lib_to_new_imports": indexed["meta"]["lib_to_new_imports"],
            "citations_checked": refs["total_checked"],
            "citations_confirmed": refs["confirmed_count"],
            "citations_needs_review": refs["needs_review_count"],
            "unchecked_files": refs["unchecked_files_count"],
        }
        print(json.dumps(summary, indent=2))
        return 0

    if args.command == "diff":
        print(json.dumps(compare_editions(src_root), indent=2))
        return 0

    return 1
