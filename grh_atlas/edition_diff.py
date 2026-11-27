"""Quantitative comparison between `grh` (readable) and `grh-compact` editions."""

from __future__ import annotations

from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from grh_atlas.indexer import DECL_RE, domain_of_module


def _scan_edition_summary(src_dir: Path) -> dict[str, Any]:
    src_dir = Path(src_dir)
    if not src_dir.is_dir():
        return {
            "exists": False,
            "files": 0,
            "total_lines": 0,
            "nonblank_lines": 0,
            "declarations": 0,
            "decl_breakdown": {},
            "top_groups": {},
            "domains": {},
        }

    lean_files = sorted(src_dir.rglob("*.lean"))
    total_lines = 0
    nonblank_lines = 0
    decl_counts: Counter[str] = Counter()
    group_stats: dict[str, dict[str, int]] = defaultdict(lambda: {"files": 0, "lines": 0, "decls": 0})
    domain_stats: dict[str, dict[str, int]] = defaultdict(lambda: {"files": 0, "lines": 0, "decls": 0})

    for fpath in lean_files:
        rel = fpath.relative_to(src_dir)
        mod_id = ".".join(rel.with_suffix("").parts)
        top_group, domain = domain_of_module(mod_id)
        lines = fpath.read_text(encoding="utf-8", errors="ignore").splitlines()
        n_lines = len(lines)
        total_lines += n_lines
        nonblank_lines += sum(1 for ln in lines if ln.strip())

        file_decls = 0
        for ln in lines:
            m = DECL_RE.match(ln)
            if m:
                decl_counts[m.group(1)] += 1
                file_decls += 1

        gs = group_stats[top_group]
        gs["files"] += 1
        gs["lines"] += n_lines
        gs["decls"] += file_decls

        ds = domain_stats[domain]
        ds["files"] += 1
        ds["lines"] += n_lines
        ds["decls"] += file_decls

    return {
        "exists": True,
        "files": len(lean_files),
        "total_lines": total_lines,
        "nonblank_lines": nonblank_lines,
        "declarations": sum(decl_counts.values()),
        "decl_breakdown": dict(decl_counts),
        "top_groups": dict(group_stats),
        "domains": dict(sorted(domain_stats.items(), key=lambda kv: -kv[1]["lines"])),
    }


def compare_editions(repo_root: Path) -> dict[str, Any]:
    """Compare `grh/src` and `grh-compact/src` under `repo_root`."""
    repo_root = Path(repo_root)
    grh_sum = _scan_edition_summary(repo_root / "grh" / "src")
    compact_sum = _scan_edition_summary(repo_root / "grh-compact" / "src")

    ratio = round(grh_sum["total_lines"] / max(1, compact_sum["total_lines"]), 2) if compact_sum["exists"] else 1.0
    decl_ratio = (
        round(grh_sum["declarations"] / max(1, compact_sum["declarations"]), 2) if compact_sum["exists"] else 1.0
    )

    group_comparison = []
    for grp in ("New", "Lib", "Root"):
        g_info = grh_sum["top_groups"].get(grp, {"files": 0, "lines": 0, "decls": 0})
        c_info = compact_sum["top_groups"].get(grp, {"files": 0, "lines": 0, "decls": 0})
        group_comparison.append(
            {
                "group": grp,
                "grh_files": g_info["files"],
                "grh_lines": g_info["lines"],
                "grh_decls": g_info["decls"],
                "compact_files": c_info["files"],
                "compact_lines": c_info["lines"],
                "compact_decls": c_info["decls"],
                "line_ratio": round(g_info["lines"] / max(1, c_info["lines"]), 2) if c_info["lines"] else 0.0,
            }
        )

    return {
        "grh": grh_sum,
        "compact": compact_sum,
        "compression_ratio": ratio,
        "declaration_ratio": decl_ratio,
        "lines_saved": grh_sum["total_lines"] - compact_sum["total_lines"],
        "group_comparison": group_comparison,
    }
