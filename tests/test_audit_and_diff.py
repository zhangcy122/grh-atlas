"""Tests for citation audit parser, blueprint generator, and edition diff."""

from __future__ import annotations

from pathlib import Path
import pytest

from grh_atlas.audit import parse_references_md
from grh_atlas.edition_diff import compare_editions

REAL_GRH_ROOT = Path("/home/ubuntu/Projects/github/grh-lean")


def test_parse_references_synthetic(tmp_path: Path):
    ref_file = tmp_path / "REFERENCES.md"
    ref_file.write_text(
        "# References\n\n"
        "The citations of 12 other files were not part of this check.\n\n"
        "| citation | state | files |\n"
        "|---|---|---|\n"
        "| Landau (1905) | compared, place confirmed | `New/Reduction/Zeros/Criterion` |\n"
        "| Siegel (1935) | work found, no place given | `Lib/Weil/Basic`, `Lib/CM/Basic` |\n",
        encoding="utf-8",
    )
    parsed = parse_references_md(ref_file)
    assert parsed["total_checked"] == 2
    assert parsed["confirmed_count"] == 1
    assert parsed["needs_review_count"] == 1
    assert parsed["unchecked_files_count"] == 12
    assert parsed["entries"][0]["verified"] is True
    assert len(parsed["entries"][1]["files"]) == 2


@pytest.mark.skipif(not (REAL_GRH_ROOT / "grh").is_dir(), reason="Local grh-lean checkout not present")
def test_real_references_and_edition_diff():
    refs = parse_references_md(REAL_GRH_ROOT / "grh" / "REFERENCES.md")
    assert refs["total_checked"] == 228
    assert refs["confirmed_count"] == 66
    assert refs["needs_review_count"] == 162
    assert refs["unchecked_files_count"] == 122

    diff = compare_editions(REAL_GRH_ROOT)
    assert diff["grh"]["files"] == 803
    assert diff["compact"]["files"] == 794
    assert 4.0 < diff["compression_ratio"] < 4.5
    assert diff["lines_saved"] > 350000
