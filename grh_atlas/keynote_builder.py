"""Cinematic 10-Act 16:9 Interactive Keynote builder for GRH Atlas (`docs/index.html`).

Renders a full-bleed Apple Keynote x 3Blue1Brown visual storytelling experience with
live 60fps Canvas mathematical animations, a true 3D rotating 803-node proof nebula,
EN/ZH bilingual toggle, Play 60s Cinema auto-director mode, and Web Audio synthesis.
"""

from __future__ import annotations


def render_keynote_html() -> str:
    """Return the self-contained 10-Act Cinematic Keynote HTML (`docs/index.html`)."""
    return """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>GRH Atlas — 10-Act Visual Keynote for the 477k-Line Lean 4 Proof of GRH</title>
  <meta name="description" content="A 10-act cinematic interactive keynote & 3D proof observatory explaining the 477,124-line, 23,132-declaration Lean 4 proof of the Generalized Riemann Hypothesis." />
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%2303050c'/%3E%3Ccircle cx='32' cy='32' r='22' fill='none' stroke='%2338bdf8' stroke-width='2.5' opacity='0.55'/%3E%3Cpath d='M32 10l4.5 17.5L54 32l-17.5 4.5L32 54l-4.5-17.5L10 32l17.5-4.5z' fill='%23f5c451'/%3E%3C/svg%3E" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="https://zhangcy122.github.io/grh-atlas/" />
  <meta property="og:title" content="GRH Atlas — Inside the 477k-Line Lean 4 Proof of the Generalized Riemann Hypothesis" />
  <meta property="og:description" content="10-act interactive 3Blue1Brown-style visual keynote, live 3D 803-module collapse nebula, and source-pinned audit blueprint." />
  <meta property="og:image" content="https://zhangcy122.github.io/grh-atlas/og-preview.png" />
  <meta property="og:image:width" content="1280" />
  <meta property="og:image:height" content="640" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="GRH Atlas — Cinematic 10-Act Keynote for the 477k-Line Lean 4 GRH Proof" />
  <meta name="twitter:description" content="Watch how a 477,124-line Lean 4 proof squeezes the Generalized Riemann Hypothesis — then collapse its 3D proof galaxy live." />
  <meta name="twitter:image" content="https://zhangcy122.github.io/grh-atlas/og-preview.png" />
  <style>
    :root {
      --bg: #03050c;
      --panel: rgba(10, 15, 30, 0.72);
      --border: rgba(148, 163, 184, 0.16);
      --border-hi: rgba(245, 196, 81, 0.42);
      --text-0: #f8fafc;
      --text-1: #cbd5e1;
      --text-2: #94a3b8;
      --gold: #f5c451;
      --cyan: #38bdf8;
      --indigo: #818cf8;
      --emerald: #34d399;
      --crimson: #f43f5e;
      --sans: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Inter", "Segoe UI", Roboto, sans-serif;
      --serif: "Iowan Old Style", "Georgia", "Times New Roman", serif;
      --mono: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, monospace;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    html, body {
      width: 100%; height: 100%; overflow: hidden;
      background: radial-gradient(ellipse at 50% 20%, #0b142c 0%, var(--bg) 68%);
      color: var(--text-0); font-family: var(--sans);
      -webkit-font-smoothing: antialiased; user-select: none;
    }
    canvas#bg-stars {
      position: fixed; inset: 0; width: 100%; height: 100%; z-index: 0; pointer-events: none;
    }

    /* Top Chrome */
    .topbar {
      position: fixed; top: 0; left: 0; right: 0; z-index: 40;
      display: flex; justify-content: space-between; align-items: center;
      padding: 16px 28px;
      background: linear-gradient(180deg, rgba(3,5,12,0.88) 0%, rgba(3,5,12,0) 100%);
    }
    .brand {
      display: inline-flex; align-items: center; gap: 10px;
      font-family: var(--mono); font-size: 12px; letter-spacing: 0.18em; font-weight: 700;
      color: var(--gold); text-transform: uppercase;
    }
    .brand-orb {
      width: 10px; height: 10px; border-radius: 50%; background: var(--gold);
      box-shadow: 0 0 14px var(--gold), 0 0 28px rgba(245,196,81,0.5);
    }
    .top-controls { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
    .pill {
      display: inline-flex; align-items: center; gap: 6px; padding: 7px 13px;
      border-radius: 999px; font-size: 12px; font-weight: 600; cursor: pointer;
      background: rgba(15, 23, 42, 0.72); border: 1px solid var(--border);
      color: var(--text-1); backdrop-filter: blur(12px); text-decoration: none;
      transition: all 0.18s ease;
    }
    .pill:hover { border-color: rgba(56,189,248,0.55); color: #fff; background: rgba(30,41,59,0.85); }
    .pill-gold {
      background: linear-gradient(135deg, rgba(245,196,81,0.22), rgba(56,189,248,0.16));
      border-color: rgba(245,196,81,0.55); color: #fef08a;
    }
    .pill-gold.playing {
      background: rgba(244,63,94,0.22); border-color: rgba(244,63,94,0.65); color: #fecdd3;
    }

    /* Slide Stage */
    .deck { position: relative; width: 100vw; height: 100vh; z-index: 10; }
    .slide {
      position: absolute; inset: 0;
      display: flex; align-items: center; justify-content: center;
      padding: 76px 5vw 86px;
      opacity: 0; pointer-events: none;
      transform: translateY(22px) scale(0.985);
      transition: opacity 0.65s cubic-bezier(0.22, 1, 0.36, 1), transform 0.7s cubic-bezier(0.22, 1, 0.36, 1);
    }
    .slide.active {
      opacity: 1; pointer-events: auto; transform: translateY(0) scale(1);
    }
    .stage-grid {
      width: 100%; max-width: 1380px; height: 100%; max-height: 760px;
      display: grid; grid-template-columns: 1.02fr 1.18fr; gap: 40px; align-items: center;
    }
    .stage-center {
      width: 100%; max-width: 1320px; height: 100%; max-height: 760px;
      display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center;
      position: relative;
    }
    @media (max-width: 960px) {
      .stage-grid { grid-template-columns: 1fr; gap: 18px; overflow-y: auto; }
      .slide { padding: 68px 20px 80px; }
    }

    /* Typography */
    .act-tag {
      font-family: var(--mono); font-size: 11.5px; letter-spacing: 0.2em; text-transform: uppercase;
      color: var(--gold); margin-bottom: 12px; display: inline-flex; align-items: center; gap: 8px;
    }
    .act-tag::before {
      content: ""; width: 22px; height: 1.5px; background: var(--gold); display: inline-block;
    }
    .headline {
      font-size: clamp(32px, 4.4vw, 62px); font-weight: 800; line-height: 1.07;
      letter-spacing: -0.035em;
      background: linear-gradient(120deg, #ffffff 18%, #bae6fd 62%, #f5c451 100%);
      -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    }
    .headline-sm {
      font-size: clamp(26px, 3.2vw, 44px); font-weight: 800; line-height: 1.12;
      letter-spacing: -0.03em; color: #fff;
    }
    .lead {
      font-size: clamp(14.5px, 1.35vw, 18.5px); color: var(--text-1); line-height: 1.65;
      margin-top: 16px; max-width: 580px;
    }
    .math-plaque {
      margin-top: 20px; padding: 14px 18px; border-radius: 12px;
      background: rgba(5, 10, 24, 0.84); border: 1px solid rgba(56,189,248,0.28);
      font-family: var(--mono); font-size: clamp(12px, 1.1vw, 14.5px); color: #e0f2fe;
      box-shadow: 0 12px 32px rgba(0,0,0,0.42);
    }
    .math-plaque strong { color: var(--gold); }
    .cite-pin {
      margin-top: 12px; font-family: var(--mono); font-size: 11.5px; color: var(--text-2);
    }
    .cite-pin code { color: var(--cyan); }

    /* Visual Frames */
    .viz-frame {
      position: relative; width: 100%; height: 100%; min-height: 360px; max-height: 600px;
      border-radius: 18px; overflow: hidden;
      background: radial-gradient(circle at 50% 35%, rgba(16, 28, 58, 0.68) 0%, rgba(4, 7, 16, 0.92) 78%);
      border: 1px solid rgba(148, 163, 184, 0.2);
      box-shadow: 0 28px 80px rgba(0, 0, 0, 0.65), inset 0 1px 0 rgba(255,255,255,0.06);
    }
    .viz-frame canvas { width: 100%; height: 100%; display: block; }
    .viz-caption {
      position: absolute; bottom: 12px; left: 16px; right: 16px;
      display: flex; justify-content: space-between; align-items: center; gap: 10px;
      font-family: var(--mono); font-size: 11px; color: var(--text-2); pointer-events: none;
    }

    /* Act 1 Hero Overlay */
    .hero-canvas-bg {
      position: absolute; inset: 0; width: 100%; height: 100%; z-index: 0; border-radius: 22px;
      overflow: hidden; border: 1px solid rgba(245,196,81,0.18);
      background: radial-gradient(circle at 50% 50%, rgba(15,28,62,0.52) 0%, rgba(3,5,12,0.92) 75%);
    }
    .hero-canvas-bg canvas { width: 100%; height: 100%; display: block; }
    .hero-foreground {
      position: relative; z-index: 2; padding: 28px 36px; border-radius: 20px;
      background: radial-gradient(circle, rgba(3,5,12,0.74) 0%, rgba(3,5,12,0.28) 100%);
      backdrop-filter: blur(4px); max-width: 960px;
    }
    .hero-metrics {
      display: flex; justify-content: center; flex-wrap: wrap; gap: 28px; margin-top: 26px;
    }
    .hm-item .v { font-size: clamp(22px, 2.6vw, 34px); font-weight: 800; font-family: var(--mono); }
    .hm-item .k { font-size: 11px; font-family: var(--mono); letter-spacing: 0.12em; text-transform: uppercase; color: var(--text-2); margin-top: 2px; }

    /* Triptych (Act 6) */
    .triptych {
      width: 100%; display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; margin-top: 22px;
    }
    @media (max-width: 960px) { .triptych { grid-template-columns: 1fr; } }
    .titan-card {
      background: rgba(9, 14, 28, 0.86); border: 1px solid var(--border); border-radius: 16px;
      padding: 16px; display: flex; flex-direction: column; text-align: left; gap: 10px;
    }
    .titan-viz { height: 220px; border-radius: 11px; overflow: hidden; background: #040712; border: 1px solid rgba(148,163,184,0.12); }
    .titan-viz canvas { width: 100%; height: 100%; display: block; }
    .titan-title { font-size: 16px; font-weight: 700; color: #fff; }
    .titan-sub { font-size: 12.5px; color: var(--text-2); line-height: 1.5; }

    /* Interactive Controls on Slides */
    .slider-panel {
      margin-top: 18px; padding: 14px 16px; border-radius: 12px;
      background: rgba(7, 12, 26, 0.86); border: 1px solid rgba(56,189,248,0.3);
    }
    .slider-row { display: flex; justify-content: space-between; font-family: var(--mono); font-size: 12.5px; margin-bottom: 6px; }
    input[type="range"] { width: 100%; accent-color: var(--gold); cursor: pointer; }
    .preset-row { display: flex; flex-wrap: wrap; gap: 7px; margin-top: 16px; }
    .p-chip {
      font-family: var(--mono); font-size: 11.5px; padding: 6px 11px; border-radius: 999px;
      background: rgba(15, 23, 42, 0.85); border: 1px solid var(--border); color: var(--text-1);
      cursor: pointer; transition: all 0.16s;
    }
    .p-chip:hover, .p-chip.active {
      border-color: var(--crimson); background: rgba(244,63,94,0.22); color: #fff;
      box-shadow: 0 0 16px rgba(244,63,94,0.28);
    }
    .tcb-pre {
      background: rgba(4, 7, 16, 0.92); border: 1px solid rgba(52,211,153,0.32);
      border-radius: 14px; padding: 16px; font-family: var(--mono); font-size: 12px;
      line-height: 1.55; color: #e2e8f0; text-align: left; overflow-x: auto; max-height: 320px;
      margin-top: 14px;
    }

    /* Act 10 CTA */
    .cta-row { display: flex; flex-wrap: wrap; justify-content: center; gap: 14px; margin-top: 30px; }
    .cta-btn {
      padding: 14px 24px; border-radius: 12px; font-size: 14.5px; font-weight: 700;
      text-decoration: none; cursor: pointer; border: 1px solid var(--border);
      background: rgba(15, 23, 42, 0.85); color: #fff; transition: all 0.18s;
      display: inline-flex; align-items: center; gap: 8px;
    }
    .cta-btn:hover { transform: translateY(-2px); border-color: var(--cyan); }
    .cta-primary {
      background: linear-gradient(135deg, #f5c451, #fb923c); color: #050811; border: none;
      box-shadow: 0 10px 34px rgba(245,196,81,0.32);
    }
    .cta-primary:hover { filter: brightness(1.08); }
    .cta-cyan {
      background: linear-gradient(135deg, rgba(56,189,248,0.25), rgba(129,140,248,0.28));
      border-color: rgba(56,189,248,0.65); color: #e0f2fe;
    }

    /* Bottom Director Rail */
    .director-bar {
      position: fixed; bottom: 0; left: 0; right: 0; z-index: 40;
      padding: 14px 28px 18px;
      background: linear-gradient(0deg, rgba(3,5,12,0.92) 0%, rgba(3,5,12,0) 100%);
      display: flex; align-items: center; gap: 16px;
    }
    .nav-btn {
      width: 36px; height: 36px; border-radius: 50%; border: 1px solid var(--border);
      background: rgba(15, 23, 42, 0.8); color: #fff; cursor: pointer; font-size: 15px;
      display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;
      transition: all 0.15s;
    }
    .nav-btn:hover { border-color: var(--gold); color: var(--gold); }
    .segments { flex: 1; display: grid; grid-template-columns: repeat(10, 1fr); gap: 6px; }
    .seg {
      height: 5px; border-radius: 999px; background: rgba(148, 163, 184, 0.22);
      overflow: hidden; cursor: pointer; position: relative;
    }
    .seg-fill {
      height: 100%; width: 0%; background: linear-gradient(90deg, var(--cyan), var(--gold));
      border-radius: 999px; transition: width 0.25s linear;
    }
    .seg.done .seg-fill { width: 100%; }
    .act-counter {
      font-family: var(--mono); font-size: 12px; color: var(--text-2); min-width: 58px; text-align: right;
    }
  </style>
</head>
<body>
  <canvas id="bg-stars"></canvas>

  <header class="topbar">
    <div class="brand"><span class="brand-orb"></span> GRH ATLAS · CINEMA KEYNOTE</div>
    <div class="top-controls">
      <button class="pill" id="btn-lang">中文 / EN</button>
      <button class="pill" id="btn-sound">🔇 Sound Off</button>
      <button class="pill pill-gold" id="btn-cinema">▶ Play 60s Cinema</button>
      <a class="pill" href="media/grh-atlas-cinema-1080p.mp4" download="grh-atlas-cinema-1080p.mp4" data-i18n="btn_dl_mp4">⬇ 1080p MP4</a>
      <a class="pill" href="observatory.html">Deep Observatory ↗</a>
    </div>
  </header>

  <main class="deck" id="deck">
    <!-- ACT 1: THE CRITICAL LINE AWAKENS -->
    <section class="slide active" data-act="0">
      <div class="stage-center">
        <div class="hero-canvas-bg"><canvas id="c-act0"></canvas></div>
        <div class="hero-foreground">
          <div class="act-tag" data-i18n="a1_tag">ACT 01 · THE CRITICAL LINE</div>
          <h1 class="headline" data-i18n="a1_h1">477,124 Lines.<br/>Zero Human Readers.</h1>
          <p class="lead" style="margin:16px auto 0;" data-i18n="a1_p">
            A machine-checked Lean 4 proof of the Generalized Riemann Hypothesis — built on 803 files, 53 layers, and 23,132 declarations, using only the 3 standard axioms. Let's fly inside it in 60 seconds.
          </p>
          <div class="hero-metrics">
            <div class="hm-item"><div class="v" style="color:var(--gold)">803</div><div class="k" data-i18n="m_files">LEAN 4 FILES</div></div>
            <div class="hm-item"><div class="v" style="color:var(--cyan)" id="hm-decls">23,132</div><div class="k" data-i18n="m_decls">DECLARATIONS</div></div>
            <div class="hm-item"><div class="v" style="color:var(--emerald)">0</div><div class="k" data-i18n="m_sorry">SORRY / AXIOMS</div></div>
            <div class="hm-item"><div class="v" style="color:var(--indigo)">53</div><div class="k" data-i18n="m_depth">DAG LAYERS</div></div>
          </div>
        </div>
      </div>
    </section>

    <!-- ACT 2: THE 12,556x TRUST PYRAMID -->
    <section class="slide" data-act="1">
      <div class="stage-grid">
        <div>
          <div class="act-tag" data-i18n="a2_tag">ACT 02 · THE 12,556× TRUST PYRAMID</div>
          <h2 class="headline-sm" data-i18n="a2_h1">38 Lines You Trust.<br/>477,124 Lines Underneath.</h2>
          <p class="lead" data-i18n="a2_p">
            <code>Statements.lean</code> (16 lines, importing <em>only</em> Mathlib) and <code>Main.lean</code> (22 lines) sit at Layer 0. Beneath them lies a strictly acyclic pyramid: 306 files of the new proof (<code>New/*</code>) standing atop 495 background library files (<code>Lib/*</code>) with <strong>zero reverse imports</strong>.
          </p>
          <div class="math-plaque">
            <strong>TCB Amplification:</strong> 38 lines → 477,124 lines (<strong>12,556×</strong>)<br/>
            <strong>Axioms:</strong> [propext, Classical.choice, Quot.sound] · <strong>Lib → New:</strong> 0
          </div>
          <div class="cite-pin">Source anchor: <code>grh/src/Statements.lean#L1-L16</code> · <code>grh/src/Main.lean#L1-L22</code></div>
        </div>
        <div class="viz-frame">
          <canvas id="c-act1"></canvas>
          <div class="viz-caption"><span>LIVE 803-MODULE PYRAMID · LAYER 0 → 53</span><span>GOLD: TCB · CYAN: NEW · INDIGO: LIB</span></div>
        </div>
      </div>
    </section>

    <!-- ACT 3: LANDAU'S ONE-SIDED TRAP -->
    <section class="slide" data-act="2">
      <div class="stage-grid">
        <div>
          <div class="act-tag" data-i18n="a3_tag">ACT 03 · THE PARADIGM TWIST</div>
          <h2 class="headline-sm" data-i18n="a3_h1">Don't Chase Zeros.<br/>Crush One Side of Primes.</h2>
          <p class="lead" data-i18n="a3_p">
            Classical analytic number theory battles zero-free regions directly. This proof flips the board: prove a <strong>one-sided upper bound</strong> on a weighted prime remainder <code>R_{q₀}(x) ≤ x^(-1/2 + ε)</code>. Pick a quadratic twist <code>d</code> with no box zeros, and <strong>Landau's lemma</strong> annihilates every zero with <code>Re(s) &gt; 1/2</code>.
          </p>
          <div class="math-plaque">
            R<sub>q₀</sub>(x) ≤ x<sup>−1/2 + ε</sup> &nbsp;⟹&nbsp; <strong>∀ χ, ∀ Re(ρ) &gt; 1/2: L(ρ, χ) ≠ 0</strong>
          </div>
          <div class="cite-pin">Source anchor: <code>New/Reduction/OneSidedBound.lean#L239</code> · <code>New/Reduction/Zeros/Criterion.lean#L37</code></div>
        </div>
        <div class="viz-frame">
          <canvas id="c-act2"></canvas>
          <div class="viz-caption"><span>ONE-SIDED ENVELOPE R(x) ≤ x^(-1/2+ε)</span><span>LANDAU ZERO REPULSION IN Re(s) &gt; 1/2</span></div>
        </div>
      </div>
    </section>

    <!-- ACT 4: THE HEART — STAR INEQUALITY SQUEEZE -->
    <section class="slide" data-act="3">
      <div class="stage-grid">
        <div>
          <div class="act-tag" data-i18n="a4_tag">ACT 04 · THE HEART OF THE PROOF</div>
          <h2 class="headline-sm" data-i18n="a4_h1">Squeeze a Lattice Volume.<br/>Watch the Main Term Vanish.</h2>
          <p class="lead" data-i18n="a4_p">
            Inside <code>star_inequality</code>, the prime remainder is encoded into a <strong>twisted lattice</strong> of unitary automorphic forms. Theorem C pushes the covolume <em>up</em> from below; Theorems A + B press it <em>down</em> from above. The giant <code>mainAmount</code> cancels identically in a flash — leaving the prime remainder trapped.
          </p>
          <div class="math-plaque">
            <span style="color:var(--gold)">mainAmount − 3·loss</span> ≤ (V + 2δ)/d ≤ <span style="color:var(--cyan)">mainAmount − (n/d)·m·rem</span><br/>
            ⟹ &nbsp;<strong>m · totalRemainder ≤ f · a · log⁵ b</strong>
          </div>
          <div class="cite-pin">Source anchor: <code>New/Reduction/MainInequality.lean#L87</code></div>
        </div>
        <div class="viz-frame">
          <canvas id="c-act3"></canvas>
          <div class="viz-caption"><span>TWISTED LATTICE COVOLUME SQUEEZE</span><span>MAINAMOUNT CANCELLATION FLASH</span></div>
        </div>
      </div>
    </section>

    <!-- ACT 5: THETA LIFT CHAIN m ~ sqrt(x) -->
    <section class="slide" data-act="4">
      <div class="stage-grid">
        <div>
          <div class="act-tag" data-i18n="a5_tag">ACT 05 · WHY THE EXPONENT IS -1/2</div>
          <h2 class="headline-sm" data-i18n="a5_h1">A Chain of m ≈ √x<br/>Theta Lifts Pierces the Barrier.</h2>
          <p class="lead" data-i18n="a5_p">
            Dividing <code>m · rem ≤ f · a · log⁵ b</code> by <code>m</code> puts <code>√x</code> directly in the denominator — delivering the exact Riemann Hypothesis exponent <code>x^(-1/2 + 6ε)</code>. Drag the chain exponent <code>α</code> below to test it live.
          </p>
          <div class="slider-panel">
            <div class="slider-row">
              <span>Theta-Lift Chain Length: <strong>m = x<sup>α</sup></strong></span>
              <span id="k-alpha-val" style="color:var(--gold);font-weight:700;">α = 0.50 (√x)</span>
            </div>
            <input type="range" id="k-alpha-slider" min="0.00" max="0.60" step="0.01" value="0.50" />
            <div id="k-alpha-verdict" style="font-family:var(--mono);font-size:12px;margin-top:8px;color:var(--emerald);"></div>
          </div>
          <div class="cite-pin">Source anchor: <code>New/Reduction/OneSidedBound.lean#L33</code> · <code>New/UpperBound/Seesaw/SeesawIdentity.lean</code></div>
        </div>
        <div class="viz-frame">
          <canvas id="c-act4"></canvas>
          <div class="viz-caption"><span>UNITARY LIFT CHAIN Y₀ → Y₁ → ... → Yₘ</span><span>ITERATED SEESAW DUALITY</span></div>
        </div>
      </div>
    </section>

    <!-- ACT 6: THE THREE TITANS (A, B, C) -->
    <section class="slide" data-act="5">
      <div class="stage-center" style="align-items:stretch;text-align:left;">
        <div style="display:flex;justify-content:space-between;align-items:flex-end;flex-wrap:wrap;gap:12px;">
          <div>
            <div class="act-tag" data-i18n="a6_tag">ACT 06 · THE THREE PILLARS</div>
            <h2 class="headline-sm" data-i18n="a6_h1">Three Massive Engines Powering One Inequality.</h2>
          </div>
          <div class="cite-pin" style="margin:0;"><code>New/UpperBound</code> · <code>New/Spanning</code> · <code>New/Determinant + Congruences</code></div>
        </div>
        <div class="triptych">
          <div class="titan-card">
            <div class="titan-viz"><canvas id="c-act5a"></canvas></div>
            <div class="titan-title" style="color:var(--cyan)" data-i18n="tA_title">Theorem A · Short Forms (47.7k LOC)</div>
            <div class="titan-sub" data-i18n="tA_sub">Iterated seesaw identity + high-order theta derivatives: archimedean jet bounds minus p-adic divisibility gains inject <code>−m·rem</code> into the upper bound.</div>
          </div>
          <div class="titan-card">
            <div class="titan-viz"><canvas id="c-act5b"></canvas></div>
            <div class="titan-title" style="color:var(--emerald)" data-i18n="tB_title">Theorem B · Enough Forms (59.2k LOC)</div>
            <div class="titan-sub" data-i18n="tB_sub">Largest proof folder: Petersson second-moment Bessel unfolding proves few Poincaré translates span ≥ (1 − 4/b²)d of target forms.</div>
          </div>
          <div class="titan-card">
            <div class="titan-viz"><canvas id="c-act5c"></canvas></div>
            <div class="titan-title" style="color:var(--gold)" data-i18n="tC_title">Theorem C · Long Forms (73.8k LOC)</div>
            <div class="titan-sub" data-i18n="tC_sub">m² exchange squares decompose the determinant into single-lift Hecke L-values, with Galois reps, Selmer bounds &amp; p-adic Hodge theory controlling denominators.</div>
          </div>
        </div>
      </div>
    </section>

    <!-- ACT 7: 3D ROTATING PROOF NEBULA & LIVE COLLAPSE -->
    <section class="slide" data-act="6">
      <div class="stage-grid" style="grid-template-columns: 0.88fr 1.32fr;">
        <div>
          <div class="act-tag" data-i18n="a7_tag">ACT 07 · LIVE 3D PROOF NEBULA</div>
          <h2 class="headline-sm" data-i18n="a7_h1">Pull One Pillar.<br/>Watch GRH Collapse in 3D.</h2>
          <p class="lead" data-i18n="a7_p">
            Every single dot is a real Lean 4 file from <code>grh/src</code> orbiting in 3D by DAG layer. Click any bottleneck below to fire a real reverse-BFS collapse shockwave straight up to <code>Main.lean</code>.
          </p>
          <div class="preset-row" id="nebula-presets">
            <button class="p-chip active" data-mod="New.UpperBound.Objects.Rows">UpperBound.Rows</button>
            <button class="p-chip" data-mod="New.Reduction.MainInequality">star_inequality</button>
            <button class="p-chip" data-mod="New.Spanning.SecondMoment.SpanningTheorem">Theorem B</button>
            <button class="p-chip" data-mod="New.Determinant.Twist.LongForms">Theorem C</button>
            <button class="p-chip" data-mod="Lib.Base">Lib.Base</button>
          </div>
          <div class="math-plaque" id="nebula-readout" style="border-color:rgba(244,63,94,0.45);">
            Loading 3D collapse telemetry...
          </div>
        </div>
        <div class="viz-frame" style="max-height:640px;">
          <canvas id="c-act6"></canvas>
          <div class="viz-caption"><span>TRUE 3D PERSPECTIVE · 803 REAL MODULES · 1,733 EDGES</span><span>GOLD BOLT = SHORTEST FAILURE CHAIN TO MAIN.LEAN</span></div>
        </div>
      </div>
    </section>

    <!-- ACT 8: 4.23x EDITION COMPRESSION -->
    <section class="slide" data-act="7">
      <div class="stage-grid">
        <div>
          <div class="act-tag" data-i18n="a8_tag">ACT 08 · AI PROOF EVOLUTION</div>
          <h2 class="headline-sm" data-i18n="a8_h1">Same 5 Theorems.<br/>Compressed 4.23× Smaller.</h2>
          <p class="lead" data-i18n="a8_p">
            The repository ships two complete Lean 4 proofs of the exact same theorems: the readable <code>grh/</code> edition (477,124 lines) and <code>grh-compact/</code> (112,827 lines) — eliminating <strong>364,297 lines</strong> while preserving zero <code>sorry</code> and identical axioms.
          </p>
          <div class="math-plaque">
            <code>grh/</code>: 803 files · <strong>477,124 LOC</strong><br/>
            <code>grh-compact/</code>: 794 files · <strong style="color:var(--emerald)">112,827 LOC (4.23× compression)</strong>
          </div>
        </div>
        <div class="viz-frame">
          <canvas id="c-act7"></canvas>
          <div class="viz-caption"><span>REAL-TIME PARTICLE COMPRESSION MORPH</span><span>364,297 LINES ELIMINATED · 5 THEOREMS INVARIANT</span></div>
        </div>
      </div>
    </section>

    <!-- ACT 9: THE OPEN CALL TO HUMAN MATHEMATICIANS -->
    <section class="slide" data-act="8">
      <div class="stage-grid">
        <div>
          <div class="act-tag" data-i18n="a9_tag">ACT 09 · THE HUMAN-REVIEW CHALLENGE</div>
          <h2 class="headline-sm" data-i18n="a9_h1">You Don't Need to Read 477k Lines to Audit It.</h2>
          <p class="lead" data-i18n="a9_p">
            Lean's kernel checks internal logic; humans must verify two boundaries: the <strong>38-line TCB</strong> (do the definitions match mathematical ζ and L?) and the <strong>literature citations</strong> (only 66 of 228 checked entries in <code>REFERENCES.md</code> have exact theorem/page pins, plus 122 unchecked files).
          </p>
          <pre class="tcb-pre" id="k-tcb-code"></pre>
        </div>
        <div class="viz-frame">
          <canvas id="c-act8"></canvas>
          <div class="viz-caption"><span>REFERENCES.MD AUDIT RING (228 CHECKED + 122 UNCHECKED)</span><span>66 EXACT-PLACE CONFIRMED · 162 OPEN</span></div>
        </div>
      </div>
    </section>

    <!-- ACT 10: ENTER THE OBSERVATORY -->
    <section class="slide" data-act="9">
      <div class="stage-center">
        <div class="hero-canvas-bg"><canvas id="c-act9"></canvas></div>
        <div class="hero-foreground">
          <div class="act-tag" data-i18n="a10_tag">ACT 10 · EXPLORE THE LIVING PROOF</div>
          <h2 class="headline" data-i18n="a10_h1">Step Inside the 803-File Observatory.</h2>
          <p class="lead" style="margin:16px auto 0;" data-i18n="a10_p">
            Search all 803 Lean modules &amp; 23,132 declarations, fire custom collapse waves, audit all 228 citations, or read the source-pinned architectural blueprint.
          </p>
          <div class="cta-row">
            <button class="cta-btn cta-primary" id="btn-replay">▶ Replay 60s Cinema</button>
            <a class="cta-btn cta-cyan" href="observatory.html">Launch Deep Observatory →</a>
            <a class="cta-btn" href="media/grh-atlas-cinema-1080p.mp4" download="grh-atlas-cinema-1080p.mp4" data-i18n="cta_dl_mp4">⬇ Download 1080p MP4</a>
            <a class="cta-btn" href="og-preview.png" download="grh-atlas-3d-nebula.png" data-i18n="cta_dl_png">⬇ Download 3D Poster PNG</a>
            <a class="cta-btn" href="BLUEPRINT.md" target="_blank" rel="noopener">Source-Pinned Blueprint</a>
            <a class="cta-btn" href="https://github.com/zhangcy122/grh-atlas" target="_blank" rel="noopener">★ Star on GitHub</a>
          </div>
        </div>
      </div>
    </section>
  </main>

  <footer class="director-bar">
    <button class="nav-btn" id="btn-prev" aria-label="Previous Act">←</button>
    <div class="segments" id="segments"></div>
    <div class="act-counter" id="act-counter">01 / 10</div>
    <button class="nav-btn" id="btn-next" aria-label="Next Act">→</button>
  </footer>

  <script src="data/atlas.js"></script>
  <script>
  (async function() {
    let DATA = window.GRH_ATLAS_DATA;
    if (!DATA) {
      const res = await fetch('data/atlas.json');
      DATA = await res.json();
    }
    const { meta, nodes, edges, audit, editions } = DATA;
    const idToIdx = new Map();
    nodes.forEach((n, i) => idToIdx.set(n.id, i));
    const revAdj = Array.from({ length: nodes.length }, () => []);
    for (const [u, v] of edges) revAdj[v].push(u);

    function runCollapse(targetIdx) {
      const dist = new Int32Array(nodes.length).fill(-1);
      const parent = new Int32Array(nodes.length).fill(-1);
      const q = [targetIdx];
      dist[targetIdx] = 0;
      let h = 0, maxW = 0;
      while (h < q.length) {
        const c = q[h++], d = dist[c];
        if (d > maxW) maxW = d;
        for (const nx of revAdj[c]) {
          if (dist[nx] === -1) { dist[nx] = d + 1; parent[nx] = c; q.push(nx); }
        }
      }
      const mainIdx = idToIdx.get('Main');
      const path = [];
      if (mainIdx !== undefined && dist[mainIdx] !== -1) {
        let cur = mainIdx;
        while (cur !== -1) { path.push(cur); cur = parent[cur]; }
        path.reverse();
      }
      return { dist, count: q.length, pct: (100 * q.length / nodes.length).toFixed(2), maxW, path };
    }

    document.getElementById('hm-decls').textContent = meta.total_declarations.toLocaleString();
    document.getElementById('k-tcb-code').textContent = (meta.tcb_snippets['Statements.lean'] || '').trim();

    // Bilingual i18n dictionary
    const I18N = {
      en: {
        a1_tag: 'ACT 01 · THE CRITICAL LINE',
        a1_h1: '477,124 Lines.<br/>Zero Human Readers.',
        a1_p: "A machine-checked Lean 4 proof of the Generalized Riemann Hypothesis — 803 files, 53 layers, 23,132 declarations, using only 3 standard axioms. Let's fly inside it in 60 seconds.",
        m_files: 'LEAN 4 FILES', m_decls: 'DECLARATIONS', m_sorry: 'SORRY / AXIOMS', m_depth: 'DAG LAYERS',
        a2_tag: 'ACT 02 · THE 12,556× TRUST PYRAMID',
        a2_h1: '38 Lines You Trust.<br/>477,124 Lines Underneath.',
        a2_p: '<code>Statements.lean</code> (16 lines, importing <em>only</em> Mathlib) and <code>Main.lean</code> (22 lines) sit at Layer 0. Beneath them lies a strictly acyclic pyramid: 306 files of the new proof (<code>New/*</code>) atop 495 background files (<code>Lib/*</code>) with <strong>zero reverse imports</strong>.',
        a3_tag: 'ACT 03 · THE PARADIGM TWIST',
        a3_h1: "Don't Chase Zeros.<br/>Crush One Side of Primes.",
        a3_p: 'Classical analytic number theory battles zero-free regions directly. This proof flips the board: establish a <strong>one-sided upper bound</strong> <code>R_{q₀}(x) ≤ x^(-1/2 + ε)</code>, choose a quadratic twist <code>d</code>, and <strong>Landau’s lemma</strong> eliminates every zero in <code>Re(s) &gt; 1/2</code>.',
        a4_tag: 'ACT 04 · THE HEART OF THE PROOF',
        a4_h1: 'Squeeze a Lattice Volume.<br/>Watch the Main Term Vanish.',
        a4_p: 'Inside <code>star_inequality</code>, the prime remainder is encoded into a <strong>twisted lattice</strong> of unitary automorphic forms. Theorem C pushes the covolume <em>up</em>; Theorems A + B press it <em>down</em>. The giant <code>mainAmount</code> cancels identically in a flash.',
        a5_tag: 'ACT 05 · WHY THE EXPONENT IS -1/2',
        a5_h1: 'A Chain of m ≈ √x<br/>Theta Lifts Pierces the Barrier.',
        a5_p: 'Dividing <code>m · rem ≤ f · a · log⁵ b</code> by <code>m</code> puts <code>√x</code> straight into the denominator — yielding the exact Riemann Hypothesis exponent <code>x^(-1/2 + 6ε)</code>. Drag α below to break or hold the barrier.',
        a6_tag: 'ACT 06 · THE THREE PILLARS',
        a6_h1: 'Three Massive Engines Powering One Inequality.',
        tA_title: 'Theorem A · Short Forms (47.7k LOC)',
        tA_sub: 'Iterated seesaw identity + high-order theta derivatives: archimedean bounds minus p-adic divisibility gains inject <code>−m·rem</code> into the upper bound.',
        tB_title: 'Theorem B · Enough Forms (59.2k LOC)',
        tB_sub: 'Largest proof folder: Petersson second-moment Bessel unfolding proves few Poincaré translates span ≥ (1 − 4/b²)d of target forms.',
        tC_title: 'Theorem C · Long Forms (73.8k LOC)',
        tC_sub: 'm² exchange squares decompose the determinant into Hecke L-values, with Galois reps, Selmer bounds & p-adic Hodge theory controlling denominators.',
        a7_tag: 'ACT 07 · LIVE 3D PROOF NEBULA',
        a7_h1: 'Pull One Pillar.<br/>Watch GRH Collapse in 3D.',
        a7_p: 'Every glowing star is a real Lean 4 file from <code>grh/src</code> orbiting in 3D by DAG layer. Click any bottleneck below to fire a live reverse-BFS shockwave straight into <code>Main.lean</code>.',
        a8_tag: 'ACT 08 · AI PROOF EVOLUTION',
        a8_h1: 'Same 5 Theorems.<br/>Compressed 4.23× Smaller.',
        a8_p: 'The repository ships two complete Lean 4 proofs of the same five theorems: readable <code>grh/</code> (477,124 lines) and <code>grh-compact/</code> (112,827 lines) — saving <strong>364,297 lines</strong> with zero <code>sorry</code>.',
        a9_tag: 'ACT 09 · THE HUMAN-REVIEW CHALLENGE',
        a9_h1: "You Don't Need to Read 477k Lines to Audit It.",
        a9_p: 'Lean checks internal logic; humans audit two boundaries: the <strong>38-line TCB</strong> and the <strong>literature citations</strong> (66 of 228 checked entries in <code>REFERENCES.md</code> have exact theorem/page pins, plus 122 unchecked files).',
        a10_tag: 'ACT 10 · EXPLORE THE LIVING PROOF',
        a10_h1: 'Step Inside the 803-File Observatory.',
        a10_p: 'Search all 803 Lean modules & 23,132 declarations, fire custom collapse cascades, audit all 228 citations, or read the source-pinned blueprint.',
        btn_dl_mp4: '⬇ 1080p MP4',
        cta_dl_mp4: '⬇ Download 1080p MP4',
        cta_dl_png: '⬇ Download 3D Poster PNG'
      },
      zh: {
        a1_tag: '第一幕 · 临界线苏醒',
        a1_h1: '47.7 万行代码。<br/>零位人类通读。',
        a1_p: '一份通过机器内核校验的广义黎曼猜想 Lean 4 证明——横跨 803 个文件、53 层依赖、23,132 条形式化声明，仅依赖 3 条标准公理。60 秒带你潜入它的数学心脏。',
        m_files: 'LEAN 4 文件', m_decls: '形式化声明', m_sorry: 'SORRY / 公理', m_depth: '依赖层深度',
        a2_tag: '第二幕 · 12,556 倍信任金字塔',
        a2_h1: '只需信任 38 行。<br/>托起 47.7 万行大厦。',
        a2_p: '顶层 <code>Statements.lean</code>（16 行，仅导入 Mathlib）与 <code>Main.lean</code>（22 行）构成可信基。下方是严格无环的金字塔：306 个核心证明文件（<code>New/*</code>）稳立于 495 个底座库文件（<code>Lib/*</code>）之上，<strong>反向依赖严格为 0</strong>。',
        a3_tag: '第三幕 · 颠覆性的神来之笔',
        a3_h1: '不直接追捕零点。<br/>从单侧压死素数余项。',
        a3_p: '传统解析数论正面硬刚零点无区；这份证明另辟蹊径：只需证明加权素数余项满足<strong>单侧上界</strong> <code>R_{q₀}(x) ≤ x^(-1/2 + ε)</code>，选出合适的二次扭曲素数 <code>d</code>，<strong>Landau 引理</strong>瞬间清扫整个 <code>Re(s) &gt; 1/2</code> 半平面！',
        a4_tag: '第四幕 · 证明的心脏',
        a4_h1: '双边夹逼扭曲格体积。<br/>巨大主项瞬间湮灭。',
        a4_p: '在核心主不等式 <code>star_inequality</code> 中，素数余项被编码进酉群自守形式的<strong>扭曲格</strong>里。定理 C 从下方顶起下界，定理 A+B 从上方压低上界——两边巨大的 <code>mainAmount</code> 精确抵消，素数余项被死死锁住！',
        a5_tag: '第五幕 · -1/2 临界指数的由来',
        a5_h1: 'm ≈ √x 步 Theta 提升链<br/>一举击穿临界屏障。',
        a5_p: '把 <code>m · rem ≤ f · a · log⁵ b</code> 两边同除以链长 <code>m ≈ √x</code>，分母天然送出黎曼猜想的黄金指数 <code>x^(-1/2 + 6ε)</code>。拖动下方滑块亲自验证链长缩短时防线如何碎裂！',
        a6_tag: '第六幕 · 三大支柱定理',
        a6_h1: '三座数论重型引擎，驱动同一条不等式。',
        tA_title: '定理 A · 短形式 (4.77 万行)',
        tA_sub: '迭代跷跷板恒等式 + 高阶 Theta 导数：阿基米德体积上界扣除 p-进素数整除增益，将 <code>−m·rem</code> 精准注入上界。',
        tB_title: '定理 B · 够多形式 (5.92 万行)',
        tB_sub: '全仓最大核心模块：Petersson 二阶矩与 Bessel 展开证明少量平移即可张成至少 (1 − 4/b²)d 维目标空间。',
        tC_title: '定理 C · 整形式必长 (7.38 万行)',
        tC_sub: 'm² 方格交换拆解出单步 Hecke L-值，动用自守 Galois 表示、Selmer 群上界与 p-进 Hodge 理论压住同余分母。',
        a7_tag: '第七幕 · 真 3D 证明星云与实时崩塌',
        a7_h1: '抽掉一根承重柱。<br/>看 3D 证明星系瞬间坍塌。',
        a7_p: '每一颗星都是 <code>grh/src</code> 的真实 Lean 4 文件，按 53 层依赖在 3D 空间旋转。点击下方任意咽喉枢纽，实时引爆反向 BFS 猩红崩塌波纹与金色闪电直穿 <code>Main.lean</code>。',
        a8_tag: '第八幕 · AI 证明的 4.23 倍极限压缩',
        a8_h1: '同一套 5 大定理。<br/>体积坍缩 4.23 倍。',
        a8_p: '仓库附带两套完整证明：可读版 <code>grh/</code>（477,124 行）与精简版 <code>grh-compact/</code>（112,827 行）——净省 <strong>364,297 行</strong>，却保持 0 <code>sorry</code> 与完全一致的顶层定理。',
        a9_tag: '第九幕 · 给全球数学家的审稿挑战书',
        a9_h1: '无需通读 47 万行，聚焦最小审查面。',
        a9_p: '逻辑推演由 Lean 内核保证，人类专家只需审查两大边界：<strong>38 行 TCB 定义对齐</strong>与<strong>文献精核</strong>（<code>REFERENCES.md</code> 已查 228 条中仅 66 条精确到页码/定理号，另有 122 个文件未核查）。',
        a10_tag: '第十幕 · 踏入活态证明宇宙',
        a10_h1: '立即探索 803 文件深度观测站。',
        a10_p: '自由检索全部 803 个模块与 23,132 条声明、任意触发崩塌模拟器、筛选 228 条文献核验台，或阅读源码行号锚定的架构蓝图。',
        btn_dl_mp4: '⬇ 下载 1080p 视频',
        cta_dl_mp4: '⬇ 下载 1080p MP4 视频',
        cta_dl_png: '⬇ 下载 3D 星云高清海报'
      }
    };
    let lang = 'en';
    function applyLang(next) {
      lang = next;
      const dict = I18N[lang];
      document.querySelectorAll('[data-i18n]').forEach(el => {
        const k = el.dataset.i18n;
        if (dict[k]) el.innerHTML = dict[k];
      });
      document.getElementById('btn-lang').textContent = lang === 'en' ? '切换中文' : 'Switch EN';
    }
    document.getElementById('btn-lang').addEventListener('click', () => applyLang(lang === 'en' ? 'zh' : 'en'));

    // Optional Ethereal Web Audio Harmonic Synth
    let soundOn = false, audioCtx = null;
    const CHORDS = [
      [220, 277.18, 329.63], [246.94, 293.66, 369.99], [261.63, 329.63, 392.00],
      [293.66, 369.99, 440.00], [329.63, 415.30, 493.88], [349.23, 440.00, 523.25],
      [196.00, 246.94, 392.00], [261.63, 329.63, 493.88], [293.66, 349.23, 440.00],
      [220.00, 329.63, 440.00]
    ];
    function playChime(actIdx) {
      if (!soundOn) return;
      try {
        if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
        const now = audioCtx.currentTime;
        const freqs = CHORDS[actIdx % CHORDS.length];
        freqs.forEach((f, idx) => {
          const osc = audioCtx.createOscillator();
          const gain = audioCtx.createGain();
          osc.type = idx === 0 ? 'sine' : 'triangle';
          osc.frequency.setValueAtTime(f, now);
          gain.gain.setValueAtTime(0.0001, now);
          gain.gain.exponentialRampToValueAtTime(0.032 / (idx + 1), now + 0.14);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + 1.8);
          osc.connect(gain); gain.connect(audioCtx.destination);
          osc.start(now); osc.stop(now + 1.9);
        });
      } catch (_) {}
    }
    document.getElementById('btn-sound').addEventListener('click', () => {
      soundOn = !soundOn;
      document.getElementById('btn-sound').textContent = soundOn ? '🔊 Sound On' : '🔇 Sound Off';
      if (soundOn) playChime(currentAct);
    });

    // Slide Director State
    const slides = Array.from(document.querySelectorAll('.slide'));
    const ACT_COUNT = slides.length;
    const ACT_DURATIONS = [6200, 5800, 6200, 6800, 6000, 6200, 7600, 5600, 5600, 5000];
    let currentAct = 0;
    let actStartTime = performance.now();
    let cinemaPlaying = false;

    const segWrap = document.getElementById('segments');
    segWrap.innerHTML = Array.from({ length: ACT_COUNT }, (_, i) =>
      `<div class="seg" data-seg="${i}"><div class="seg-fill"></div></div>`
    ).join('');
    const segEls = Array.from(segWrap.querySelectorAll('.seg'));
    segEls.forEach(s => s.addEventListener('click', () => goTo(Number(s.dataset.seg))));

    function goTo(idx) {
      currentAct = (idx + ACT_COUNT) % ACT_COUNT;
      actStartTime = performance.now();
      slides.forEach((s, i) => s.classList.toggle('active', i === currentAct));
      segEls.forEach((s, i) => {
        s.classList.toggle('done', i < currentAct);
        const fill = s.querySelector('.seg-fill');
        if (i > currentAct) fill.style.width = '0%';
        if (i === currentAct && !cinemaPlaying) fill.style.width = '100%';
      });
      document.getElementById('act-counter').textContent = `${String(currentAct + 1).padStart(2, '0')} / ${ACT_COUNT}`;
      if (currentAct === 6) triggerNebulaCollapse(activeNebulaMod);
      playChime(currentAct);
    }

    function setCinema(on) {
      cinemaPlaying = on;
      actStartTime = performance.now();
      const btn = document.getElementById('btn-cinema');
      btn.classList.toggle('playing', on);
      btn.textContent = on ? '❚❚ Pause Cinema' : '▶ Play 60s Cinema';
      if (!on) segEls[currentAct].querySelector('.seg-fill').style.width = '100%';
    }
    document.getElementById('btn-cinema').addEventListener('click', () => setCinema(!cinemaPlaying));
    document.getElementById('btn-replay').addEventListener('click', () => { goTo(0); setCinema(true); });
    document.getElementById('btn-prev').addEventListener('click', () => { setCinema(false); goTo(currentAct - 1); });
    document.getElementById('btn-next').addEventListener('click', () => { setCinema(false); goTo(currentAct + 1); });

    window.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowRight' || e.key === 'PageDown') { setCinema(false); goTo(currentAct + 1); }
      else if (e.key === 'ArrowLeft' || e.key === 'PageUp') { setCinema(false); goTo(currentAct - 1); }
      else if (e.key === ' ') { e.preventDefault(); setCinema(!cinemaPlaying); }
    });

    // Act 5 Slider State
    let sliderAlpha = 0.50;
    const alphaSlider = document.getElementById('k-alpha-slider');
    function updateAlphaUI() {
      sliderAlpha = parseFloat(alphaSlider.value);
      const eps = 0.005;
      const gamma = -sliderAlpha + 6 * eps;
      const ok = gamma <= -0.5 + 7 * eps && sliderAlpha >= 0.49;
      document.getElementById('k-alpha-val').textContent = `α = ${sliderAlpha.toFixed(2)} ${sliderAlpha >= 0.495 && sliderAlpha <= 0.505 ? '(√x)' : ''}`;
      const vEl = document.getElementById('k-alpha-verdict');
      vEl.style.color = ok ? 'var(--emerald)' : 'var(--crimson)';
      vEl.textContent = ok
        ? `✓ R_q0(x) ≤ C · x^(${gamma.toFixed(3)}) — PIERCES -1/2 BARRIER → GRH HOLDS`
        : `✗ R_q0(x) ≤ C · x^(${gamma.toFixed(3)}) — FAILS -1/2 BARRIER (CHAIN TOO SHORT)`;
    }
    alphaSlider.addEventListener('input', updateAlphaUI);
    updateAlphaUI();

    // Act 7 3D Nebula Data & Collapse State
    const maxLayer = Math.max(1, meta.max_depth);
    const nebulaPts = nodes.map((n, i) => {
      const yNorm = -0.82 + (n.layer / maxLayer) * 1.64; // top=-0.82 (Main), bottom=+0.82
      const radius = n.id === 'Main' ? 0.01 : 0.14 + Math.pow(n.layer / maxLayer, 0.72) * 0.78 + ((i * 29) % 13) * 0.012;
      const angle = i * 2.399963229728653; // golden angle
      return {
        x: Math.cos(angle) * radius,
        y: yNorm,
        z: Math.sin(angle) * radius,
        group: n.group,
        inDeg: n.in_deg,
        id: n.id
      };
    });
    let activeNebulaMod = 'New.UpperBound.Objects.Rows';
    let nebulaCollapse = null;
    let nebulaWaveStart = performance.now();

    function triggerNebulaCollapse(modId) {
      const idx = idToIdx.get(modId);
      if (idx === undefined) return;
      activeNebulaMod = modId;
      nebulaCollapse = runCollapse(idx);
      nebulaWaveStart = performance.now();
      document.querySelectorAll('#nebula-presets .p-chip').forEach(c => c.classList.toggle('active', c.dataset.mod === modId));
      const chainPreview = nebulaCollapse.path.slice(0, 4).map(i => nodes[i].id.split('.').pop()).join(' → ') + (nebulaCollapse.path.length > 4 ? ' → … → Main' : '');
      document.getElementById('nebula-readout').innerHTML =
        `<span style="color:var(--crimson)">⚠ REMOVED: ${modId}</span><br/>` +
        `Collapsed: <strong>${nebulaCollapse.count} / ${nodes.length} (${nebulaCollapse.pct}%)</strong> · Waves to Main: <strong>${nebulaCollapse.maxW}</strong><br/>` +
        `<span style="color:var(--gold);font-size:11.5px;">⚡ ${chainPreview}</span>`;
    }
    document.querySelectorAll('#nebula-presets .p-chip').forEach(c =>
      c.addEventListener('click', () => triggerNebulaCollapse(c.dataset.mod))
    );
    triggerNebulaCollapse(activeNebulaMod);

    // Background Starfield
    const bgCanvas = document.getElementById('bg-stars');
    const bgCtx = bgCanvas.getContext('2d');
    const bgStars = Array.from({ length: 140 }, () => ({
      x: Math.random(), y: Math.random(), r: Math.random() * 1.4 + 0.3,
      sp: Math.random() * 0.00018 + 0.00004, ph: Math.random() * 6.28
    }));

    // Helper: fit canvas cleanly to parent at HiDPI
    function prepCanvas(id) {
      const c = document.getElementById(id);
      if (!c) return null;
      const rect = c.getBoundingClientRect();
      if (rect.width < 4 || rect.height < 4) return null;
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      const tw = Math.floor(rect.width * dpr), th = Math.floor(rect.height * dpr);
      if (c.width !== tw || c.height !== th) { c.width = tw; c.height = th; }
      const ctx = c.getContext('2d');
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      return { ctx, W: rect.width, H: rect.height };
    }

    // Real first 10 non-trivial Riemann zeta zeros (imaginary parts)
    const ZETA_ZEROS = [14.1347, 21.0220, 25.0109, 30.4249, 32.9351, 37.5862, 40.9187, 43.3271, 48.0052, 49.7738];

    // Act 0: Critical Line + Animated Zeta Spiral & Zero Supernovas
    function drawAct0(t) {
      const p = prepCanvas('c-act0'); if (!p) return;
      const { ctx, W, H } = p;
      ctx.clearRect(0, 0, W, H);
      const cx = W * 0.5, cy = H * 0.52;

      // Subtle complex grid
      ctx.strokeStyle = 'rgba(56,189,248,0.06)';
      ctx.lineWidth = 1;
      for (let gx = -6; gx <= 6; gx++) {
        ctx.beginPath(); ctx.moveTo(cx + gx * (W / 12), 0); ctx.lineTo(cx + gx * (W / 12), H); ctx.stroke();
      }
      for (let gy = -4; gy <= 4; gy++) {
        ctx.beginPath(); ctx.moveTo(0, cy + gy * (H / 8)); ctx.lineTo(W, cy + gy * (H / 8)); ctx.stroke();
      }

      // Glowing Critical Line Re(s) = 1/2
      const grad = ctx.createLinearGradient(cx, 0, cx, H);
      grad.addColorStop(0, 'rgba(245,196,81,0.05)');
      grad.addColorStop(0.5, 'rgba(245,196,81,0.85)');
      grad.addColorStop(1, 'rgba(245,196,81,0.05)');
      ctx.strokeStyle = grad;
      ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.moveTo(cx, 0); ctx.lineTo(cx, H); ctx.stroke();

      // Harmonic Zeta-like phase spiral orbiting through origin
      const tHead = 10 + ((t * 4.5) % 42);
      ctx.beginPath();
      for (let s = 0; s <= 260; s++) {
        const u = tHead - (260 - s) * 0.08;
        if (u < 0) continue;
        // Approximate oscillatory magnitude modulated by real zeros
        let mod = 1.0;
        for (const z of ZETA_ZEROS) {
          const d = (u - z) * 0.85;
          mod *= Math.tanh(Math.abs(d)) * 0.35 + 0.65;
        }
        const r = Math.min(W, H) * 0.34 * mod * (0.55 + 0.45 * Math.sin(u * 0.47));
        const ang = u * 0.82;
        const x = cx + Math.cos(ang) * r;
        const y = cy + Math.sin(ang) * r * 0.72;
        if (s === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
      }
      ctx.strokeStyle = 'rgba(56,189,248,0.52)';
      ctx.lineWidth = 1.8;
      ctx.stroke();

      // Zero pulses marching up the Critical Line
      ZETA_ZEROS.forEach((z, idx) => {
        const y = H * (0.92 - (z / 54) * 0.84);
        const pulse = (Math.sin(t * 2.4 - idx * 0.7) + 1) * 0.5;
        ctx.fillStyle = `rgba(245,196,81,${0.35 + pulse * 0.65})`;
        ctx.beginPath(); ctx.arc(cx, y, 3.2 + pulse * 2.8, 0, Math.PI * 2); ctx.fill();
        ctx.strokeStyle = `rgba(245,196,81,${0.45 * (1 - pulse)})`;
        ctx.lineWidth = 1.5;
        ctx.beginPath(); ctx.arc(cx, y, 6 + pulse * 22, 0, Math.PI * 2); ctx.stroke();
        if (idx % 2 === 0) {
          ctx.fillStyle = 'rgba(245,196,81,0.55)';
          ctx.font = '11px ui-monospace, monospace';
          ctx.fillText(`½ + ${z.toFixed(2)}i`, cx + 16, y + 4);
        }
      });
    }

    // Act 1: 12,556x Trust Pyramid Waterfall (all 803 real modules)
    function drawAct1(t) {
      const p = prepCanvas('c-act1'); if (!p) return;
      const { ctx, W, H } = p;
      ctx.clearRect(0, 0, W, H);
      const padT = 54, padB = 46;

      // Pyramid glow backdrop
      const triGrad = ctx.createLinearGradient(W/2, padT, W/2, H - padB);
      triGrad.addColorStop(0, 'rgba(245,196,81,0.22)');
      triGrad.addColorStop(0.45, 'rgba(56,189,248,0.08)');
      triGrad.addColorStop(1, 'rgba(129,140,248,0.12)');
      ctx.fillStyle = triGrad;
      ctx.beginPath();
      ctx.moveTo(W * 0.5, padT);
      ctx.lineTo(W * 0.92, H - padB);
      ctx.lineTo(W * 0.08, H - padB);
      ctx.closePath();
      ctx.fill();

      // Plot all 803 modules inside pyramid envelope
      for (let i = 0; i < nodes.length; i++) {
        const n = nodes[i];
        const frac = n.layer / maxLayer;
        const y = padT + frac * (H - padT - padB);
        const halfW = 14 + frac * (W * 0.41);
        const hash = Math.sin(i * 12.9898) * 43758.5453;
        const u = (hash - Math.floor(hash)) * 2 - 1;
        const x = W * 0.5 + u * halfW;
        const wave = 0.55 + 0.45 * Math.sin(t * 2.6 - frac * 6.0 + i * 0.1);
        ctx.fillStyle = n.group === 'Root' ? '#f5c451' : (n.group === 'New' ? `rgba(56,189,248,${0.4 + 0.6 * wave})` : `rgba(129,140,248,${0.32 + 0.55 * wave})`);
        const r = n.group === 'Root' ? 7 : Math.min(4.2, 1.5 + Math.sqrt(n.in_deg) * 0.7);
        ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fill();
      }

      // Apex Golden Halo (38-line TCB)
      const glowR = 16 + Math.sin(t * 3) * 4;
      ctx.strokeStyle = 'rgba(245,196,81,0.85)';
      ctx.lineWidth = 2;
      ctx.beginPath(); ctx.arc(W * 0.5, padT, glowR, 0, Math.PI * 2); ctx.stroke();
      ctx.fillStyle = '#fef08a';
      ctx.font = '700 12px ui-monospace, monospace';
      ctx.textAlign = 'center';
      ctx.fillText('38-LINE TCB (Statements + Main)', W * 0.5, padT - 24);
      ctx.textAlign = 'left';
    }

    // Act 2: Landau One-Sided Envelope & Zero Repulsion
    function drawAct2(t) {
      const p = prepCanvas('c-act2'); if (!p) return;
      const { ctx, W, H } = p;
      ctx.clearRect(0, 0, W, H);
      const midX = W * 0.56;

      // Left panel: R_{q0}(x) trapped below golden curve x^(-1/2+eps)
      const lx0 = 32, lx1 = midX - 24, lyMid = H * 0.54;
      ctx.strokeStyle = 'rgba(148,163,184,0.22)';
      ctx.beginPath(); ctx.moveTo(lx0, lyMid); ctx.lineTo(lx1, lyMid); ctx.stroke();

      // Golden upper envelope
      ctx.beginPath();
      for (let i = 0; i <= 120; i++) {
        const f = i / 120;
        const x = lx0 + f * (lx1 - lx0);
        const env = 125 / Math.pow(1 + f * 6.5, 0.52);
        const y = lyMid - env;
        if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
      }
      ctx.strokeStyle = '#f5c451';
      ctx.lineWidth = 2.6;
      ctx.stroke();

      // Oscillating R_{q0}(x) bounded below envelope
      ctx.beginPath();
      for (let i = 0; i <= 160; i++) {
        const f = i / 160;
        const x = lx0 + f * (lx1 - lx0);
        const env = 115 / Math.pow(1 + f * 6.5, 0.52);
        const osc = Math.sin(f * 24 - t * 2.5) * 0.45 + Math.cos(f * 53 + t * 1.4) * 0.35 - 0.15;
        const val = Math.min(env * 0.88, osc * env);
        const y = lyMid - val;
        if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
      }
      ctx.strokeStyle = '#38bdf8';
      ctx.lineWidth = 2;
      ctx.stroke();

      ctx.fillStyle = '#f5c451'; ctx.font = '11px ui-monospace, monospace';
      ctx.fillText('Upper Bound: x^(-1/2 + ε)', lx0 + 10, lyMid - 132);
      ctx.fillStyle = '#38bdf8';
      ctx.fillText('Prime Remainder R_q0(x)', lx0 + 10, lyMid + 110);

      // Right panel: Complex strip Re(s) in [0,1] — right half-plane zero annihilation
      const rxLine = midX + (W - midX) * 0.36;
      ctx.fillStyle = 'rgba(52,211,153,0.06)';
      ctx.fillRect(rxLine, 36, W - rxLine - 24, H - 84);
      ctx.strokeStyle = '#f5c451'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(rxLine, 36); ctx.lineTo(rxLine, H - 48); ctx.stroke();

      ctx.fillStyle = '#34d399'; ctx.font = '700 11px ui-monospace, monospace';
      ctx.fillText('ZERO-FREE: Re(s) > 1/2', rxLine + 14, 58);

      // Hypothetical off-line zeros repelled & dissolved
      for (let k = 0; k < 5; k++) {
        const cycle = (t * 0.55 + k * 0.21) % 1;
        const zx = rxLine + 32 + k * 24 + cycle * 40;
        const zy = 95 + k * ((H - 175) / 4);
        const alpha = Math.max(0, 1 - cycle * 1.45);
        if (alpha > 0.02) {
          ctx.strokeStyle = `rgba(244,63,94,${alpha})`;
          ctx.lineWidth = 2;
          ctx.beginPath(); ctx.arc(zx, zy, 5 + cycle * 22, 0, Math.PI * 2); ctx.stroke();
          ctx.fillStyle = `rgba(244,63,94,${alpha})`;
          ctx.beginPath(); ctx.arc(zx, zy, 4 * alpha, 0, Math.PI * 2); ctx.fill();
        }
        // True zero locked on Re(s) = 1/2
        ctx.fillStyle = '#f5c451';
        ctx.beginPath(); ctx.arc(rxLine, zy, 4.5, 0, Math.PI * 2); ctx.fill();
      }
    }

    // Act 3: star_inequality Geometric Squeeze + mainAmount Cancellation Flash
    function drawAct3(t) {
      const p = prepCanvas('c-act3'); if (!p) return;
      const { ctx, W, H } = p;
      ctx.clearRect(0, 0, W, H);
      const cycle = (t * 0.34) % 1;
      const squeeze = cycle < 0.55 ? (cycle / 0.55) : (cycle < 0.8 ? 1.0 : Math.max(0, 1 - (cycle - 0.8) / 0.2));
      const ease = squeeze * squeeze * (3 - 2 * squeeze);
      const flash = (cycle >= 0.52 && cycle <= 0.72) ? Math.sin(((cycle - 0.52) / 0.20) * Math.PI) : 0;

      const bx = W * 0.16, bw = W * 0.68;
      const topY = 58 + ease * (H * 0.24);
      const botY = H - 72 - ease * (H * 0.24);

      // Upper Piston (Theorem A + B, Cyan)
      ctx.fillStyle = 'rgba(56,189,248,0.18)';
      ctx.fillRect(bx, 24, bw, topY - 24);
      ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(bx, topY); ctx.lineTo(bx + bw, topY); ctx.stroke();
      ctx.fillStyle = '#bae6fd'; ctx.font = '700 13px ui-monospace, monospace';
      ctx.fillText('▼ THEOREM A + B (UPPER): mainAmount − (n/d)·m·rem', bx + 14, topY - 12);

      // Lower Piston (Theorem C, Gold)
      ctx.fillStyle = 'rgba(245,196,81,0.16)';
      ctx.fillRect(bx, botY, bw, H - 36 - botY);
      ctx.strokeStyle = '#f5c451'; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(bx, botY); ctx.lineTo(bx + bw, botY); ctx.stroke();
      ctx.fillStyle = '#fde68a'; ctx.font = '700 13px ui-monospace, monospace';
      ctx.fillText('▲ THEOREM C (LOWER): mainAmount − 3·loss', bx + 14, botY + 24);

      // Twisted Lattice Volume Box squeezed in center
      const midY = (topY + botY) * 0.5;
      const boxH = Math.max(44, botY - topY - 18);
      ctx.fillStyle = `rgba(129,140,248,${0.22 + flash * 0.35})`;
      ctx.strokeStyle = flash > 0.2 ? '#ffffff' : '#818cf8';
      ctx.lineWidth = 2;
      ctx.fillRect(bx + 26, midY - boxH * 0.5, bw - 52, boxH);
      ctx.strokeRect(bx + 26, midY - boxH * 0.5, bw - 52, boxH);

      // Lattice grid lines inside box
      ctx.strokeStyle = 'rgba(255,255,255,0.14)'; ctx.lineWidth = 1;
      for (let gx = 1; gx < 8; gx++) {
        const lx = bx + 26 + gx * ((bw - 52) / 8);
        ctx.beginPath(); ctx.moveTo(lx, midY - boxH * 0.5); ctx.lineTo(lx, midY + boxH * 0.5); ctx.stroke();
      }

      ctx.textAlign = 'center';
      ctx.fillStyle = '#ffffff';
      ctx.font = '800 16px ui-monospace, monospace';
      if (flash > 0.25) {
        ctx.fillStyle = '#fef08a';
        ctx.fillText('⚡ mainAmount CANCELS!  ⟹  m · rem ≤ f · a · log⁵ b', W * 0.5, midY + 6);
        ctx.strokeStyle = `rgba(245,196,81,${flash * 0.85})`;
        ctx.lineWidth = 3;
        ctx.beginPath(); ctx.arc(W * 0.5, midY, 20 + (1 - flash) * 140, 0, Math.PI * 2); ctx.stroke();
      } else {
        ctx.fillText('TwistedLattice: (Covolume + 2·Index) / dim', W * 0.5, midY + 6);
      }
      ctx.textAlign = 'left';
    }

    // Act 4: m ~ sqrt(x) Theta-Lift Chain & Seesaw Arcs
    function drawAct4(t) {
      const p = prepCanvas('c-act4'); if (!p) return;
      const { ctx, W, H } = p;
      ctx.clearRect(0, 0, W, H);
      const steps = Math.max(2, Math.round(2 + sliderAlpha * 14));
      const ok = sliderAlpha >= 0.49;
      const xY = W * 0.30, xX = W * 0.72;
      const topY = 58, botY = H - 64;

      ctx.font = '700 12px ui-monospace, monospace';
      ctx.fillStyle = '#38bdf8'; ctx.fillText('Indefinite Chain U(Y_j)', xY - 72, 34);
      ctx.fillStyle = '#f5c451'; ctx.fillText('Definite Source U(X_j)', xX - 72, 34);

      for (let i = 0; i < steps; i++) {
        const f = steps === 1 ? 0.5 : i / (steps - 1);
        const y = botY - f * (botY - topY);
        const pulse = (Math.sin(t * 3.2 - i * 0.55) + 1) * 0.5;
        if (i < steps - 1) {
          const yNext = botY - ((i + 1) / (steps - 1)) * (botY - topY);
          ctx.strokeStyle = ok ? 'rgba(56,189,248,0.55)' : 'rgba(244,63,94,0.55)';
          ctx.lineWidth = 2.2;
          ctx.beginPath(); ctx.moveTo(xY, y); ctx.lineTo(xY, yNext); ctx.stroke();
          ctx.strokeStyle = 'rgba(245,196,81,0.35)';
          ctx.beginPath(); ctx.moveTo(xX, y); ctx.lineTo(xX, yNext); ctx.stroke();
        }
        // Seesaw horizontal arc
        ctx.strokeStyle = `rgba(245,196,81,${0.15 + pulse * 0.4})`;
        ctx.setLineDash([4, 4]);
        ctx.beginPath(); ctx.moveTo(xY + 10, y); ctx.lineTo(xX - 10, y); ctx.stroke();
        ctx.setLineDash([]);

        ctx.fillStyle = ok ? '#38bdf8' : '#f43f5e';
        ctx.beginPath(); ctx.arc(xY, y, 6 + pulse * 3, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = '#f5c451';
        ctx.beginPath(); ctx.arc(xX, y, 5 + pulse * 2.5, 0, Math.PI * 2); ctx.fill();
      }
      ctx.fillStyle = ok ? '#34d399' : '#f43f5e';
      ctx.font = '800 13px ui-monospace, monospace';
      ctx.textAlign = 'center';
      ctx.fillText(ok ? `m = x^${sliderAlpha.toFixed(2)}  ⇒  CRITICAL LINE LOCKED` : `m = x^${sliderAlpha.toFixed(2)}  ⇒  BARRIER SHATTERED`, W * 0.5, H - 22);
      ctx.textAlign = 'left';
    }

    // Act 5: Three Titans Mini Canvases
    function drawAct5(t) {
      // A: Archimedean vs p-adic divisibility spikes
      const pA = prepCanvas('c-act5a');
      if (pA) {
        const { ctx, W, H } = pA; ctx.clearRect(0, 0, W, H);
        ctx.strokeStyle = 'rgba(245,196,81,0.75)'; ctx.lineWidth = 2;
        ctx.beginPath();
        for (let i = 0; i <= 60; i++) {
          const x = 16 + (i / 60) * (W - 32);
          const y = H * 0.25 + Math.sin(i * 0.14 + t) * 14;
          if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
        }
        ctx.stroke();
        const primes = [2,3,5,7,11,13,17,19,23,29,31,37];
        primes.forEach((pr, idx) => {
          const x = 22 + (idx / (primes.length - 1)) * (W - 44);
          const h = 35 + ((Math.sin(t * 2.5 + idx) + 1) * 0.5) * (H * 0.45);
          ctx.fillStyle = 'rgba(56,189,248,0.72)';
          ctx.fillRect(x - 4, H - 18 - h, 8, h);
        });
      }
      // B: Bessel ripples filling target disk
      const pB = prepCanvas('c-act5b');
      if (pB) {
        const { ctx, W, H } = pB; ctx.clearRect(0, 0, W, H);
        const cx = W * 0.5, cy = H * 0.5, maxR = Math.min(W, H) * 0.42;
        ctx.strokeStyle = 'rgba(52,211,153,0.35)'; ctx.lineWidth = 1.5;
        ctx.beginPath(); ctx.arc(cx, cy, maxR, 0, Math.PI * 2); ctx.stroke();
        for (let k = 0; k < 6; k++) {
          const r = ((t * 36 + k * 24) % maxR);
          const a = 1 - r / maxR;
          ctx.strokeStyle = `rgba(52,211,153,${a * 0.8})`;
          ctx.lineWidth = 2;
          ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.stroke();
        }
        ctx.fillStyle = '#6ee7b7'; ctx.font = '700 12px ui-monospace, monospace'; ctx.textAlign = 'center';
        ctx.fillText('SPAN ≥ (1 − 4/b²)·dim', cx, cy + 4); ctx.textAlign = 'left';
      }
      // C: m^2 Exchange Grid flipping squares
      const pC = prepCanvas('c-act5c');
      if (pC) {
        const { ctx, W, H } = pC; ctx.clearRect(0, 0, W, H);
        const N = 5, pad = 26, cw = (W - pad * 2) / N, ch = (H - pad * 2) / N;
        const activeCell = Math.floor(t * 4) % (N * N);
        for (let r = 0; r < N; r++) {
          for (let c = 0; c < N; c++) {
            const id = r * N + c;
            const x = pad + c * cw, y = pad + r * ch;
            ctx.fillStyle = id <= activeCell ? 'rgba(245,196,81,0.28)' : 'rgba(129,140,248,0.10)';
            ctx.strokeStyle = id === activeCell ? '#f5c451' : 'rgba(148,163,184,0.22)';
            ctx.lineWidth = id === activeCell ? 2 : 1;
            ctx.fillRect(x + 2, y + 2, cw - 4, ch - 4);
            ctx.strokeRect(x + 2, y + 2, cw - 4, ch - 4);
          }
        }
      }
    }

    // Act 6: TRUE 3D Rotating 803-Node Proof Nebula + Live Crimson Shockwave Lightning
    function drawAct6(t) {
      const p = prepCanvas('c-act6'); if (!p) return;
      const { ctx, W, H } = p;
      ctx.clearRect(0, 0, W, H);
      const rot = t * 0.28;
      const cosR = Math.cos(rot), sinR = Math.sin(rot);
      const fov = 2.6, scale = Math.min(W, H) * 0.56;
      const cx = W * 0.5, cy = H * 0.51;
      const waveAge = (performance.now() - nebulaWaveStart) / 240;

      const proj = new Float32Array(nodes.length * 3); // sx, sy, depth
      for (let i = 0; i < nebulaPts.length; i++) {
        const pt = nebulaPts[i];
        const rx = pt.x * cosR - pt.z * sinR;
        const rz = pt.x * sinR + pt.z * cosR;
        const k = fov / (fov + rz + 1.15);
        proj[i * 3] = cx + rx * scale * k;
        proj[i * 3 + 1] = cy + pt.y * scale * 0.92 * k;
        proj[i * 3 + 2] = rz;
      }

      // Draw edges (collapsed edges glow crimson)
      ctx.lineWidth = 0.7;
      for (let i = 0; i < edges.length; i++) {
        const [u, v] = edges[i];
        let isHot = false;
        if (nebulaCollapse) {
          const du = nebulaCollapse.dist[u], dv = nebulaCollapse.dist[v];
          if (du !== -1 && dv !== -1 && du <= waveAge && dv <= waveAge) isHot = true;
        }
        ctx.strokeStyle = isHot ? 'rgba(244,63,94,0.34)' : 'rgba(148,163,184,0.045)';
        ctx.beginPath();
        ctx.moveTo(proj[u * 3], proj[u * 3 + 1]);
        ctx.lineTo(proj[v * 3], proj[v * 3 + 1]);
        ctx.stroke();
      }

      // Draw blazing golden shortest failure bolt to Main.lean
      if (nebulaCollapse && nebulaCollapse.path.length > 1) {
        ctx.save();
        ctx.strokeStyle = '#f5c451';
        ctx.shadowColor = '#f5c451';
        ctx.shadowBlur = 14;
        ctx.lineWidth = 2.8;
        ctx.beginPath();
        for (let k = 0; k < nebulaCollapse.path.length; k++) {
          const idx = nebulaCollapse.path[k];
          if (k > waveAge + 0.5) break;
          const sx = proj[idx * 3], sy = proj[idx * 3 + 1];
          if (k === 0) ctx.moveTo(sx, sy); else ctx.lineTo(sx, sy);
        }
        ctx.stroke();
        ctx.restore();
      }

      // Draw depth-sorted stars
      const order = Array.from({ length: nodes.length }, (_, i) => i);
      order.sort((a, b) => proj[b * 3 + 2] - proj[a * 3 + 2]);
      const targetIdx = idToIdx.get(activeNebulaMod);
      for (let k = 0; k < order.length; k++) {
        const i = order[k];
        const sx = proj[i * 3], sy = proj[i * 3 + 1], rz = proj[i * 3 + 2];
        const depthAlpha = Math.max(0.18, Math.min(1, 0.72 - rz * 0.35));
        let r = Math.max(1.6, (2.2 + Math.sqrt(nebulaPts[i].inDeg) * 0.85) * (1 - rz * 0.25));
        let col = nebulaPts[i].group === 'Root' ? '#f5c451' : (nebulaPts[i].group === 'New' ? '#38bdf8' : '#818cf8');
        let alpha = depthAlpha * 0.55;

        if (nebulaCollapse) {
          const d = nebulaCollapse.dist[i];
          if (d !== -1 && d <= waveAge) {
            col = i === targetIdx ? '#ffffff' : '#f43f5e';
            alpha = 0.98;
            r = i === targetIdx ? 8 : Math.max(r, 3.8);
          }
        }
        if (nodes[i].id === 'Main') { col = '#f5c451'; r = 7.5; alpha = 1; }
        ctx.globalAlpha = alpha;
        ctx.fillStyle = col;
        ctx.beginPath(); ctx.arc(sx, sy, r, 0, Math.PI * 2); ctx.fill();
      }
      ctx.globalAlpha = 1;
    }

    // Act 7: 4.23x Particle Compression Morph
    function drawAct7(t) {
      const p = prepCanvas('c-act7'); if (!p) return;
      const { ctx, W, H } = p;
      ctx.clearRect(0, 0, W, H);
      const morph = (Math.sin(t * 1.15 - 1.2) + 1) * 0.5;
      const ease = morph * morph * (3 - 2 * morph);
      const curLines = Math.round(editions.grh.total_lines - ease * editions.lines_saved);
      const barMaxW = W * 0.76, x0 = W * 0.12;

      // Readable bar (static ghost reference)
      ctx.fillStyle = 'rgba(56,189,248,0.14)';
      ctx.strokeStyle = 'rgba(56,189,248,0.4)';
      ctx.fillRect(x0, H * 0.30, barMaxW, 48);
      ctx.strokeRect(x0, H * 0.30, barMaxW, 48);
      ctx.fillStyle = '#bae6fd'; ctx.font = '700 13px ui-monospace, monospace';
      ctx.fillText(`grh/ (Readable): ${editions.grh.total_lines.toLocaleString()} LOC`, x0 + 12, H * 0.30 - 10);

      // Animated morphing bar compressing down to 1/4.23
      const curW = barMaxW * (1 - ease * (1 - 1 / editions.compression_ratio));
      const g = ctx.createLinearGradient(x0, 0, x0 + curW, 0);
      g.addColorStop(0, '#38bdf8'); g.addColorStop(1, '#f5c451');
      ctx.fillStyle = g;
      ctx.fillRect(x0, H * 0.54, curW, 48);

      ctx.fillStyle = '#fef08a'; ctx.font = '800 15px ui-monospace, monospace';
      ctx.fillText(`Active Edition: ${curLines.toLocaleString()} LOC  (${(editions.grh.total_lines / curLines).toFixed(2)}×)`, x0, H * 0.54 - 12);

      // Five invariant golden theorem stars above
      for (let k = 0; k < 5; k++) {
        const sx = W * (0.30 + k * 0.10), sy = H * 0.14;
        ctx.fillStyle = '#f5c451';
        ctx.beginPath(); ctx.arc(sx, sy, 5.5 + Math.sin(t * 3 + k) * 1.5, 0, Math.PI * 2); ctx.fill();
      }
      ctx.textAlign = 'center'; ctx.fillStyle = '#34d399'; ctx.font = '700 12px ui-monospace, monospace';
      ctx.fillText('5 INVARIANT THEOREMS · 0 SORRY · SAME 3 AXIOMS', W * 0.5, H * 0.82);
      ctx.textAlign = 'left';
    }

    // Act 8: Citations Radial Audit Ring
    function drawAct8(t) {
      const p = prepCanvas('c-act8'); if (!p) return;
      const { ctx, W, H } = p;
      ctx.clearRect(0, 0, W, H);
      const cx = W * 0.5, cy = H * 0.48, R = Math.min(W, H) * 0.31;
      const total = Math.max(1, audit.total_checked);
      const segs = [
        { label: 'Exact Place Confirmed', val: audit.confirmed_count, col: '#34d399' },
        { label: 'Work Found, No Place', val: audit.state_counts['work found, no place given'] || 0, col: '#f5c451' },
        { label: 'Second-Hand Confirmed', val: audit.state_counts['place confirmed at second hand'] || 0, col: '#38bdf8' },
        { label: 'Not Compared', val: audit.state_counts['not compared, no place given'] || 0, col: '#f43f5e' }
      ];
      let ang = -Math.PI / 2 + Math.sin(t * 0.6) * 0.08;
      ctx.lineWidth = 28;
      segs.forEach(s => {
        const span = (s.val / total) * Math.PI * 2;
        ctx.strokeStyle = s.col;
        ctx.beginPath(); ctx.arc(cx, cy, R, ang, ang + span - 0.03); ctx.stroke();
        ang += span;
      });
      ctx.textAlign = 'center';
      ctx.fillStyle = '#fff'; ctx.font = '800 32px ui-monospace, monospace';
      ctx.fillText(`${audit.confirmed_count}/${audit.total_checked}`, cx, cy + 4);
      ctx.fillStyle = '#94a3b8'; ctx.font = '12px ui-monospace, monospace';
      ctx.fillText(`+ ${audit.unchecked_files_count} UNCHECKED FILES`, cx, cy + 28);
      ctx.textAlign = 'left';
    }

    // Act 9: Closing Star Vortex
    function drawAct9(t) {
      const p = prepCanvas('c-act9'); if (!p) return;
      const { ctx, W, H } = p;
      ctx.clearRect(0, 0, W, H);
      const cx = W * 0.5, cy = H * 0.5;
      for (let i = 0; i < 180; i++) {
        const ang = i * 0.35 + t * (0.2 + (i % 5) * 0.04);
        const rad = 40 + (i / 180) * Math.min(W, H) * 0.48;
        const x = cx + Math.cos(ang) * rad;
        const y = cy + Math.sin(ang) * rad * 0.62;
        ctx.fillStyle = i % 3 === 0 ? 'rgba(245,196,81,0.55)' : 'rgba(56,189,248,0.45)';
        ctx.beginPath(); ctx.arc(x, y, 1.5 + (i % 4) * 0.5, 0, Math.PI * 2); ctx.fill();
      }
    }

    // Master 60fps Animation Loop
    function tick(now) {
      const t = now * 0.001;

      // Background starfield
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      const bw = Math.floor(window.innerWidth * dpr), bh = Math.floor(window.innerHeight * dpr);
      if (bgCanvas.width !== bw || bgCanvas.height !== bh) { bgCanvas.width = bw; bgCanvas.height = bh; }
      bgCtx.setTransform(dpr, 0, 0, dpr, 0, 0);
      bgCtx.clearRect(0, 0, window.innerWidth, window.innerHeight);
      for (const s of bgStars) {
        s.y -= s.sp; if (s.y < 0) s.y = 1;
        const a = 0.25 + 0.55 * (0.5 + 0.5 * Math.sin(t * 1.6 + s.ph));
        bgCtx.fillStyle = `rgba(226,232,240,${a})`;
        bgCtx.beginPath(); bgCtx.arc(s.x * window.innerWidth, s.y * window.innerHeight, s.r, 0, Math.PI * 2); bgCtx.fill();
      }

      // Cinema auto-director progression
      if (cinemaPlaying) {
        const dur = ACT_DURATIONS[currentAct];
        const frac = Math.min(1, (now - actStartTime) / dur);
        segEls[currentAct].querySelector('.seg-fill').style.width = `${(frac * 100).toFixed(1)}%`;
        if (frac >= 1) {
          if (currentAct < ACT_COUNT - 1) goTo(currentAct + 1);
          else setCinema(false);
        }
      }

      // Render only the active Act canvas at 60fps
      if (currentAct === 0) drawAct0(t);
      else if (currentAct === 1) drawAct1(t);
      else if (currentAct === 2) drawAct2(t);
      else if (currentAct === 3) drawAct3(t);
      else if (currentAct === 4) drawAct4(t);
      else if (currentAct === 5) drawAct5(t);
      else if (currentAct === 6) drawAct6(t);
      else if (currentAct === 7) drawAct7(t);
      else if (currentAct === 8) drawAct8(t);
      else if (currentAct === 9) drawAct9(t);

      requestAnimationFrame(tick);
    }

    // Expose deterministic control API for keyboard, embeds, and 1080p MP4 video renderer
    window.GRH_KEYNOTE = {
      count: ACT_COUNT,
      goTo,
      setLang: applyLang,
      triggerCollapse: triggerNebulaCollapse,
      setCinema,
      getAct: () => currentAct
    };

    goTo(0);
    requestAnimationFrame(tick);
  })();
  </script>
</body>
</html>
"""
