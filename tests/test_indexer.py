"""Tests for Lean 4 proof indexer."""

from __future__ import annotations

from pathlib import Path
import pytest

from grh_atlas.indexer import domain_of_module, index_lean_repo

REAL_GRH_SRC = Path("/home/ubuntu/Projects/github/grh-lean/grh/src")


def test_domain_of_module():
    assert domain_of_module("Main") == ("Root", "Main")
    assert domain_of_module("New.Reduction.MainInequality") == ("New", "New/Reduction")
    assert domain_of_module("Lib.Analytic.Landau") == ("Lib", "Lib/Analytic")


def test_index_synthetic_lean_repo(tmp_path: Path):
    src = tmp_path / "src"
    (src / "New" / "Core").mkdir(parents=True)
    (src / "Lib" / "Base").mkdir(parents=True)

    (src / "Statements.lean").write_text("import Mathlib\ndef Goal : Prop := True\n", encoding="utf-8")
    (src / "Main.lean").write_text(
        "import Statements\nimport New.Core.Top\ntheorem main_thm : Goal := trivial\n",
        encoding="utf-8",
    )
    (src / "New" / "Core" / "Top.lean").write_text(
        "import Lib.Base.Util\n/-!\n# Top Proof\n-/\nlemma helper : True := trivial\n",
        encoding="utf-8",
    )
    (src / "Lib" / "Base" / "Util.lean").write_text(
        "/-!\n# Base Utility\n-/\ndef utilVal : Nat := 1\n",
        encoding="utf-8",
    )

    res = index_lean_repo(src, root_module="Main")
    meta = res["meta"]
    assert meta["total_files"] == 4
    assert meta["reachable_files"] == 4
    assert meta["is_dag"] is True
    assert meta["max_depth"] == 2
    assert meta["sorry_count"] == 0
    assert meta["custom_axiom_count"] == 0
    assert meta["lib_to_new_imports"] == 0
    assert res["modules"]["New.Core.Top"].title == "Top Proof"
    assert res["modules"]["Lib.Base.Util"].layer == 2


def test_index_missing_directory_raises(tmp_path: Path):
    with pytest.raises(FileNotFoundError):
        index_lean_repo(tmp_path / "does_not_exist")


@pytest.mark.skipif(not REAL_GRH_SRC.is_dir(), reason="Local grh-lean checkout not present")
def test_index_real_grh_lean():
    res = index_lean_repo(REAL_GRH_SRC, root_module="Main")
    meta = res["meta"]
    assert meta["total_files"] == 803
    assert meta["reachable_files"] == 803
    assert meta["unreachable_files"] == 0
    assert meta["is_dag"] is True
    assert meta["max_depth"] == 53
    assert meta["sorry_count"] == 0
    assert meta["custom_axiom_count"] == 0
    assert meta["lib_to_new_imports"] == 0
    assert meta["tcb_lines"] == 38
    assert meta["total_declarations"] >= 23000
    assert meta["statements_imports"] == ["Mathlib"]
