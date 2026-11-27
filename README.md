# GRH Atlas

**Interactive 53-layer dependency observatory, collapse simulator, and source-pinned audit blueprint for the 477k-line Lean 4 proof of the Generalized Riemann Hypothesis (`grh-lean`).**

[![Live Observatory](https://img.shields.io/badge/Live%20Observatory-GitHub%20Pages-38bdf8?style=for-the-badge)](https://zhangcy122.github.io/grh-atlas/)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B%20stdlib%20only-f5c451?style=for-the-badge)](pyproject.toml)
[![License: MIT](https://img.shields.io/badge/License-MIT-34d399?style=for-the-badge)](LICENSE)

[![GRH Atlas Interactive Observatory](docs/og-preview.png)](https://zhangcy122.github.io/grh-atlas/)

---

## Why GRH Atlas?

The `grh-lean` repository contains a machine-checked Lean 4 proof of the Riemann Hypothesis and the Generalized Riemann Hypothesis for all Dirichlet $L$-functions (`grh/` and `grh-compact/`), using only the three standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`). Yet its own README notes a central challenge:

> *"The proof has passed machine checks only... No mathematician has read it through, and no paper comes with it."*

Reading **477,124 lines** across **803 Lean files** and **23,009 formal declarations** linearly is practically impossible. **GRH Atlas** statically indexes the entire repository with zero external dependencies and compiles a zero-backend interactive observatory that turns the proof into an explorable map for mathematicians and formal verification engineers.

---

## Measured Proof Snapshot (`grh-lean`)

| Metric | Measured Value |
| :--- | ---: |
| Lean 4 modules (`grh/src`) | **803** (100% reachable from `Main.lean`, 0 unreachable) |
| Import DAG depth | **53 layers** (verified acyclic) |
| Total lines / non-blank lines | **477,124 / 432,527** |
| Formal declarations | **23,009** (`16,567` lemmas · `1,543` theorems · `3,299` defs · `559` structures/classes) |
| Trusted Computing Base (TCB) | **38 lines** (`Statements.lean` + `Main.lean` → **12,556×** amplification) |
| `sorry` / custom `axiom` count | **0 / 0** |
| `Lib → New` reverse imports | **0** (strict one-way layering) |
| Edition compression (`grh` vs `grh-compact`) | **4.23×** (`477,124` → `112,827` lines across `794` files) |
| Citation check (`REFERENCES.md`) | **66 / 228** exact-place confirmed · **162** need location pin · **122** unchecked files |

---

## Key Features

1. **53-Layer Proof Constellation & Live Collapse Simulator** (`docs/index.html`)
   - Plots all 803 Lean modules across layers `0..53` (`Main.lean` at the apex, `New/*` proof pillars in cyan, `Lib/*` foundations in indigo).
   - Click any module (or hub preset such as `New.Reduction.MainInequality`, `New.UpperBound.Objects.Rows`, `New.Spanning.SecondMoment.SpanningTheorem`) to trigger an exact reverse-BFS **domino collapse cascade**, inspecting the shortest breakage chain to `riemannHypothesis` and `LFunction_eq_zero_re`.
2. **4-Layer Proof Spine & Interactive `star_inequality` Scale Lab**
   - Source-pinned walkthrough of the macroscopic architecture: **One-Sided Landau Criterion** ← **`star_inequality` (Twisted Lattice Covolume Squeeze)** ← **Theorems A, B, C**.
   - Interactive sliders demonstrating why theta-lift chain length $m \asymp \sqrt{x}$ and Theorem B spanning density $n/d \ge 1/2$ are mathematically necessary to pierce the $-1/2 + \varepsilon$ critical barrier.
3. **Human-Review Surface (38-Line TCB + Top 20 Hubs + 228-Citation Ledger)**
   - Inspect `Statements.lean` (16 lines, imports only `Mathlib`) and `Main.lean` (22 lines) verbatim, rank the Top 20 load-bearing hubs in `New/*`, and filter/search all 228 literature citations parsed from `REFERENCES.md`.
4. **Edition Anatomy (`grh` vs `grh-compact`)**
   - Side-by-side breakdown of where **364,297 lines** were compressed between the readable and compact editions.
5. **Source-Pinned Blueprint (`docs/BLUEPRINT.md`)**
   - Deterministically generated Markdown guide with every architectural claim anchored to exact `grh/src/...#L...` line numbers.

---

## Quick Start (Zero Dependencies)

```bash
# 1. Clone both grh-atlas and grh-lean side by side
git clone https://github.com/zhangcy122/grh-atlas.git

# 2. Rebuild the entire static observatory & blueprint from a local grh-lean checkout
cd grh-atlas
python3 -m grh_atlas build --source ../grh-lean --out docs

# 3. Inspect a single module's collapse wave from CLI
python3 -m grh_atlas collapse --source ../grh-lean New.Reduction.MainInequality

# 4. Print the human-review & citation summary
python3 -m grh_atlas audit --source ../grh-lean

# 5. Open docs/index.html directly in your browser (works both over HTTP and file://)
```

---

## Architecture

```text
grh_atlas/
├── indexer.py       # Pure-stdlib Lean 4 module, DAG depth, declaration & TCB parser
├── collapse.py      # Exact reverse-BFS collapse cascades & load-bearing bottleneck ranker
├── audit.py         # REFERENCES.md parser & source-pinned BLUEPRINT.md generator
├── edition_diff.py  # Quantitative grh vs grh-compact comparison
├── site_builder.py  # Compiles docs/index.html, docs/data/atlas.json & docs/data/atlas.js
└── cli.py           # CLI entry point (`python3 -m grh_atlas`)
```

---

## License

MIT License — see [LICENSE](LICENSE).
