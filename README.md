# GRH Atlas

**10-Act interactive visual documentary, live 3D 803-module collapse nebula, 1080p cinema video renderer, and source-pinned audit blueprint for the 477k-line Lean 4 proof of the Riemann Hypothesis & Generalized Riemann Hypothesis (GRH) by Levent Alpöge / Anthropic ([`lsernau/grh-lean`](https://github.com/lsernau/grh-lean)).**

[![Watch 10-Act Keynote](https://img.shields.io/badge/Live%2010--Act%20Story-GitHub%20Pages-f5c451?style=for-the-badge)](https://zhangcy122.github.io/grh-atlas/)
[![Deep Observatory](https://img.shields.io/badge/Deep%20Observatory-803%20Modules-38bdf8?style=for-the-badge)](https://zhangcy122.github.io/grh-atlas/observatory.html)
[![Download Chinese 1080p MP4](https://img.shields.io/badge/Download-中文小白%201080p%20MP4-fb7185?style=for-the-badge)](https://zhangcy122.github.io/grh-atlas/media/grh-atlas-cinema-zh-1080p.mp4)
[![Download English 1080p MP4](https://img.shields.io/badge/Download-English%201080p%20MP4-f97316?style=for-the-badge)](https://zhangcy122.github.io/grh-atlas/media/grh-atlas-cinema-1080p.mp4)
[![Download 3D Poster PNG](https://img.shields.io/badge/Download-3D%20Poster%20PNG-34d399?style=for-the-badge)](https://zhangcy122.github.io/grh-atlas/og-preview.png)
[![License: MIT](https://img.shields.io/badge/License-MIT-818cf8?style=for-the-badge)](LICENSE)

[![GRH Atlas Live 3D Proof Nebula](docs/og-preview.png)](https://zhangcy122.github.io/grh-atlas/)

---

## Why GRH Atlas?

The [`lsernau/grh-lean`](https://github.com/lsernau/grh-lean) repository (by Levent Alpöge & Anthropic/Claude) contains a machine-checked Lean 4 proof of the Riemann Hypothesis and the Generalized Riemann Hypothesis for all Dirichlet $L$-functions (`grh/` and `grh-compact/`), using only the three standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`). Yet its own README notes a central challenge:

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

1. **10-Act Interactive Documentary Story (`docs/index.html`)**
   - **🎬 Documentary Story Mode (default)** follows the real 167-year investigative arc — from Bernhard Riemann's 1859 8-page paper in Berlin to Levent Alpöge & Anthropic/Claude's 2026 477,124-line machine-checked proof — paired with forward-pulling cliffhanger subtitles and hands-on intuition labs: a live in-browser Sieve of Eratosthenes (*Prime Fair Coin-Flip ±√x Corridor*), an interactive *Cancel 10,000 from Both Sides* squeeze button, a *√x Paper-Stacking* slider, a 3D rotating 803-file collapse tower, an interactive *Why No $1M Prize Yet?* reviewer check, and 3 dinner-table takeaway cards.
   - **🎓 Expert Math Mode (one-click toggle)** switches seamlessly to full analytic number theory terminology (`star_inequality`, `mainAmount`, `Petersson`, `Selmer`, `p-adic Hodge`) with **EN / 中文 bilingual toggle**, **▶ Play 60s Cinema**, mobile touch-swipe responsiveness, and optional Web Audio harmonic synth.
2. **Deep Observatory Console (`docs/observatory.html`)**
   - Full 803-module search, domain filtering, 53-layer dependency collapse simulator with shareable URL deep links, verbatim 38-line TCB viewer, Top 20 load-bearing hubs, upstream `grh-lean` source anchors, and a bidirectional 228-citation audit index (`REFERENCES.md`).
3. **1080p MP4 Cinema Video Renderer (`python3 -m grh_atlas render-video`)**
   - Captures all 10 Acts at `1920×1080` and muxes a synthesized ambient stereo soundtrack into a broadcast-ready H.264 MP4 via `ffmpeg`.
4. **Source-Pinned Blueprint (`docs/BLUEPRINT.md`)**
   - Deterministically generated Markdown guide with every architectural claim anchored to exact `grh/src/...#L...` line numbers.

---

## For Mathematicians & Lean Reviewers

Jump straight into source-pinned inspection views (all shareable via `?tab=`, `?module=`, `?state=`, and `?cit=`):

| Audit Entrypoint | Direct Observatory Deep Link | What It Shows |
| :--- | :--- | :--- |
| **8 Uncompared Citations** | [`observatory.html?tab=audit&state=not_compared`](https://zhangcy122.github.io/grh-atlas/observatory.html?tab=audit&state=not_compared) | All 8 `not compared, no place given` entries in `REFERENCES.md`, sorted by downstream collapse blast radius with one-click DAG jumps & upstream GitHub links |
| **Highest-Impact Uncompared File** | [`observatory.html?module=Lib.Adelic.Reduction.FiniteVolume`](https://zhangcy122.github.io/grh-atlas/observatory.html?module=Lib.Adelic.Reduction.FiniteVolume) | Mahler–Godement compactness criterion (`Layer 31`, **320 / 803 modules = 39.85%** downstream collapse) with source `#L...` links, imports/dependents, and reverse-indexed citations |
| **A. Knapp (1986) Unpinned Ref** | [`observatory.html?module=Lib.DiscreteSeries.Holomorphic.HighestVectorExtension`](https://zhangcy122.github.io/grh-atlas/observatory.html?module=Lib.DiscreteSeries.Holomorphic.HighestVectorExtension) | Unpinned `A. Knapp (1986)` citation (`Layer 34`, **282 / 803 modules = 35.12%** collapse) directly anchored to upstream `grh-lean` |
| **38-Line TCB & Full Citation Index** | [`observatory.html?tab=audit`](https://zhangcy122.github.io/grh-atlas/observatory.html?tab=audit) | Verbatim `Statements.lean` + `Main.lean`, Top 20 `New/*` load-bearing hubs, and all 228 `REFERENCES.md` entries |
| **Heart of the Proof (`star_inequality`)** | [`observatory.html?module=New.Reduction.MainInequality`](https://zhangcy122.github.io/grh-atlas/observatory.html?module=New.Reduction.MainInequality) | Live reverse-BFS collapse trace up to `Main.lean` with line-anchored declarations |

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
├── indexer.py         # Pure-stdlib Lean 4 module, DAG depth, declaration & TCB parser
├── collapse.py        # Exact reverse-BFS collapse cascades & load-bearing bottleneck ranker
├── audit.py           # REFERENCES.md parser & source-pinned BLUEPRINT.md generator
├── edition_diff.py    # Quantitative grh vs grh-compact comparison
├── keynote_builder.py # 10-Act bilingual interactive documentary & 3D collapse nebula HTML builder
├── site_builder.py    # Compiles docs/index.html, observatory.html, robots.txt, sitemap.xml & atlas.json/js
├── video_renderer.py  # 1920x1080 MP4 cinema renderer & ambient harmonic audio synthesizer
└── cli.py             # CLI entry point (`python3 -m grh_atlas`)
```

---

## License

MIT License — see [LICENSE](LICENSE).
