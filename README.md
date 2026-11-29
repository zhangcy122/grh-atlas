# GRH Atlas

Static dependency viewer, reverse-BFS collapse simulator, and source-pinned audit guide for the 477,124-line Lean 4 proof of the Riemann Hypothesis and Generalized Riemann Hypothesis (GRH) by Levent Alpöge and Anthropic ([`lsernau/grh-lean`](https://github.com/lsernau/grh-lean)).

[![Guided Visual Walkthrough](https://img.shields.io/badge/Visual%20Walkthrough-GitHub%20Pages-f5c451?style=for-the-badge)](https://zhangcy122.github.io/grh-atlas/)
[![Observatory](https://img.shields.io/badge/Dependency%20Viewer-803%20Modules-38bdf8?style=for-the-badge)](https://zhangcy122.github.io/grh-atlas/observatory.html)
[![Download Chinese 1080p MP4](https://img.shields.io/badge/Download-中文%201080p%20MP4-fb7185?style=for-the-badge)](https://zhangcy122.github.io/grh-atlas/media/grh-atlas-cinema-zh-1080p.mp4)
[![Download English 1080p MP4](https://img.shields.io/badge/Download-English%201080p%20MP4-f97316?style=for-the-badge)](https://zhangcy122.github.io/grh-atlas/media/grh-atlas-cinema-1080p.mp4)
[![Download 3D Poster PNG](https://img.shields.io/badge/Download-3D%20Poster%20PNG-34d399?style=for-the-badge)](https://zhangcy122.github.io/grh-atlas/og-preview.png)
[![License: MIT](https://img.shields.io/badge/License-MIT-818cf8?style=for-the-badge)](LICENSE)

[![GRH Atlas 3D Dependency Map](docs/og-preview.png)](https://zhangcy122.github.io/grh-atlas/)

## Why GRH Atlas?

[`lsernau/grh-lean`](https://github.com/lsernau/grh-lean) (by Levent Alpöge and Anthropic/Claude) contains a machine-checked Lean 4 proof of the Riemann Hypothesis and the Generalized Riemann Hypothesis for Dirichlet $L$-functions (`grh/` and `grh-compact/`), using only the three standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`). Its README states the main review gap plainly:

> *"The proof has passed machine checks only... No mathematician has read it through, and no paper comes with it."*

Reading 477,124 lines across 803 Lean files and 23,132 formal declarations linearly is slow and hard to navigate. GRH Atlas parses the repository using only the Python standard library and outputs a static site (no backend) for tracing imports, checking the 38-line top-level boundary, and sorting `REFERENCES.md` entries by downstream impact.

## Measured Proof Snapshot (`grh-lean`)

| Metric | Measured Value |
| :--- | ---: |
| Lean 4 modules (`grh/src`) | 803 (100% reachable from `Main.lean`, 0 unreachable) |
| Import DAG depth | 53 layers (verified acyclic) |
| Total lines / non-blank lines | 477,124 / 432,527 |
| Formal declarations | 23,132 (`16,667` lemmas, `1,548` theorems, `3,313` defs, `559` structures/classes) |
| Trusted Computing Base (TCB) | 38 lines (`Statements.lean` + `Main.lean`, 12,556x amplification) |
| `sorry` / custom `axiom` count | 0 / 0 |
| `Lib -> New` reverse imports | 0 (strict one-way layering) |
| Edition compression (`grh` vs `grh-compact`) | 4.23x (`477,124` to `112,827` lines across `794` files) |
| Citation check (`REFERENCES.md`) | 66 / 228 exact-place confirmed, 162 need location pin, 122 unchecked files |

## What Is Included

1. **10-Section Visual Walkthrough (`docs/index.html`)**
   - Plain-language mode (default) walks from Bernhard Riemann's 1859 paper to the 2026 Lean 4 proof, with an in-browser Sieve of Eratosthenes (`±√x` error plot), an interactive `mainAmount` cancellation step, a `√x` chain-length slider, a 3D 803-file dependency collapse view, and a 38-line / 228-citation review check.
   - Expert mode switches to analytic number theory notation (`star_inequality`, `mainAmount`, `Petersson`, `Selmer`, `p-adic Hodge`) with an EN / 中文 toggle, 60-second auto-playback, mobile touch navigation, and optional Web Audio output.
2. **Dependency Viewer & Audit Console (`docs/observatory.html`)**
   - Full search across all 803 modules, domain filters, 53-layer reverse-BFS collapse simulation with shareable URL deep links, verbatim 38-line TCB viewer, Top 20 highest-impact modules, upstream `grh-lean` line links, and a bidirectional 228-citation index (`REFERENCES.md`).
3. **1080p MP4 Video Renderer (`python3 -m grh_atlas render-video`)**
   - Captures all 10 sections at `1920x1080` and muxes a synthesized stereo track into an H.264 MP4 via `ffmpeg`.
4. **Source-Pinned Blueprint (`docs/BLUEPRINT.md`)**
   - Deterministically generated Markdown summary linking each proof stage to exact `grh/src/...#L...` line numbers.

## For Mathematicians & Lean Reviewers

Direct links to source-pinned views (shareable via `?tab=`, `?module=`, `?state=`, and `?cit=`):

| Audit Entrypoint | Direct Observatory Deep Link | What It Shows |
| :--- | :--- | :--- |
| 8 Uncompared Citations | [`observatory.html?tab=audit&state=not_compared`](https://zhangcy122.github.io/grh-atlas/observatory.html?tab=audit&state=not_compared) | All 8 `not compared, no place given` entries in `REFERENCES.md`, sorted by downstream collapse reach with one-click DAG jumps and upstream GitHub links |
| Highest-Impact Uncompared File | [`observatory.html?module=Lib.Adelic.Reduction.FiniteVolume`](https://zhangcy122.github.io/grh-atlas/observatory.html?module=Lib.Adelic.Reduction.FiniteVolume) | Mahler-Godement compactness criterion (`Layer 31`, 320 / 803 modules = 39.85% downstream collapse) with source `#L...` links, imports/dependents, and reverse-indexed citations |
| A. Knapp (1986) Unpinned Ref | [`observatory.html?module=Lib.DiscreteSeries.Holomorphic.HighestVectorExtension`](https://zhangcy122.github.io/grh-atlas/observatory.html?module=Lib.DiscreteSeries.Holomorphic.HighestVectorExtension) | Unpinned `A. Knapp (1986)` citation (`Layer 34`, 282 / 803 modules = 35.12% collapse) linked to upstream `grh-lean` |
| 38-Line TCB & Full Citation Index | [`observatory.html?tab=audit`](https://zhangcy122.github.io/grh-atlas/observatory.html?tab=audit) | Verbatim `Statements.lean` + `Main.lean`, Top 20 `New/*` high-impact modules, and all 228 `REFERENCES.md` entries |
| Main Inequality (`star_inequality`) | [`observatory.html?module=New.Reduction.MainInequality`](https://zhangcy122.github.io/grh-atlas/observatory.html?module=New.Reduction.MainInequality) | Reverse-BFS collapse trace up to `Main.lean` with line-anchored declarations |

## Quick Start (Zero Dependencies)

```bash
# 1. Clone both grh-atlas and grh-lean side by side
git clone https://github.com/zhangcy122/grh-atlas.git

# 2. Rebuild the static site and blueprint from a local grh-lean checkout
cd grh-atlas
python3 -m grh_atlas build --source ../grh-lean --out docs

# 3. Inspect a single module's collapse wave from CLI
python3 -m grh_atlas collapse --source ../grh-lean New.Reduction.MainInequality

# 4. Print the human-review and citation summary
python3 -m grh_atlas audit --source ../grh-lean

# 5. Open docs/index.html directly in your browser (works over HTTP and file://)
```

## Architecture

```text
grh_atlas/
├── indexer.py         # Pure-stdlib Lean 4 module, DAG depth, declaration & TCB parser
├── collapse.py        # Reverse-BFS collapse cascades & high-impact bottleneck ranker
├── audit.py           # REFERENCES.md parser & source-pinned BLUEPRINT.md generator
├── edition_diff.py    # Quantitative grh vs grh-compact comparison
├── keynote_builder.py # 10-section bilingual walkthrough & 3D collapse map HTML builder
├── site_builder.py    # Compiles docs/index.html, observatory.html, robots.txt, sitemap.xml & atlas.json/js
├── video_renderer.py  # 1920x1080 MP4 renderer & ambient stereo audio synthesizer
└── cli.py             # CLI entry point (`python3 -m grh_atlas`)
```

## License

MIT License (see [LICENSE](LICENSE)).
