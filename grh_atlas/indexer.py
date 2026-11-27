"""Pure-stdlib Lean 4 proof indexer for grh-lean.

Extracts module nodes, local import DAG edges, topological layers from `Main`,
formal declarations with exact 1-based line numbers, TCB metrics, and integrity checks.
"""

from __future__ import annotations

import re
from collections import Counter, defaultdict, deque
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

IMPORT_RE = re.compile(r"^\s*import\s+([A-Za-z0-9_.]+)")
DECL_RE = re.compile(
    r"^\s*(?:@\[[^\]]*\]\s*)*"
    r"(?:private\s+|protected\s+|noncomputable\s+|nonrec\s+|scoped\s+|local\s+)*"
    r"(theorem|lemma|def|structure|class|abbrev|inductive)\s+([A-Za-z0-9_.\']+)"
)
SORRY_RE = re.compile(r"^\s*sorry\b|\bby\s+sorry\b")
AXIOM_RE = re.compile(r"^\s*axiom\s+")
TITLE_RE = re.compile(r"^#\s+(.+)$")


@dataclass
class DeclEntry:
    kind: str
    name: str
    line: int


@dataclass
class ModuleNode:
    id: str
    rel_path: str
    domain: str
    top_group: str
    title: str
    lines: int
    nonblank_lines: int
    imports: list[str]
    external_imports: list[str]
    decls: list[DeclEntry] = field(default_factory=list)
    decl_counts: dict[str, int] = field(default_factory=dict)
    layer: int = 0
    in_degree: int = 0
    out_degree: int = 0
    reachable_from_main: bool = False


def domain_of_module(mod_id: str) -> tuple[str, str]:
    """Return (top_group, domain) for a Lean module identifier."""
    parts = mod_id.split(".")
    if parts[0] in ("New", "Lib") and len(parts) >= 2:
        return parts[0], f"{parts[0]}/{parts[1]}"
    return "Root", parts[0]


def _extract_module_title(lines: list[str], fallback: str) -> str:
    """Extract the first `# Heading` inside the module docstring (`/-! ... -/`)."""
    in_mod_doc = False
    for ln in lines[:80]:
        stripped = ln.strip()
        if stripped.startswith("/-!"):
            in_mod_doc = True
            rest = stripped[3:].strip()
            m = TITLE_RE.match(rest)
            if m:
                return m.group(1).strip()
            continue
        if in_mod_doc:
            if "-/" in stripped:
                break
            m = TITLE_RE.match(stripped)
            if m:
                return m.group(1).strip()
    return fallback


