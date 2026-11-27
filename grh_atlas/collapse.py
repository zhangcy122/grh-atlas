"""Dependency collapse simulator for Lean 4 proof DAGs.

Given a module dependency graph where an edge (u -> v) means `u` imports `v`,
removing or invalidating `v` propagates upward along reverse edges (v -> u).
"""

from __future__ import annotations

from collections import defaultdict, deque
from typing import Any


class CollapseAnalyzer:
    """Exact reverse-BFS collapse wave and bottleneck analyzer."""

    def __init__(self, module_ids: list[str], edges: list[tuple[str, str]], root_module: str = "Main"):
        self.module_ids = list(module_ids)
        self.module_set = set(module_ids)
        self.root_module = root_module
        self.reverse_adj: dict[str, list[str]] = defaultdict(list)
        for importer, imported in edges:
            if importer in self.module_set and imported in self.module_set:
                self.reverse_adj[imported].append(importer)
        for k in self.reverse_adj:
            self.reverse_adj[k].sort()

    def simulate_collapse(self, target_module: str) -> dict[str, Any]:
        """Compute exact reverse-reachability collapse waves from `target_module`."""
        if target_module not in self.module_set:
            raise KeyError(f"Unknown module: {target_module}")

        dist: dict[str, int] = {target_module: 0}
        parent: dict[str, str | None] = {target_module: None}
        q = deque([target_module])

        while q:
            curr = q.popleft()
            d = dist[curr]
            for nxt in self.reverse_adj.get(curr, []):
                if nxt not in dist:
                    dist[nxt] = d + 1
                    parent[nxt] = curr
                    q.append(nxt)

        waves: dict[int, list[str]] = defaultdict(list)
        for mod, d in dist.items():
            waves[d].append(mod)
        for d in waves:
            waves[d].sort()

        breaks_main = self.root_module in dist
        shortest_path_to_main: list[str] = []
        if breaks_main:
            cur: str | None = self.root_module
            while cur is not None:
                shortest_path_to_main.append(cur)
                cur = parent[cur]
            shortest_path_to_main.reverse()

        affected_count = len(dist)
        total = max(1, len(self.module_ids))
        return {
            "target": target_module,
            "affected_count": affected_count,
            "affected_pct": round(100.0 * affected_count / total, 2),
            "breaks_main": breaks_main,
            "max_wave": max(waves.keys(), default=0),
            "waves": {int(k): v for k, v in sorted(waves.items())},
            "affected_modules": sorted(dist.keys()),
            "shortest_path_to_main": shortest_path_to_main,
        }

    def compute_all_impacts(self) -> dict[str, dict[str, Any]]:
        """Precompute summary collapse metrics for every module."""
        results: dict[str, dict[str, Any]] = {}
        for mod in self.module_ids:
            sim = self.simulate_collapse(mod)
            results[mod] = {
                "collapse_count": sim["affected_count"],
                "collapse_pct": sim["affected_pct"],
                "breaks_main": sim["breaks_main"],
                "distance_to_main": len(sim["shortest_path_to_main"]) - 1 if sim["breaks_main"] else -1,
                "shortest_path_to_main": sim["shortest_path_to_main"],
            }
        return results

    def rank_bottlenecks(
        self,
        modules: dict[str, Any],
        prefix: str | None = None,
        top_k: int = 20,
    ) -> list[dict[str, Any]]:
        """Rank modules by structural load-bearing impact (in-degree + collapse cascade)."""
        impacts = self.compute_all_impacts()
        rows: list[dict[str, Any]] = []
        for mod_id, imp in impacts.items():
            if prefix and not mod_id.startswith(prefix):
                continue
            node = modules[mod_id]
            rows.append(
                {
                    "id": mod_id,
                    "domain": node.domain,
                    "title": node.title,
                    "layer": node.layer,
                    "lines": node.lines,
                    "in_degree": node.in_degree,
                    "out_degree": node.out_degree,
                    "collapse_count": imp["collapse_count"],
                    "collapse_pct": imp["collapse_pct"],
                    "distance_to_main": imp["distance_to_main"],
                    "breaks_main": imp["breaks_main"],
                }
            )
        rows.sort(key=lambda r: (-r["collapse_count"], -r["in_degree"], r["id"]))
        return rows[:top_k]
