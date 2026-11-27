"""Tests for exact reverse-BFS dependency collapse simulator."""

from __future__ import annotations

import pytest

from grh_atlas.collapse import CollapseAnalyzer


def test_collapse_waves_and_monotonicity():
    mods = ["Main", "A", "B", "C", "D"]
    # Main imports A and B; A imports C; B imports C; C imports D
    edges = [
        ("Main", "A"),
        ("Main", "B"),
        ("A", "C"),
        ("B", "C"),
        ("C", "D"),
    ]
    analyzer = CollapseAnalyzer(mods, edges, root_module="Main")

    sim_d = analyzer.simulate_collapse("D")
    assert sim_d["affected_count"] == 5
    assert sim_d["affected_pct"] == 100.0
    assert sim_d["breaks_main"] is True
    assert sim_d["waves"][0] == ["D"]
    assert sim_d["waves"][1] == ["C"]
    assert sim_d["waves"][2] == ["A", "B"]
    assert sim_d["waves"][3] == ["Main"]
    assert sim_d["shortest_path_to_main"][0] == "D"
    assert sim_d["shortest_path_to_main"][-1] == "Main"
    assert len(sim_d["shortest_path_to_main"]) == 4

    # Monotonicity: since A imports C, collapse(A) must be a subset of collapse(C)
    sim_a = analyzer.simulate_collapse("A")
    sim_c = analyzer.simulate_collapse("C")
    assert set(sim_a["affected_modules"]).issubset(set(sim_c["affected_modules"]))
    assert set(sim_c["affected_modules"]).issubset(set(sim_d["affected_modules"]))


def test_collapse_unknown_module_raises():
    analyzer = CollapseAnalyzer(["Main"], [], root_module="Main")
    with pytest.raises(KeyError):
        analyzer.simulate_collapse("NonExistent")