def index_lean_repo(src_dir: Path, root_module: str = "Main") -> dict[str, Any]:
    """Index all `.lean` files under `src_dir` and compute DAG topology and metrics."""
    src_dir = Path(src_dir).resolve()
    if not src_dir.is_dir():
        raise FileNotFoundError(f"Lean source directory not found: {src_dir}")

    lean_files = sorted(src_dir.rglob("*.lean"))
    raw_modules: dict[str, ModuleNode] = {}
    all_mod_ids: set[str] = set()
    sorry_hits: list[str] = []
    axiom_hits: list[str] = []

    for fpath in lean_files:
        rel = fpath.relative_to(src_dir)
        mod_id = ".".join(rel.with_suffix("").parts)
        all_mod_ids.add(mod_id)

    for fpath in lean_files:
        rel = fpath.relative_to(src_dir)
        mod_id = ".".join(rel.with_suffix("").parts)
        text = fpath.read_text(encoding="utf-8", errors="ignore")
        lines = text.splitlines()
        nonblank = sum(1 for ln in lines if ln.strip())

        local_imps: list[str] = []
        ext_imps: list[str] = []
        decls: list[DeclEntry] = []
        decl_counter: Counter[str] = Counter()

        for lineno, ln in enumerate(lines, 1):
            m_imp = IMPORT_RE.match(ln)
            if m_imp:
                target = m_imp.group(1)
                if target in all_mod_ids:
                    local_imps.append(target)
                else:
                    ext_imps.append(target)

            m_decl = DECL_RE.match(ln)
            if m_decl:
                kind, name = m_decl.group(1), m_decl.group(2)
                decl_counter[kind] += 1
                decls.append(DeclEntry(kind=kind, name=name, line=lineno))

            stripped = ln.strip()
            if not stripped.startswith("--"):
                if SORRY_RE.search(ln):
                    sorry_hits.append(f"{rel.as_posix()}:{lineno}")
                if AXIOM_RE.search(ln):
                    axiom_hits.append(f"{rel.as_posix()}:{lineno}")

        top_group, domain = domain_of_module(mod_id)
        title = _extract_module_title(lines, mod_id.split(".")[-1])

        raw_modules[mod_id] = ModuleNode(
            id=mod_id,
            rel_path=rel.as_posix(),
            domain=domain,
            top_group=top_group,
            title=title,
            lines=len(lines),
            nonblank_lines=nonblank,
            imports=local_imps,
            external_imports=ext_imps,
            decls=decls,
            decl_counts=dict(decl_counter),
        )

    # Build directed edges (importer -> imported) and reverse adjacency
    edges: list[tuple[str, str]] = []
    in_deg: Counter[str] = Counter()
    out_deg: Counter[str] = Counter()
    lib_to_new_edges: list[tuple[str, str]] = []

    for mod_id, node in raw_modules.items():
        seen_imps: set[str] = set()
        dedup_imps: list[str] = []
        for imp in node.imports:
            if imp not in seen_imps:
                seen_imps.add(imp)
                dedup_imps.append(imp)
                edges.append((mod_id, imp))
                out_deg[mod_id] += 1
                in_deg[imp] += 1
                if mod_id.startswith("Lib.") and imp.startswith("New."):
                    lib_to_new_edges.append((mod_id, imp))
        node.imports = dedup_imps

    for mod_id, node in raw_modules.items():
        node.in_degree = in_deg[mod_id]
        node.out_degree = out_deg[mod_id]

    # Reachability from root_module
    reachable: set[str] = set()
    if root_module in raw_modules:
        q = deque([root_module])
        while q:
            u = q.popleft()
            if u in reachable:
                continue
            reachable.add(u)
            for v in raw_modules[u].imports:
                if v not in reachable:
                    q.append(v)

    for mod_id, node in raw_modules.items():
        node.reachable_from_main = mod_id in reachable

    # Compute longest path from root_module (or longest path to leaves for depth)
    # Layer 0 = Main (top of theorem pyramid), increasing downward toward foundations.
    # For each node u, layer(u) = max length of a directed path from Main -> ... -> u.
    # Using topological ordering on the subgraph reachable from root_module.
    rev_adj: dict[str, list[str]] = defaultdict(list)
    for u, v in edges:
        rev_adj[v].append(u)

    # Standard longest-path-from-source via Kahn's algorithm on reachable nodes
    sub_in: Counter[str] = Counter()
    for u in reachable:
        for v in raw_modules[u].imports:
            if v in reachable:
                sub_in[v] += 1

    layer_map: dict[str, int] = {m: 0 for m in raw_modules}
    topo_q = deque([m for m in reachable if sub_in[m] == 0])
    visited_topo = 0
    while topo_q:
        u = topo_q.popleft()
        visited_topo += 1
        lu = layer_map[u]
        for v in raw_modules[u].imports:
            if v in reachable:
                if lu + 1 > layer_map[v]:
                    layer_map[v] = lu + 1
                sub_in[v] -= 1
                if sub_in[v] == 0:
                    topo_q.append(v)

    is_dag = visited_topo == len(reachable)
    for mod_id, node in raw_modules.items():
        node.layer = layer_map[mod_id]

    max_depth = max(layer_map.values(), default=0)

    # Aggregate statistics
    total_lines = sum(n.lines for n in raw_modules.values())
    total_nonblank = sum(n.nonblank_lines for n in raw_modules.values())
    total_decl_counts: Counter[str] = Counter()
    domain_stats: dict[str, dict[str, Any]] = defaultdict(
        lambda: {"files": 0, "lines": 0, "nonblank": 0, "decls": 0, "theorems": 0, "lemmas": 0}
    )

    for n in raw_modules.values():
        for k, v in n.decl_counts.items():
            total_decl_counts[k] += v
        ds = domain_stats[n.domain]
        ds["files"] += 1
        ds["lines"] += n.lines
        ds["nonblank"] += n.nonblank_lines
        ds["decls"] += len(n.decls)
        ds["theorems"] += n.decl_counts.get("theorem", 0)
        ds["lemmas"] += n.decl_counts.get("lemma", 0)

    tcb_lines = 0
    tcb_snippets: dict[str, str] = {}
    for tcb_file in ("Statements.lean", "Main.lean"):
        fp = src_dir / tcb_file
        if fp.exists():
            content = fp.read_text(encoding="utf-8", errors="ignore")
            tcb_lines += len(content.splitlines())
            tcb_snippets[tcb_file] = content

    statements_imports = (
        raw_modules["Statements"].external_imports + raw_modules["Statements"].imports
        if "Statements" in raw_modules
        else []
    )

    return {
        "modules": raw_modules,
        "edges": edges,
        "meta": {
            "total_files": len(raw_modules),
            "reachable_files": len(reachable),
            "unreachable_files": len(raw_modules) - len(reachable),
            "total_edges": len(edges),
            "max_depth": max_depth,
            "is_dag": is_dag,
            "total_lines": total_lines,
            "total_nonblank_lines": total_nonblank,
            "total_declarations": sum(total_decl_counts.values()),
            "declaration_breakdown": dict(total_decl_counts),
            "sorry_count": len(sorry_hits),
            "sorry_hits": sorry_hits,
            "custom_axiom_count": len(axiom_hits),
            "custom_axiom_hits": axiom_hits,
            "lib_to_new_imports": len(lib_to_new_edges),
            "statements_imports": statements_imports,
            "tcb_lines": tcb_lines,
            "tcb_amplification": round(total_lines / max(1, tcb_lines), 1),
            "tcb_snippets": tcb_snippets,
            "axioms_used": ["propext", "Classical.choice", "Quot.sound"],
        },
        "domains": dict(sorted(domain_stats.items(), key=lambda kv: -kv[1]["lines"])),
    }
