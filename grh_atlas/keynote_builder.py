"""Cinematic 10-Act 16:9 Interactive Documentary Keynote builder for GRH Atlas (`docs/index.html`).

Renders an investigative documentary x 3Blue1Brown visual storytelling experience with:
- Real historical & 2026 human-AI narrative arc (1859 Riemann's 8-page paper -> 2026 Levent Alpoge
  + Anthropic/Claude 477,124-line Lean 4 proof with zero human readers -> $1M prize audit).
- Forward-pulling documentary cliffhanger subtitles connecting every act causally.
- Hands-on intuition labs: real Sieve of Eratosthenes prime-counting vs fair coin-flip sqrt(x)
  corridor slider, concrete 10,000 sandwich-cancellation toggle, sqrt(x) paper-stacking slider,
  true 3D rotating 803-node collapse nebula, interactive reviewer verdict, and 3 takeaway cards.
- Dual-track audience modes: Layperson Documentary Mode (default, zero unexplained jargon)
  and Expert Mathematical Mode (one-click toggle), fully bilingual (EN/ZH) and mobile-responsive.
"""

from __future__ import annotations


def render_keynote_html() -> str:
    """Return the self-contained 10-Act Documentary Keynote HTML (`docs/index.html`)."""
    return """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
  <title>GRH Atlas — Interactive Visual Story &amp; 3D Map of the Lean 4 Riemann Hypothesis Proof (lsernau/grh-lean)</title>
  <meta name="description" content="A 10-act interactive documentary &amp; 3D proof map for the 477,124-line Lean 4 proof of the Riemann Hypothesis &amp; Generalized Riemann Hypothesis (Levent Alpöge / lsernau/grh-lean)." />
  <link rel="canonical" href="https://zhangcy122.github.io/grh-atlas/" />
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%2303050c'/%3E%3Ccircle cx='32' cy='32' r='22' fill='none' stroke='%2338bdf8' stroke-width='2.5' opacity='0.55'/%3E%3Cpath d='M32 10l4.5 17.5L54 32l-17.5 4.5L32 54l-4.5-17.5L10 32l17.5-4.5z' fill='%23f5c451'/%3E%3C/svg%3E" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="https://zhangcy122.github.io/grh-atlas/" />
  <meta property="og:title" content="GRH Atlas — Interactive Visual Story &amp; 3D Map of the Lean 4 Riemann Hypothesis Proof (lsernau/grh-lean)" />
  <meta property="og:description" content="Play with real primes inside the fair coin-flip sqrt(x) corridor, cancel a 10,000-ton sandwich squeeze live, collapse an 803-file 3D proof galaxy, and walk away with 3 lasting insights." />
  <meta property="og:image" content="https://zhangcy122.github.io/grh-atlas/og-preview.png" />
  <meta property="og:image:width" content="1280" />
  <meta property="og:image:height" content="640" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="GRH Atlas — Interactive Visual Story &amp; 3D Map of the Lean 4 Riemann Hypothesis Proof" />
  <meta name="twitter:description" content="1859 Riemann's 8-page mystery meets Levent Alpöge &amp; lsernau/grh-lean's 477,124-line Lean 4 proof. Interactive prime sieve, live cancellation, and 3D collapse." />
  <meta name="twitter:image" content="https://zhangcy122.github.io/grh-atlas/og-preview.png" />
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "WebApplication",
    "name": "GRH Atlas",
    "url": "https://zhangcy122.github.io/grh-atlas/",
    "applicationCategory": "EducationalApplication",
    "operatingSystem": "Any",
    "description": "10-act interactive documentary story, 3D 803-module dependency collapse nebula, and source-pinned audit map for the 477k-line Lean 4 proof of the Riemann Hypothesis and Generalized Riemann Hypothesis (lsernau/grh-lean).",
    "codeRepository": "https://github.com/zhangcy122/grh-atlas",
    "isBasedOn": "https://github.com/lsernau/grh-lean",
    "about": [
      "Riemann Hypothesis",
      "Generalized Riemann Hypothesis",
      "Lean 4",
      "Formal Verification"
    ]
  }
  </script>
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
      --sans: -apple-system, BlinkMacSystemFont, "SF Pro Display", "PingFang SC", "Noto Sans SC", "Inter", "Segoe UI", Roboto, sans-serif;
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
      padding: 14px 26px;
      background: linear-gradient(180deg, rgba(3,5,12,0.92) 0%, rgba(3,5,12,0) 100%);
    }
    .brand {
      display: inline-flex; align-items: center; gap: 10px;
      font-family: var(--mono); font-size: 12px; letter-spacing: 0.16em; font-weight: 700;
      color: var(--gold); text-transform: uppercase; white-space: nowrap; flex-shrink: 0;
    }
    .brand-short { display: none; }
    .brand-orb {
      width: 10px; height: 10px; border-radius: 50%; background: var(--gold); flex-shrink: 0;
      box-shadow: 0 0 14px var(--gold), 0 0 28px rgba(245,196,81,0.5);
    }
    .top-controls { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; justify-content: flex-end; }
    .primary-controls, .secondary-controls { display: contents; }
    .pill.mobile-more-btn { display: none; }
    .bottom-chrome { display: contents; }
    .pill {
      display: inline-flex; align-items: center; gap: 6px; padding: 7px 13px;
      border-radius: 999px; font-size: 12px; font-weight: 600; cursor: pointer;
      background: rgba(15, 23, 42, 0.76); border: 1px solid var(--border);
      color: var(--text-1); backdrop-filter: blur(12px); text-decoration: none;
      transition: all 0.18s ease; white-space: nowrap;
    }
    .pill:hover { border-color: rgba(56,189,248,0.55); color: #fff; background: rgba(30,41,59,0.88); }
    .pill-mode {
      background: linear-gradient(135deg, rgba(52,211,153,0.22), rgba(56,189,248,0.18));
      border-color: rgba(52,211,153,0.58); color: #a7f3d0;
    }
    .pill-mode.expert {
      background: linear-gradient(135deg, rgba(129,140,248,0.26), rgba(56,189,248,0.2));
      border-color: rgba(129,140,248,0.65); color: #e0e7ff;
    }
    .pill-gold {
      background: linear-gradient(135deg, rgba(245,196,81,0.22), rgba(56,189,248,0.16));
      border-color: rgba(245,196,81,0.55); color: #fef08a;
    }
    .pill-gold.playing {
      background: rgba(244,63,94,0.22); border-color: rgba(244,63,94,0.65); color: #fecdd3;
    }

    /* Slide Stage */
    .deck { position: relative; width: 100vw; height: 100vh; height: 100dvh; z-index: 10; }
    .slide {
      position: absolute; inset: 0;
      display: flex; align-items: center; justify-content: center;
      padding: 72px 5vw 126px;
      opacity: 0; pointer-events: none;
      transform: translateY(22px) scale(0.985);
      transition: opacity 0.65s cubic-bezier(0.22, 1, 0.36, 1), transform 0.7s cubic-bezier(0.22, 1, 0.36, 1);
    }
    .slide.active {
      opacity: 1; pointer-events: auto; transform: translateY(0) scale(1);
    }
    .stage-grid {
      width: 100%; max-width: 1380px; height: 100%; max-height: 700px;
      display: grid; grid-template-columns: 1.02fr 1.18fr; gap: 38px; align-items: center;
    }
    .stage-grid > * { min-width: 0; }
    .stage-grid-nebula { grid-template-columns: 0.92fr 1.28fr; }
    .stage-center {
      width: 100%; max-width: 1320px; height: 100%; max-height: 700px; min-width: 0;
      display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center;
      position: relative;
    }
    @media (max-width: 960px) {
      .stage-grid, .stage-grid-nebula { grid-template-columns: 1fr; gap: 18px; overflow-y: auto; }
      .slide { padding: 68px 20px 128px; }
    }
    @media (max-height: 740px) and (min-width: 769px) {
      .topbar { padding: 10px 22px; }
      .slide { padding: 58px 4vw 104px; }
      .stage-grid { gap: 24px; max-height: 500px; }
      .headline { font-size: clamp(24px, 3.3vw, 42px); }
      .headline-sm { font-size: clamp(21px, 2.4vw, 31px); }
      .lead { font-size: 13.5px; line-height: 1.52; margin-top: 8px; }
      .math-plaque { margin-top: 10px; padding: 9px 13px; font-size: 12px; }
      .preset-row { margin-top: 10px; gap: 6px; }
      .p-chip { padding: 4px 9px; font-size: 11px; }
      .viz-frame { min-height: 270px; max-height: 440px; }
      .cinema-subtitle { bottom: 48px; padding: 7px 16px; font-size: 12.5px; }
      .director-bar { padding: 6px 24px 10px; }
      .takeaway-grid { gap: 10px; margin-top: 12px; }
      .takeaway-card { padding: 11px 13px; }
    }

    /* Typography */
    .act-tag {
      font-family: var(--mono); font-size: 11.5px; letter-spacing: 0.16em; text-transform: uppercase;
      color: var(--gold); margin-bottom: 12px; display: inline-flex; align-items: center; gap: 8px;
    }
    .act-tag::before {
      content: ""; width: 22px; height: 1.5px; background: var(--gold); display: inline-block;
    }
    .headline {
      font-size: clamp(28px, 3.9vw, 54px); font-weight: 800; line-height: 1.12;
      letter-spacing: -0.03em;
      background: linear-gradient(120deg, #ffffff 18%, #bae6fd 62%, #f5c451 100%);
      -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    }
    .headline-sm {
      font-size: clamp(23px, 2.85vw, 40px); font-weight: 800; line-height: 1.16;
      letter-spacing: -0.025em; color: #fff;
    }
    .lead {
      font-size: clamp(14px, 1.28vw, 17.5px); color: var(--text-1); line-height: 1.66;
      margin-top: 13px; max-width: 600px;
    }
    .math-plaque {
      margin-top: 15px; padding: 13px 16px; border-radius: 12px;
      background: rgba(5, 10, 24, 0.88); border: 1px solid rgba(56,189,248,0.28);
      font-family: var(--mono); font-size: clamp(11.8px, 1.04vw, 13.5px); color: #e0f2fe;
      line-height: 1.6;
      box-shadow: 0 12px 32px rgba(0,0,0,0.42);
    }
    .math-plaque strong { color: var(--gold); }
    .cite-pin {
      margin-top: 10px; font-family: var(--mono); font-size: 11.5px; color: var(--text-2);
    }
    .cite-pin code { color: var(--cyan); }
    .quote-callout {
      margin-top: 14px; padding: 11px 15px; border-radius: 10px;
      border-left: 3px solid var(--gold);
      background: rgba(245, 196, 81, 0.08);
      font-size: 13.5px; line-height: 1.55; color: #fef3c7;
    }

    /* Visual Frames */
    .viz-frame {
      position: relative; width: 100%; height: 100%; min-height: 330px; max-height: 550px;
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

    /* Act 1 & Act 10 Hero Overlay */
    .hero-canvas-bg {
      position: absolute; inset: 0; width: 100%; height: 100%; z-index: 0; border-radius: 22px;
      overflow: hidden; border: 1px solid rgba(245,196,81,0.18);
      background: radial-gradient(circle at 50% 50%, rgba(15,28,62,0.52) 0%, rgba(3,5,12,0.92) 75%);
    }
    .hero-canvas-bg canvas { width: 100%; height: 100%; display: block; }
    .hero-foreground {
      position: relative; z-index: 2; padding: 24px 32px; border-radius: 20px;
      background: radial-gradient(circle, rgba(3,5,12,0.82) 0%, rgba(3,5,12,0.44) 100%);
      backdrop-filter: blur(5px); max-width: 1060px; width: 100%;
    }
    .hero-metrics {
      display: flex; justify-content: center; flex-wrap: wrap; gap: 26px; margin-top: 22px;
    }
    .hm-item .v { font-size: clamp(22px, 2.4vw, 33px); font-weight: 800; font-family: var(--mono); }
    .hm-item .k { font-size: 11.5px; font-family: var(--mono); letter-spacing: 0.08em; text-transform: uppercase; color: var(--text-2); margin-top: 2px; }

    /* Triptych (Act 7) */
    .triptych {
      width: 100%; display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; margin-top: 16px;
    }
    @media (max-width: 960px) { .triptych { grid-template-columns: 1fr; } }
    .titan-card {
      background: rgba(9, 14, 28, 0.86); border: 1px solid var(--border); border-radius: 16px;
      padding: 15px; display: flex; flex-direction: column; text-align: left; gap: 9px;
    }
    .titan-viz { height: 190px; border-radius: 11px; overflow: hidden; background: #040712; border: 1px solid rgba(148,163,184,0.12); }
    .titan-viz canvas { width: 100%; height: 100%; display: block; }
    .titan-title { font-size: 15.5px; font-weight: 700; color: #fff; }
    .titan-sub { font-size: 13px; color: var(--text-1); line-height: 1.55; }

    /* Interactive Controls on Slides */
    .slider-panel {
      margin-top: 14px; padding: 13px 15px; border-radius: 12px;
      background: rgba(7, 12, 26, 0.88); border: 1px solid rgba(56,189,248,0.32);
    }
    .slider-row { display: flex; justify-content: space-between; font-family: var(--mono); font-size: 12.2px; margin-bottom: 6px; gap: 8px; }
    input[type="range"] { width: 100%; accent-color: var(--gold); cursor: pointer; }
    .stat-mini-grid {
      display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-top: 10px;
    }
    .stat-mini {
      background: rgba(15, 23, 42, 0.82); border: 1px solid rgba(148,163,184,0.16);
      border-radius: 9px; padding: 7px 9px; text-align: left;
    }
    .stat-mini .sm-k { font-size: 10.5px; color: var(--text-2); font-family: var(--mono); }
    .stat-mini .sm-v { font-size: 14.5px; font-weight: 800; font-family: var(--mono); margin-top: 2px; }

    /* Act 5 Cancellation Interactive Widget */
    .cancel-box {
      margin-top: 14px; padding: 14px 16px; border-radius: 13px;
      background: rgba(5, 10, 24, 0.9); border: 1px solid rgba(245, 196, 81, 0.34);
    }
    .cancel-eq {
      font-family: var(--mono); font-size: clamp(12.5px, 1.12vw, 15px);
      line-height: 1.65; color: #e2e8f0;
    }
    .cancel-term {
      display: inline-block; padding: 1px 6px; border-radius: 6px;
      background: rgba(245, 196, 81, 0.16); color: #fde68a; font-weight: 800;
      transition: all 0.25s ease;
    }
    .cancel-box.cancelled .cancel-term {
      background: rgba(244, 63, 94, 0.2); color: #fda4af;
      text-decoration: line-through; opacity: 0.55;
    }
    .cancel-result {
      margin-top: 9px; padding: 8px 11px; border-radius: 9px;
      font-family: var(--mono); font-size: 12.5px; font-weight: 700;
      background: rgba(52, 211, 153, 0.12); border: 1px solid rgba(52, 211, 153, 0.35);
      color: #6ee7b7; display: none;
    }
    .cancel-box.cancelled .cancel-result { display: block; }
    .action-btn {
      margin-top: 10px; padding: 8px 15px; border-radius: 999px; cursor: pointer;
      font-size: 12.5px; font-weight: 700; border: 1px solid rgba(245,196,81,0.6);
      background: linear-gradient(135deg, rgba(245,196,81,0.24), rgba(56,189,248,0.18));
      color: #fef08a; transition: all 0.18s ease;
    }
    .action-btn:hover { transform: translateY(-1px); filter: brightness(1.1); }
    .action-btn.active {
      background: rgba(52, 211, 153, 0.22); border-color: rgba(52, 211, 153, 0.65); color: #a7f3d0;
    }

    .preset-row { display: flex; flex-wrap: wrap; gap: 7px; margin-top: 12px; }
    .p-chip {
      font-family: var(--mono); font-size: 11.5px; padding: 6px 11px; border-radius: 999px;
      background: rgba(15, 23, 42, 0.85); border: 1px solid var(--border); color: var(--text-1);
      cursor: pointer; transition: all 0.16s;
    }
    .p-chip:hover, .p-chip.active {
      border-color: var(--crimson); background: rgba(244,63,94,0.22); color: #fff;
      box-shadow: 0 0 16px rgba(244,63,94,0.28);
    }
    .compact-pill-strip {
      margin-top: 10px; padding: 9px 12px; border-radius: 10px;
      background: rgba(52, 211, 153, 0.08); border: 1px solid rgba(52, 211, 153, 0.28);
      font-size: 12px; color: #a7f3d0; line-height: 1.5;
    }
    .tcb-pre {
      background: rgba(4, 7, 16, 0.92); border: 1px solid rgba(52,211,153,0.32);
      border-radius: 12px; padding: 11px 13px; font-family: var(--mono); font-size: 11.2px;
      line-height: 1.48; color: #e2e8f0; text-align: left; overflow-x: auto; max-height: 175px;
      margin-top: 10px;
    }
    .judge-row { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 10px; }
    .judge-btn {
      padding: 7px 12px; border-radius: 10px; font-size: 12px; font-weight: 700; cursor: pointer;
      background: rgba(15, 23, 42, 0.88); border: 1px solid rgba(148,163,184,0.28); color: #e2e8f0;
      transition: all 0.16s;
    }
    .judge-btn:hover, .judge-btn.picked {
      border-color: var(--gold); background: rgba(245, 196, 81, 0.18); color: #fef08a;
    }
    .judge-feedback {
      margin-top: 8px; padding: 8px 11px; border-radius: 9px; font-size: 12px; line-height: 1.5;
      background: rgba(56, 189, 248, 0.10); border: 1px solid rgba(56, 189, 248, 0.28);
      color: #bae6fd; display: none;
    }
    .judge-feedback.show { display: block; }

    /* Act 10 Takeaway Cards */
    .takeaway-grid {
      display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px;
      margin-top: 16px; width: 100%; text-align: left;
    }
    .takeaway-card {
      background: rgba(8, 14, 30, 0.88); border: 1px solid rgba(245, 196, 81, 0.26);
      border-radius: 14px; padding: 14px 16px; display: flex; flex-direction: column; gap: 6px;
    }
    .tk-num {
      font-family: var(--mono); font-size: 11px; font-weight: 800; letter-spacing: 0.12em;
      color: var(--gold); text-transform: uppercase;
    }
    .tk-title { font-size: 15px; font-weight: 800; color: #fff; line-height: 1.3; }
    .tk-body { font-size: 12.8px; color: var(--text-1); line-height: 1.55; }
    @media (max-width: 900px) { .takeaway-grid { grid-template-columns: 1fr; } }

    /* Act 10 CTA */
    .cta-row { display: flex; flex-wrap: wrap; justify-content: center; gap: 10px; margin-top: 18px; }
    .cta-btn {
      padding: 10px 16px; border-radius: 11px; font-size: 13px; font-weight: 700;
      text-decoration: none; cursor: pointer; border: 1px solid var(--border);
      background: rgba(15, 23, 42, 0.86); color: #fff; transition: all 0.18s;
      display: inline-flex; align-items: center; gap: 7px;
    }
    .cta-btn:hover { transform: translateY(-2px); border-color: var(--cyan); }
    .cta-primary {
      background: linear-gradient(135deg, #f5c451, #fb923c); color: #050811; border: none;
      box-shadow: 0 10px 30px rgba(245,196,81,0.3);
    }
    .cta-primary:hover { filter: brightness(1.08); }
    .cta-cyan {
      background: linear-gradient(135deg, rgba(56,189,248,0.25), rgba(129,140,248,0.28));
      border-color: rgba(56,189,248,0.65); color: #e0f2fe;
    }

    /* Cinema Bottom Subtitle Bar (Documentary Narrator Bridge) */
    .cinema-subtitle {
      position: fixed; bottom: 58px; left: 50%; transform: translateX(-50%); z-index: 38;
      width: min(1040px, 92vw);
      padding: 10px 20px; border-radius: 12px;
      background: rgba(4, 8, 20, 0.88);
      border: 1px solid rgba(245, 196, 81, 0.36);
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.55);
      backdrop-filter: blur(14px);
      display: flex; align-items: center; justify-content: center; gap: 10px;
      text-align: center;
      font-size: clamp(13px, 1.18vw, 15.2px); font-weight: 600; color: #fef9c3;
      line-height: 1.45;
    }
    .sub-dot {
      width: 8px; height: 8px; border-radius: 50%; flex-shrink: 0;
      background: var(--gold); box-shadow: 0 0 10px var(--gold);
    }

    /* Bottom Director Rail */
    .director-bar {
      position: fixed; bottom: 0; left: 0; right: 0; z-index: 40;
      padding: 10px 28px 14px;
      background: linear-gradient(0deg, rgba(3,5,12,0.95) 0%, rgba(3,5,12,0) 100%);
      display: flex; align-items: center; gap: 16px;
    }
    .nav-btn {
      width: 34px; height: 34px; border-radius: 50%; border: 1px solid var(--border);
      background: rgba(15, 23, 42, 0.82); color: #fff; cursor: pointer; font-size: 15px;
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

    /* Mobile Responsive Shell */
    @media (max-width: 768px) {
      html, body { height: 100dvh; overflow: hidden; }
      body { display: flex; flex-direction: column; }
      .topbar {
        position: relative; flex-shrink: 0; z-index: 50;
        padding: calc(8px + env(safe-area-inset-top)) 12px 8px;
        gap: 8px; flex-wrap: nowrap;
        background: rgba(3, 5, 12, 0.92);
        border-bottom: 1px solid rgba(148, 163, 184, 0.14);
        backdrop-filter: blur(14px);
      }
      .brand { font-size: 11px; letter-spacing: 0.1em; gap: 7px; }
      .brand-full { display: none; }
      .brand-short { display: inline; }
      .top-controls { flex-wrap: nowrap; gap: 6px; }
      .primary-controls { display: inline-flex; align-items: center; gap: 6px; }
      .pill { padding: 6px 10px; font-size: 11.5px; gap: 4px; }
      .pill.mobile-more-btn {
        display: inline-flex; align-items: center; justify-content: center;
        min-width: 34px; padding: 6px 9px; font-size: 15px; line-height: 1;
      }
      .secondary-controls {
        display: none;
        position: fixed;
        top: calc(52px + env(safe-area-inset-top));
        right: 12px;
        width: min(260px, calc(100vw - 24px));
        padding: 10px;
        border-radius: 14px;
        background: rgba(6, 11, 24, 0.96);
        border: 1px solid rgba(245, 196, 81, 0.34);
        box-shadow: 0 20px 50px rgba(0, 0, 0, 0.72);
        backdrop-filter: blur(16px);
        flex-direction: column;
        align-items: stretch;
        gap: 8px;
        z-index: 60;
      }
      .secondary-controls.open { display: flex; }
      .secondary-controls .pill {
        width: 100%; justify-content: flex-start; padding: 9px 12px; font-size: 12.5px;
      }

      .deck {
        flex: 1; min-height: 0; width: 100%; height: auto;
        position: relative; z-index: 10;
      }
      .slide {
        position: absolute; inset: 0;
        display: block;
        overflow-y: auto; overflow-x: hidden;
        -webkit-overflow-scrolling: touch;
        padding: 12px 14px 18px;
        transform: translateY(14px);
      }
      .slide.active { transform: translateY(0); }
      .stage-grid, .stage-grid-nebula, .stage-center {
        height: auto; max-height: none; width: 100%; max-width: 100%;
        overflow: visible; align-items: stretch;
      }
      .stage-grid, .stage-grid-nebula {
        grid-template-columns: 1fr; gap: 14px;
      }
      .stage-center { justify-content: flex-start; }
      .act-tag { font-size: 10.5px; letter-spacing: 0.11em; margin-bottom: 8px; }
      .act-tag::before { width: 14px; }
      .headline { font-size: clamp(23px, 6.4vw, 32px); line-height: 1.18; }
      .headline-sm { font-size: clamp(20px, 5.7vw, 28px); line-height: 1.22; }
      .lead { font-size: 13.6px; line-height: 1.6; margin-top: 9px; max-width: 100%; }
      .math-plaque, .quote-callout, .cancel-box {
        margin-top: 11px; padding: 10px 12px; font-size: 12px; line-height: 1.52;
        overflow-wrap: anywhere;
      }
      .cite-pin { margin-top: 8px; font-size: 11px; overflow-wrap: anywhere; }

      .hero-canvas-bg { border-radius: 16px; }
      .hero-foreground {
        margin-top: 22px; padding: 16px 13px 15px; border-radius: 16px; width: 100%;
      }
      .hero-metrics {
        display: grid; grid-template-columns: repeat(2, 1fr); gap: 9px;
        margin-top: 15px; width: 100%;
      }
      .hm-item {
        background: rgba(8, 14, 30, 0.72);
        border: 1px solid rgba(148, 163, 184, 0.16);
        border-radius: 11px; padding: 9px 8px;
      }
      .hm-item .v { font-size: 20px; }
      .hm-item .k { font-size: 10px; letter-spacing: 0.04em; }

      .viz-frame {
        min-height: 235px; height: 255px; max-height: 290px; border-radius: 14px;
      }
      .viz-frame-nebula { min-height: 270px; height: 300px; max-height: 330px; }
      .viz-caption {
        bottom: 8px; left: 8px; right: 8px;
        flex-direction: column; align-items: flex-start; gap: 2px;
        font-size: 10px; line-height: 1.35;
        background: rgba(3, 5, 12, 0.72); padding: 5px 8px; border-radius: 8px;
      }

      .slider-panel { margin-top: 11px; padding: 10px 11px; }
      .slider-row { font-size: 11.2px; gap: 6px; flex-wrap: wrap; }
      .stat-mini-grid { gap: 6px; }
      .stat-mini { padding: 6px 7px; }
      .stat-mini .sm-k { font-size: 9.5px; }
      .stat-mini .sm-v { font-size: 12.5px; }
      .preset-row { margin-top: 9px; gap: 6px; }
      .p-chip { font-size: 11px; padding: 6px 9px; }
      .tcb-pre { max-height: 150px; font-size: 10.6px; padding: 9px; max-width: 100%; }

      .triptych { gap: 11px; margin-top: 11px; }
      .titan-card { padding: 11px; border-radius: 13px; }
      .titan-viz { height: 145px; }
      .titan-title { font-size: 14.2px; }
      .titan-sub { font-size: 12.2px; }

      .takeaway-grid { gap: 9px; margin-top: 12px; }
      .takeaway-card { padding: 11px 12px; border-radius: 12px; }
      .tk-title { font-size: 14px; }
      .tk-body { font-size: 12px; }

      .cta-row {
        display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px;
        margin-top: 14px; width: 100%;
      }
      .cta-btn {
        justify-content: center; text-align: center; padding: 9px 9px;
        font-size: 12px; border-radius: 10px; width: 100%;
      }
      .cta-primary, .cta-cyan { grid-column: 1 / -1; }

      .bottom-chrome {
        display: flex; flex-direction: column; gap: 7px;
        position: relative; flex-shrink: 0; z-index: 40;
        padding: 7px 12px calc(10px + env(safe-area-inset-bottom));
        background: linear-gradient(180deg, rgba(3, 5, 12, 0.86) 0%, rgba(3, 5, 12, 0.98) 32%);
        border-top: 1px solid rgba(148, 163, 184, 0.14);
        backdrop-filter: blur(14px);
      }
      .cinema-subtitle {
        position: static; transform: none; width: 100%;
        padding: 7px 10px; border-radius: 10px; gap: 8px;
        font-size: 11.6px; line-height: 1.4;
        text-align: left; justify-content: flex-start;
        box-shadow: none;
      }
      .sub-dot { width: 6px; height: 6px; }
      .director-bar {
        position: static; padding: 0; background: none; gap: 10px;
      }
      .nav-btn { width: 32px; height: 32px; font-size: 14px; }
      .segments { gap: 4px; }
      .seg { height: 4px; }
      .act-counter { font-size: 11px; min-width: 44px; }
    }
  </style>
</head>
<body>
  <canvas id="bg-stars"></canvas>

  <header class="topbar">
    <div class="brand">
      <span class="brand-orb"></span>
      <span class="brand-full" data-i18n="brand">GRH ATLAS · DOCUMENTARY STORY</span>
      <span class="brand-short">GRH ATLAS</span>
    </div>
    <div class="top-controls">
      <div class="primary-controls">
        <button class="pill pill-mode" id="btn-mode">🎬 Story Mode</button>
        <button class="pill" id="btn-lang">切换中文</button>
        <button class="pill mobile-more-btn" id="btn-more-mobile" aria-expanded="false" aria-controls="top-more-drawer" aria-label="More options">⋯</button>
      </div>
      <div class="secondary-controls" id="top-more-drawer">
        <button class="pill" id="btn-sound">🔇 Sound Off</button>
        <button class="pill pill-gold" id="btn-cinema">▶ Play 60s Cinema</button>
        <a class="pill" id="btn-top-mp4" href="media/grh-atlas-cinema-1080p.mp4" download="grh-atlas-cinema-1080p.mp4" data-i18n="btn_dl_mp4">⬇ 1080p MP4</a>
        <a class="pill" href="observatory.html" data-i18n="btn_obs">Deep Observatory ↗</a>
        <a class="pill" id="btn-top-github" href="https://github.com/zhangcy122/grh-atlas" target="_blank" rel="noopener" data-i18n="btn_github">★ Star</a>
      </div>
    </div>
  </header>

  <main class="deck" id="deck">
    <!-- ACT 1: 1859 BERLIN 8-PAGE MANUSCRIPT -->
    <section class="slide active" data-act="0">
      <div class="stage-center">
        <div class="hero-canvas-bg"><canvas id="c-act0"></canvas></div>
        <div class="hero-foreground">
          <div class="act-tag" data-i18n="a1_tag">ACT 01 · 1859 BERLIN · AN 8-PAGE MYSTERY</div>
          <h1 class="headline" data-i18n="a1_h1">An 8-Page Paper from 1859<br/>Stumped Humanity for 167 Years.</h1>
          <p class="lead" style="margin:13px auto 0;" data-i18n="a1_p">
            In 1859, 33-year-old Bernhard Riemann submitted an 8-page paper in Berlin and casually left one conjecture “set aside for now.” Every credit-card payment you make relies on prime numbers (2, 3, 5, 7, 11…) — yet primes appear as chaotic as static. Solving their secret carries a $1,000,000 prize.
          </p>
          <div class="hero-metrics">
            <div class="hm-item"><div class="v" style="color:var(--gold)" id="hm-v1">1859</div><div class="k" data-i18n="m_1">8-PAGE PAPER</div></div>
            <div class="hm-item"><div class="v" style="color:var(--cyan)" id="hm-decls">167 yrs</div><div class="k" data-i18n="m_2">UNSOLVED MYSTERY</div></div>
            <div class="hm-item"><div class="v" style="color:var(--emerald)" id="hm-v3">$1M</div><div class="k" data-i18n="m_3">MILLENNIUM PRIZE</div></div>
            <div class="hm-item"><div class="v" style="color:var(--indigo)" id="hm-v4">477k</div><div class="k" data-i18n="m_4">2026 PROOF LINES</div></div>
          </div>
        </div>
      </div>
    </section>

    <!-- ACT 2: PRIME FAIR COIN-FLIP LAW (INTERACTIVE SIEVE LAB) -->
    <section class="slide" data-act="1">
      <div class="stage-grid">
        <div>
          <div class="act-tag" data-i18n="a2_tag">ACT 02 · INSIGHT #1 · THE COIN-FLIP LAW</div>
          <h2 class="headline-sm" data-i18n="a2_h1">Do Primes Obey a<br/>Cosmic Coin-Flip Law?</h2>
          <p class="lead" data-i18n="a2_p">
            Flip a fair coin 100 times and heads deviate from 50 by roughly <strong>±√100 = ±10</strong>; flip 10,000 times and the drift stays near <strong>±√10,000 = ±100</strong>. The Riemann Hypothesis bets prime counts behave just like nature’s fairest coin: up to any <em>x</em>, the prime wobble never escapes the golden <strong>±√x</strong> corridor.
          </p>
          <div class="slider-panel">
            <div class="slider-row">
              <span data-i18n="a2_slider_lbl">Test Real Primes up to <strong>x</strong>:</span>
              <span id="prime-x-val" style="color:var(--gold);font-weight:800;">x = 10,000</span>
            </div>
            <input type="range" id="prime-coin-slider" min="0" max="5" step="1" value="3" />
            <div class="stat-mini-grid">
              <div class="stat-mini"><div class="sm-k" data-i18n="pm_actual">REAL PRIMES</div><div class="sm-v" id="pm-v-real" style="color:var(--cyan);">1,229</div></div>
              <div class="stat-mini"><div class="sm-k" data-i18n="pm_err">ACTUAL WOBBLE</div><div class="sm-v" id="pm-v-err" style="color:var(--emerald);">17</div></div>
              <div class="stat-mini"><div class="sm-k" data-i18n="pm_limit">COIN CORRIDOR √x</div><div class="sm-v" id="pm-v-sqrt" style="color:var(--gold);">±100</div></div>
            </div>
          </div>
        </div>
        <div class="viz-frame">
          <canvas id="c-act1"></canvas>
          <div class="viz-caption"><span data-i18n="a2_cap_l">REAL PRIME ERROR (LIVE SIEVE)</span><span data-i18n="a2_cap_r">GOLD CORRIDOR = FAIR COIN ±√x</span></div>
        </div>
      </div>
    </section>

    <!-- ACT 3: 2026 HUMAN + AI SHOCKWAVE -->
    <section class="slide" data-act="2">
      <div class="stage-grid">
        <div>
          <div class="act-tag" data-i18n="a3_tag">ACT 03 · 2026 · THE UNREAD MONOLITH</div>
          <h2 class="headline-sm" data-i18n="a3_h1">477,124 Lines of Code.<br/>Zero Human Readers.</h2>
          <p class="lead" data-i18n="a3_p">
            In 2026, mathematician <strong>Levent Alpöge</strong> and colleagues at <strong>Anthropic</strong>, working with <strong>Claude</strong>, released a 477,124-line Lean 4 proof verified by computer with zero errors. Its README delivered a chilling historic note:
          </p>
          <div class="quote-callout" data-i18n="a3_quote">
            “The proof has passed machine checks only. No mathematician has read it through, and no paper comes with it.”
          </div>
          <div class="math-plaque" data-i18n="a3_plaque">
            <strong>Scale:</strong> 803 code files · 53 acyclic layers · <strong>23,132</strong> machine-verified steps · <strong>0</strong> logic gaps
          </div>
        </div>
        <div class="viz-frame">
          <canvas id="c-act2"></canvas>
          <div class="viz-caption"><span data-i18n="a3_cap_l">803-FILE 53-LAYER PROOF PYRAMID</span><span data-i18n="a3_cap_r">GOLD: TOP 38 LINES · CYAN: NEW PROOF · INDIGO: BASE</span></div>
        </div>
      </div>
    </section>

    <!-- ACT 4: REVERSAL #1 - LOCK ONE CEILING -->
    <section class="slide" data-act="3">
      <div class="stage-grid">
        <div>
          <div class="act-tag" data-i18n="a4_tag">ACT 04 · REVERSAL #1 · CHANGE THE BATTLEFIELD</div>
          <h2 class="headline-sm" data-i18n="a4_h1">Don't Hunt Infinite Ghosts.<br/>Lock One Ceiling Instead.</h2>
          <p class="lead" data-i18n="a4_p">
            For 167 years, mathematicians tried to prove zero counterexample “ghosts” lurked anywhere in an infinite ocean — a brutal frontal assault. This proof flips the board: prove prime fluctuations <strong>never break through one upper ceiling</strong>, and a century-old math law automatically wipes every ghost off the forbidden zone!
          </p>
          <div class="math-plaque" data-i18n="a4_plaque">
            <strong>Reusable Playbook #1:</strong> Can't chase infinitely many failures? Lock one directional ceiling &nbsp;⟹&nbsp; <strong>All counterexamples vanish!</strong>
          </div>
          <div class="cite-pin" data-i18n="a4_cite">Pivot files: <code>OneSidedBound.lean</code> · <code>Criterion.lean</code></div>
        </div>
        <div class="viz-frame">
          <canvas id="c-act3"></canvas>
          <div class="viz-caption"><span data-i18n="a4_cap_l">PRIME WOBBLE TRAPPED BELOW CEILING</span><span data-i18n="a4_cap_r">FORBIDDEN ZONE CLEARED AUTOMATICALLY</span></div>
        </div>
      </div>
    </section>

    <!-- ACT 5: REVERSAL #2 - CONCRETE CANCELLATION SQUEEZE -->
    <section class="slide" data-act="4">
      <div class="stage-grid">
        <div>
          <div class="act-tag" data-i18n="a5_tag">ACT 05 · REVERSAL #2 · SANDWICH &amp; CANCEL</div>
          <h2 class="headline-sm" data-i18n="a5_h1">Weigh an Invisible Ant<br/>by Cancelling 10,000 Tons.</h2>
          <p class="lead" data-i18n="a5_p">
            Prime errors are too faint to weigh directly. So the proof embeds the tiny “ant” inside a <strong>10,000-ton giant</strong> measured from both below and above — then cancels the identical <strong>10,000</strong> from both sides in one stroke! Click below to execute the cancellation yourself:
          </p>
          <div class="cancel-box" id="cancel-box">
            <div class="cancel-eq" id="cancel-eq"></div>
            <div class="cancel-result" id="cancel-result"></div>
            <button class="action-btn" id="btn-cancel-squeeze" data-i18n="btn_cancel">⚡ Cancel 10,000 from Both Sides</button>
          </div>
          <div class="cite-pin" data-i18n="a5_cite">Core cancellation engine: <code>New/Reduction/MainInequality.lean#L87</code></div>
        </div>
        <div class="viz-frame">
          <canvas id="c-act4"></canvas>
          <div class="viz-caption"><span data-i18n="a5_cap_l">TWO-SIDED SANDWICH SQUEEZE</span><span data-i18n="a5_cap_r">SHARED 10,000 MAIN TERM EVAPORATES</span></div>
        </div>
      </div>
    </section>

    <!-- ACT 6: REVERSAL #3 - PAPER STACKING AMPLIFIER -->
    <section class="slide" data-act="5">
      <div class="stage-grid">
        <div>
          <div class="act-tag" data-i18n="a6_tag">ACT 06 · REVERSAL #3 · STACKING TO BEAT NOISE</div>
          <h2 class="headline-sm" data-i18n="a6_h1">Measure One Sheet of Paper?<br/>Stack √x Sheets First!</h2>
          <p class="lead" data-i18n="a6_p">
            How do you measure a 0.1 mm sheet of paper with a clunky 1 mm ruler? Stack <strong>100 sheets</strong>, measure the stack, and divide by 100 — shrinking error 100×! The proof clones the ant into a <strong>√x-story tower</strong> and divides by √x, locking the error straight inside Act 2’s coin-flip golden line.
          </p>
          <div class="slider-panel">
            <div class="slider-row">
              <span data-i18n="a6_slider_lbl">Stack Height Exponent: <strong>layers = x<sup>α</sup></strong></span>
              <span id="k-alpha-val" style="color:var(--gold);font-weight:700;">α = 0.50 (√x)</span>
            </div>
            <input type="range" id="k-alpha-slider" min="0.00" max="0.60" step="0.01" value="0.50" />
            <div id="k-alpha-verdict" style="font-family:var(--mono);font-size:12px;margin-top:8px;color:var(--emerald);"></div>
          </div>
          <div class="cite-pin" data-i18n="a6_cite">Tower scaling: <code>New/Reduction/OneSidedBound.lean#L33</code></div>
        </div>
        <div class="viz-frame">
          <canvas id="c-act5"></canvas>
          <div class="viz-caption"><span data-i18n="a6_cap_l">STACKED AMPLIFIER TOWER</span><span data-i18n="a6_cap_r">DIVIDING BY √x LOCKS THE GOLDEN LINE</span></div>
        </div>
      </div>
    </section>

    <!-- ACT 7: BEHIND THE SCENES - THREE HEAVY ENGINES -->
    <section class="slide" data-act="6">
      <div class="stage-center" style="align-items:stretch;text-align:left;">
        <div style="display:flex;justify-content:space-between;align-items:flex-end;flex-wrap:wrap;gap:12px;">
          <div>
            <div class="act-tag" data-i18n="a7_tag">ACT 07 · BEHIND THE SCENES · 180K CORE LINES</div>
            <h2 class="headline-sm" data-i18n="a7_h1">Three Heavy Engines Forged to Hold That One Squeeze.</h2>
          </div>
          <div class="cite-pin" style="margin:0;" data-i18n="a7_cite"><code>Engine A (47.7k)</code> · <code>Engine B (59.2k)</code> · <code>Engine C (73.8k)</code></div>
        </div>
        <div class="triptych">
          <div class="titan-card">
            <div class="titan-viz"><canvas id="c-act6a"></canvas></div>
            <div class="titan-title" style="color:var(--cyan)" data-i18n="tA_title">Engine A · The Top Press (47.7k lines)</div>
            <div class="titan-sub" data-i18n="tA_sub">Pushes the upper ceiling down while planting the prime-error “ant” cleanly inside the top deduction.</div>
          </div>
          <div class="titan-card">
            <div class="titan-viz"><canvas id="c-act6b"></canvas></div>
            <div class="titan-title" style="color:var(--emerald)" data-i18n="tB_title">Engine B · Leak-Proof Coverage (59.2k lines)</div>
            <div class="titan-sub" data-i18n="tB_sub">Largest folder in the repo: proves the toolkit covers 99.9% of the space so no loophole can slip through.</div>
          </div>
          <div class="titan-card">
            <div class="titan-viz"><canvas id="c-act6c"></canvas></div>
            <div class="titan-title" style="color:var(--gold)" data-i18n="tC_title">Engine C · The Grid Jack (73.8k lines)</div>
            <div class="titan-sub" data-i18n="tC_sub">Toughest lift: slices the massive floor into tiny squares and props every single one up from underneath.</div>
          </div>
        </div>
      </div>
    </section>

    <!-- ACT 8: 3D ZERO-TOLERANCE DOMINO STRESS TEST + 4.23x COMPACT BONUS -->
    <section class="slide" data-act="7">
      <div class="stage-grid stage-grid-nebula">
        <div>
          <div class="act-tag" data-i18n="a8_tag">ACT 08 · ZERO-TOLERANCE 3D STRESS TEST</div>
          <h2 class="headline-sm" data-i18n="a8_h1">Pull One Brick.<br/>Watch the 53-Floor Proof Shatter.</h2>
          <p class="lead" data-i18n="a8_p">
            In prose, a typo barely matters. In mathematics, one cracked lemma topples everything above it. Pull any real module below to watch red domino shockwaves race up the 803-file 3D tower!
          </p>
          <div class="preset-row" id="nebula-presets">
            <button class="p-chip active" data-mod="New.UpperBound.Objects.Rows" data-i18n="chip_rows">Pull: Top Press Hub</button>
            <button class="p-chip" data-mod="New.Reduction.MainInequality" data-i18n="chip_star">Pull: Cancellation Core</button>
            <button class="p-chip" data-mod="New.Spanning.SecondMoment.SpanningTheorem" data-i18n="chip_b">Pull: Engine B Coverage</button>
            <button class="p-chip" data-mod="New.Determinant.Twist.LongForms" data-i18n="chip_c">Pull: Engine C Jack</button>
            <button class="p-chip" data-mod="Lib.Base" data-i18n="chip_base">Pull: Ground Base</button>
          </div>
          <div class="math-plaque" id="nebula-readout" style="border-color:rgba(244,63,94,0.45);">
            Loading 3D collapse telemetry...
          </div>
          <div class="compact-pill-strip" data-i18n="a8_compact_bonus">
            <strong>Bonus Twist:</strong> The team also compressed all 477,124 lines by <strong>4.23×</strong> into a <strong>112,827-line</strong> compact edition — cutting 364,297 lines with the exact same 5 theorems intact.
          </div>
        </div>
        <div class="viz-frame viz-frame-nebula" style="max-height:580px;">
          <canvas id="c-act7"></canvas>
          <div class="viz-caption"><span data-i18n="a8_cap_l">3D ROTATING TOWER · 803 REAL FILES · 1,733 LINKS</span><span data-i18n="a8_cap_r">GOLD BOLT = FASTEST CRACK TO THE ROOF</span></div>
        </div>
      </div>
    </section>

    <!-- ACT 9: THE FINAL CLIFFHANGER - WHY HASN'T THE $1M PRIZE BEEN AWARDED? -->
    <section class="slide" data-act="8">
      <div class="stage-grid">
        <div>
          <div class="act-tag" data-i18n="a9_tag">ACT 09 · THE TWIST · WHY NO $1M PRIZE YET?</div>
          <h2 class="headline-sm" data-i18n="a9_h1">The Robot Signed Off.<br/>Why Are Humans Still Judging?</h2>
          <p class="lead" data-i18n="a9_p">
            Lean 4 guarantees zero arithmetic slips across all 477,124 lines — but a robot referee cannot answer two human gates: (1) does the top <strong>38-line contract</strong> state Riemann’s genuine 1859 problem? (2) are all <strong>228 textbook references</strong> pinned cleanly (66 exact pages verified, 122 files still open)?
          </p>
          <pre class="tcb-pre" id="k-tcb-code"></pre>
          <div class="judge-row" id="judge-btns">
            <button class="judge-btn" data-judge="pass" data-i18n="j_pass">🏆 Pass: 38 lines match, breakthrough!</button>
            <button class="judge-btn" data-judge="wait" data-i18n="j_wait">🔍 Hold Prize: Finish human audit first</button>
          </div>
          <div class="judge-feedback" id="judge-feedback"></div>
        </div>
        <div class="viz-frame">
          <canvas id="c-act8"></canvas>
          <div class="viz-caption"><span data-i18n="a9_cap_l">HUMAN AUDIT SURFACE (38-LINE CONTRACT + 228 CITATIONS)</span><span data-i18n="a9_cap_r">66 EXACT PAGES CONFIRMED · 162 OPEN · 122 UNCHECKED</span></div>
        </div>
      </div>
    </section>

    <!-- ACT 10: YOUR 3 TAKEAWAY CARDS -->
    <section class="slide" data-act="9">
      <div class="stage-center">
        <div class="hero-canvas-bg"><canvas id="c-act9"></canvas></div>
        <div class="hero-foreground">
          <div class="act-tag" data-i18n="a10_tag">ACT 10 · WHAT YOU WALK AWAY WITH</div>
          <h2 class="headline" data-i18n="a10_h1">3 Lasting Insights You Can<br/>Explain at Dinner Tonight.</h2>
          <div class="takeaway-grid">
            <div class="takeaway-card">
              <div class="tk-num" data-i18n="tk1_num">TAKEAWAY 01 · THE MYSTERY</div>
              <div class="tk-title" data-i18n="tk1_title">Primes &amp; the Fair Coin ±√x Law</div>
              <div class="tk-body" data-i18n="tk1_body">The Riemann Hypothesis asks whether prime counts wobble like nature’s fairest coin — never drifting beyond ±√x from their smooth curve.</div>
            </div>
            <div class="takeaway-card">
              <div class="tk-num" data-i18n="tk2_num">TAKEAWAY 02 · THE PLAYBOOK</div>
              <div class="tk-title" data-i18n="tk2_title">Flip, Cancel, and Stack</div>
              <div class="tk-body" data-i18n="tk2_body">Stuck on a 167-year frontal assault? Lock one ceiling, embed the tiny signal in a 10,000-ton sandwich to cancel background, then stack √x copies to crush noise.</div>
            </div>
            <div class="takeaway-card">
              <div class="tk-num" data-i18n="tk3_num">TAKEAWAY 03 · THE AI ERA</div>
              <div class="tk-title" data-i18n="tk3_title">Trust Compression (38 vs 477k)</div>
              <div class="tk-body" data-i18n="tk3_body">When human-AI proofs grow longer than any human can read, trust shifts from reading every line to verifying the 38-line top contract while machines guarantee the 477k steps below.</div>
            </div>
          </div>
          <div class="cta-row">
            <button class="cta-btn cta-primary" id="btn-copy-takeaways" data-i18n="cta_copy">📋 Copy 3 Takeaways</button>
            <button class="cta-btn cta-cyan" id="btn-cta-mode" data-i18n="cta_mode">🎓 Switch to Expert Math Mode</button>
            <button class="cta-btn" id="btn-replay" data-i18n="cta_replay">▶ Replay 60s Cinema</button>
            <a class="cta-btn" href="observatory.html" data-i18n="cta_obs">Launch Deep Observatory →</a>
            <a class="cta-btn" id="btn-cta-mp4" href="media/grh-atlas-cinema-1080p.mp4" download="grh-atlas-cinema-1080p.mp4" data-i18n="cta_dl_mp4">⬇ 1080p MP4</a>
            <a class="cta-btn" href="og-preview.png" download="grh-atlas-3d-nebula.png" data-i18n="cta_dl_png">⬇ 3D Poster PNG</a>
            <a class="cta-btn" href="https://github.com/zhangcy122/grh-atlas" target="_blank" rel="noopener" data-i18n="cta_star">★ GitHub</a>
          </div>
        </div>
      </div>
    </section>
  </main>

  <div class="bottom-chrome">
    <div class="cinema-subtitle" id="cinema-subtitle" aria-live="polite">
      <span class="sub-dot"></span>
      <span id="cinema-subtitle-text"></span>
    </div>

    <footer class="director-bar">
      <button class="nav-btn" id="btn-prev" aria-label="Previous Act">←</button>
      <div class="segments" id="segments"></div>
      <div class="act-counter" id="act-counter">01 / 10</div>
      <button class="nav-btn" id="btn-next" aria-label="Next Act">→</button>
    </footer>
  </div>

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

    document.getElementById('k-tcb-code').textContent = (meta.tcb_snippets['Statements.lean'] || '').trim();

    // Deterministic Sieve of Eratosthenes up to 100,000 for Act 2 Live Prime Coin-Flip Lab
    const MAX_PRIME_N = 100000;
    const isComposite = new Uint8Array(MAX_PRIME_N + 1);
    for (let i = 2; i * i <= MAX_PRIME_N; i++) {
      if (!isComposite[i]) {
        for (let j = i * i; j <= MAX_PRIME_N; j += i) isComposite[j] = 1;
      }
    }
    const piTable = new Int32Array(MAX_PRIME_N + 1);
    const liTable = new Float64Array(MAX_PRIME_N + 1);
    let pCount = 0;
    let liAcc = 1.0451637801; // Li(2)
    for (let n = 2; n <= MAX_PRIME_N; n++) {
      if (!isComposite[n]) pCount++;
      piTable[n] = pCount;
      if (n > 2) {
        liAcc += 0.5 * (1 / Math.log(n - 1) + 1 / Math.log(n));
      }
      liTable[n] = liAcc;
    }
    const PRIME_STOPS = [100, 500, 2000, 10000, 50000, 100000];

    // 2x2 Content Matrix: COPY[mode][lang]
    // Layperson Chinese strictly avoids unexplained PhD jargon and hollow clichés.
    const COPY = {
      layperson: {
        zh: {
          brand: 'GRH ATLAS · 世纪悬案纪录片',
          btn_dl_mp4: '⬇ 下载中文 1080p 视频',
          btn_obs: '深度观测站 ↗',
          btn_github: '★ Star',
          a1_tag: '第一幕 · 1859 年的 8 页手稿',
          a1_h1: '一篇 1859 年的 8 页论文，<br/>困住了全人类 167 年。',
          a1_p: '1859 年，33 岁的德国数学家黎曼在柏林交出一篇仅 <strong>8 页</strong> 的手稿，顺手留下一句“暂时搁置”的猜想。你每次手机支付、刷银行卡，背后都靠素数（2、3、5、7、11……）当锁芯——可素数表面上像乱码一样毫无规律。破解它的秘密，悬赏 <strong>100 万美元</strong>。',
          m_1: '柏林 8 页手稿', m_2: '困住全人类', m_3: '世纪悬赏', m_4: '2026 机器代码',
          a2_tag: '第二幕 · 顿悟① · 素数的抛硬币法则',
          a2_h1: '素数的出现，<br/>竟然像宇宙最公平的硬币？',
          a2_p: '抛 100 次公平硬币，正面次数会围绕 50 上下晃动，偏差大致在 <strong>±√100 = ±10</strong> 以内；抛 10,000 次，偏差在 <strong>±√10,000 = ±100</strong> 以内。<strong>黎曼猜想赌的就是</strong>：前 x 个数里的素数个数，误差永远乖乖待在 <strong>±√x</strong> 黄金轨道里！拖动下面滑块亲眼验证：',
          a2_slider_lbl: '拖动范围，实测前 <strong>x</strong> 个数里的真实素数：',
          pm_actual: '真实素数个数', pm_err: '实际误差', pm_limit: '硬币轨道 √x',
          a2_cap_l: '浏览器实时筛出的真实素数误差波', a2_cap_r: '金色喇叭口 = 公平硬币 ±√x 生死轨道',
          a3_tag: '第三幕 · 2026 惊雷 · 无人通读的巨著',
          a3_h1: '47.7 万行代码通过机器校验。<br/>却没有一位人类通读过。',
          a3_p: '2026 年，数学家 <strong>Levent Alpöge</strong> 与 <strong>Anthropic</strong> 团队借助 <strong>Claude</strong>，公开了一份 477,124 行 Lean 4 证明代码，电脑从头到尾校验零报错。但仓库说明里冷冷写下两句震撼历史的话：',
          a3_quote: '“这份证明仅通过了机器校验。没有任何一位数学家通读过，也没有配套论文。”',
          a3_plaque: '<strong>工程体量：</strong>803 个文件 · 53 层大厦 · <strong>23,132</strong> 个电脑验完的步骤 · <strong>0</strong> 处逻辑漏洞',
          a3_cap_l: '803 个真实文件堆起的 53 层大厦', a3_cap_r: '金：顶层 38 行 · 青：新证明 · 紫：底座库',
          a4_tag: '第四幕 · 破局反转一 · 换战场',
          a4_h1: '别在大海里逐个抓反例。<br/>把天花板锁死就行！',
          a4_p: '前人卡死 167 年，是因为总想在无穷大的数字海洋里把每个“反例幽灵”逐个抓出来消灭——大海无边，正面死路一条！这份证明干脆<strong>掀翻棋盘</strong>：不抓幽灵了！只要单边证明素数波动<strong>永远冲不破一道上限天花板</strong>，一条百年数学铁律就会像拉闸断电一样，把禁区反例瞬间清零！',
          a4_plaque: '<strong>可迁移心法①：</strong>无穷多坏情况堵不完？找一条单向铁律封死上限 &nbsp;⟹&nbsp; <strong>禁区反例自动清零！</strong>',
          a4_cite: '核心转折文件：<code>OneSidedBound.lean</code> · <code>Criterion.lean</code>',
          a4_cap_l: '左侧：素数波动被金色天花板压死', a4_cap_r: '右侧：禁区反例自动湮灭清零',
          a5_tag: '第五幕 · 破局反转二 · 借巨物称微尘',
          a5_h1: '怎么称一只看不见的蚂蚁？<br/>让 10,000 吨自己抵消！',
          a5_p: '素数误差太微弱，直接称全被噪音淹没。证明使出从古希腊算圆周率到现代物理最狠的一招——<strong>夹逼对消</strong>：故意把蚂蚁塞进 <strong>10,000 吨</strong>巨箱，下界顶出底线、上界压出顶线，再把两边一模一样的 <strong>10,000</strong> 同时划掉！点下面按钮亲手对消：',
          btn_cancel: '⚡ 一键划掉两边的 10,000！',
          a5_cite: '对消核心机关：<code>New/Reduction/MainInequality.lean 第 87 行</code>',
          a5_cap_l: '上下夹逼“10,000 吨巨箱 + 蚂蚁”', a5_cap_r: '点击按钮触发 10,000 主项瞬间蒸发',
          a6_tag: '第六幕 · 破局反转三 · 叠纸测厚度',
          a6_h1: '用普通尺子量一张纸的厚度？<br/>先叠 √x 张再除以 √x！',
          a6_p: '拿一把最小刻度 1 毫米的尺子，怎么量出 0.1 毫米纸的厚度？把 <strong>100 张纸</strong>叠在一起量再除以 100，误差瞬间缩小 100 倍！证明把蚂蚁叠成一座 <strong>√x 层高塔</strong>一起夹逼再除以 √x，刚好压进第二幕的抛硬币黄金线。拖滑块把塔变矮试试！',
          a6_slider_lbl: '叠层高度指数：<strong>层数 = x<sup>α</sup></strong>',
          a6_cite: '高塔尺度设定：<code>OneSidedBound.lean 第 33 行</code>',
          a6_cap_l: '左右双塔叠层放大微弱信号', a6_cap_r: '除以 √x 刚好卡进抛硬币黄金线',
          a7_tag: '第七幕 · 幕后三军会战 · 18 万行核心代码',
          a7_h1: '蓝图三招说完，幕后三支重型引擎撑起整次夹逼。',
          a7_cite: '<code>A 军（4.77 万行）</code> · <code>B 军（5.92 万行）</code> · <code>C 军（7.38 万行）</code>',
          tA_title: 'A 军 · 压顶引擎（4.77 万行）',
          tA_sub: '从上方死压天花板，同时把想测量的“素数误差蚂蚁”精准刻进上界扣分项。',
          tB_title: 'B 军 · 补漏引擎（5.92 万行，最重一仗）',
          tB_sub: '全仓最庞大的模块：证明手里的数学工具足够铺满 99.9% 的空间，不留任何钻空子的缝隙。',
          tC_title: 'C 军 · 托底引擎（7.38 万行，最苦一仗）',
          tC_sub: '把沉重的 10,000 吨底座拆成密密麻麻的小方格逐格顶住，确保底板绝不塌陷。',
          a8_tag: '第八幕 · 零容错 3D 压力测试',
          a8_h1: '抽掉一块砖。<br/>看 53 层百年证明瞬间雪崩。',
          a8_p: '写文章错一个字无伤大雅，但数学证明是 100% 零容错的连锁塔。点击下面任意承重模块把它抽掉，亲眼看红色裂纹如何一路冲上 53 层楼顶、当场击碎最终结论！',
          chip_rows: '抽掉：A军压顶枢纽', chip_star: '抽掉：对消核心', chip_b: '抽掉：B军补漏引擎', chip_c: '抽掉：C军托底引擎', chip_base: '抽掉：底层地基',
          a8_compact_bonus: '<strong>顺带彩蛋：</strong>作者团队还把 477,124 行原版极限压缩 <strong>4.23 倍</strong>成 <strong>112,827 行</strong>精简版（净省 364,297 行），5 大顶层结论一字不差。',
          a8_cap_l: '真 3D 旋转大楼 · 803 个真实文件 · 1,733 条连线', a8_cap_r: '金色闪电 = 直击楼顶的最短断裂链',
          a9_tag: '第九幕 · 终极悬念 · 为什么百万美元还没发？',
          a9_h1: '机器人验完零报错。<br/>为什么 100 万美元还没发？',
          a9_p: '电脑能 100% 担保中间 47.7 万行绝不算错一步，却管不了两道大门：① 最顶上 <strong>38 行合同</strong>写的是不是 1859 年的真·黎曼猜想？② 引用的 <strong>228 处参考书</strong>（目前仅 66 处核实页码，另有 122 文件未查）有没有抄错？全世界的数学家正在终审这 38 行！',
          j_pass: '🏆 给通过：38行定义对得上就是真突破',
          j_wait: '🔍 暂缓发奖：必须等人类查完最后两道门',
          a9_cap_l: '人类最小终审面：38 行顶层合同 + 228 条文献', a9_cap_r: '66 处精确页码已核 · 162 待定 · 122 未查',
          a10_tag: '第十幕 · 看完这 2 分钟，你带走的 3 张知识底牌',
          a10_h1: '今晚餐桌上，你能用 60 秒<br/>给朋友讲透这 3 件事。',
          tk1_num: '底牌 01 · 看懂百年悬案',
          tk1_title: '素数遵守“公平硬币 ±√x 律”',
          tk1_body: '黎曼猜想不是玄学——它赌的是宇宙造素数像抛最公平的硬币，前 x 个数里的误差永远被锁在 ±√x 黄金轨道内。',
          tk2_num: '底牌 02 · 学会破局三连击',
          tk2_title: '换战场 → 夹逼对消 → 叠纸缩误差',
          tk2_body: '正面硬刚 167 年碰壁？改用单侧封顶清反例，借 10,000 吨巨箱对消露蚂蚁，再叠 √x 层取平均直接压进生死线。',
          tk3_num: '底牌 03 · 看清 AI 时代新规则',
          tk3_title: '信任压缩：38 行管住 47 万行',
          tk3_body: '当 AI 证明长到人类读不完，真理不再靠通读全文，而靠“机器人验 47 万行过程 + 人类终审 38 行顶层合同”——百万美元终局待揭晓。',
          cta_copy: '📋 复制 3 张底牌（聊资/分享）',
          cta_mode: '🎓 切换「数学专家版」看原公式',
          cta_replay: '▶ 重播 60 秒纪录片',
          cta_obs: '进入 803 文件深度观测站 →',
          cta_dl_mp4: '⬇ 中文 1080p MP4',
          cta_dl_png: '⬇ 3D 星云海报',
          cta_star: '★ GitHub',
          sub0: '167 年来，人类想弄明白的其实只有一个极简单的问题：素数到底是瞎乱跳，还是藏着规律？点下一页亲眼看穿它 →',
          sub1: '超级计算机验算了前十万亿个点全都没超标——可验算一亿亿次也不算证明。直到 2026 年，一件破天荒的事发生了…… →',
          sub2: '47.7 万行相当于 60 本长篇小说！别急着硬啃代码——先看他们怎么绕开困住人类 167 年的死胡同…… →',
          sub3: '可迁移心法①：抓不完无穷多坏情况，就锁死一侧天花板！可新难题立刻砸脸：素数误差太微弱，根本没秤能直接称，怎么办？ →',
          sub4: '可迁移心法②：测不准小信号，就包进大系统双边夹逼再消掉主项！但只称一次误差还是远远超过 √x，怎么把精度拉满？ →',
          sub5: '可迁移心法③：叠 √x 张纸一起量再除以 √x，刚好卡进抛硬币生死线！但真要在数学世界撑起这次夹逼，背后动用了多少工程？ →',
          sub6: '三军加上底座，堆出 803 个文件、53 层摩天大厦——这么庞大，如果其中哪怕一块砖裂了，整座证明会不会瞬间雪崩？ →',
          sub7: '到这里，你一定想问那个最刺激的问题：既然电脑从第一行到最后一行验完零报错，为什么 100 万美元大奖至今还没发出去？ →',
          sub8: '人类历史上第一次，AI 与数学家交出了一份长到没人读完的世纪证明——临走前，把这 3 张真正属于你的认知底牌带走 →',
          sub9: '点上方按钮可一键复制 3 张底牌发给朋友，或切「数学专家版」看硬核原始公式、进 803 文件深度观测站亲自拆积木！'
        },
        en: {
          brand: 'GRH ATLAS · DOCUMENTARY STORY',
          btn_dl_mp4: '⬇ 1080p MP4',
          btn_obs: 'Deep Observatory ↗',
          btn_github: '★ Star',
          a1_tag: 'ACT 01 · 1859 BERLIN · AN 8-PAGE MYSTERY',
          a1_h1: 'An 8-Page Paper from 1859<br/>Stumped Humanity for 167 Years.',
          a1_p: 'In 1859, 33-year-old Bernhard Riemann submitted an 8-page paper in Berlin and left one conjecture “set aside for now.” Every card payment you make leans on prime numbers (2, 3, 5, 7, 11…) — yet primes look as chaotic as static. Cracking their rhythm carries a <strong>$1,000,000</strong> prize.',
          m_1: '8-PAGE PAPER', m_2: 'UNSOLVED MYSTERY', m_3: 'MILLENNIUM PRIZE', m_4: '2026 PROOF LINES',
          a2_tag: 'ACT 02 · INSIGHT #1 · THE COIN-FLIP LAW',
          a2_h1: 'Do Primes Obey a<br/>Cosmic Coin-Flip Law?',
          a2_p: 'Flip a fair coin 100 times and heads drift from 50 by roughly <strong>±√100 = ±10</strong>; flip 10,000 times and drift stays near <strong>±√10,000 = ±100</strong>. The Riemann Hypothesis bets prime counts act like nature’s fairest coin: up to any <em>x</em>, the prime wobble never leaves the golden <strong>±√x</strong> corridor. Drag below to test real primes!',
          a2_slider_lbl: 'Test real primes up to <strong>x</strong>:',
          pm_actual: 'REAL PRIMES', pm_err: 'ACTUAL WOBBLE', pm_limit: 'COIN CORRIDOR √x',
          a2_cap_l: 'LIVE PRIME ERROR WAVE (IN-BROWSER SIEVE)', a2_cap_r: 'GOLD CORRIDOR = FAIR COIN ±√x',
          a3_tag: 'ACT 03 · 2026 · THE UNREAD MONOLITH',
          a3_h1: '477,124 Lines of Code.<br/>Zero Human Readers.',
          a3_p: 'In 2026, mathematician <strong>Levent Alpöge</strong> and colleagues at <strong>Anthropic</strong>, with <strong>Claude</strong>, released a 477,124-line Lean 4 proof verified by computer with zero errors. Its README delivered a chilling historic note:',
          a3_quote: '“The proof has passed machine checks only. No mathematician has read it through, and no paper comes with it.”',
          a3_plaque: '<strong>Scale:</strong> 803 files · 53 layers · <strong>23,132</strong> machine-verified steps · <strong>0</strong> logic gaps',
          a3_cap_l: '803-FILE 53-LAYER PROOF PYRAMID', a3_cap_r: 'GOLD: TOP 38 LINES · CYAN: NEW PROOF · INDIGO: BASE',
          a4_tag: 'ACT 04 · REVERSAL #1 · CHANGE THE BATTLEFIELD',
          a4_h1: "Don't Hunt Infinite Ghosts.<br/>Lock One Ceiling Instead.",
          a4_p: 'For 167 years, mathematicians tried to hunt counterexample “ghosts” one by one in an infinite ocean. This proof flips the board: prove prime fluctuations <strong>never break through one upper ceiling</strong> — and a classic math law automatically vaporizes every ghost on the forbidden side!',
          a4_plaque: '<strong>Playbook #1:</strong> Too many failure cases to chase? Lock one directional ceiling &nbsp;⟹&nbsp; <strong>All counterexamples vanish!</strong>',
          a4_cite: 'Pivot files: <code>OneSidedBound.lean</code> · <code>Criterion.lean</code>',
          a4_cap_l: 'PRIME WOBBLE TRAPPED BELOW CEILING', a4_cap_r: 'FORBIDDEN ZONE CLEARED AUTOMATICALLY',
          a5_tag: 'ACT 05 · REVERSAL #2 · SANDWICH &amp; CANCEL',
          a5_h1: 'Weigh an Invisible Ant<br/>by Cancelling 10,000 Tons.',
          a5_p: 'Prime errors are too faint to weigh directly. So the proof embeds the “ant” inside a <strong>10,000-ton giant</strong> bounded from below and above — then strikes out the shared <strong>10,000</strong> from both sides! Click below to fire the cancellation yourself:',
          btn_cancel: '⚡ Cancel 10,000 from Both Sides!',
          a5_cite: 'Cancellation core: <code>New/Reduction/MainInequality.lean#L87</code>',
          a5_cap_l: 'TWO-SIDED SANDWICH SQUEEZE', a5_cap_r: 'CLICK TO EVAPORATE THE 10,000 MAIN TERM',
          a6_tag: 'ACT 06 · REVERSAL #3 · STACKING TO BEAT NOISE',
          a6_h1: 'Measure One Sheet of Paper?<br/>Stack √x Sheets First!',
          a6_p: 'How do you measure a 0.1 mm sheet of paper with a 1 mm ruler? Stack <strong>100 sheets</strong>, measure the stack, and divide by 100 — cutting error 100×! The proof clones the ant into a <strong>√x-story tower</strong> and divides by √x, locking error right inside Act 2’s coin-flip line. Drag α down to test!',
          a6_slider_lbl: 'Stack Height Exponent: <strong>layers = x<sup>α</sup></strong>',
          a6_cite: 'Tower scaling: <code>New/Reduction/OneSidedBound.lean#L33</code>',
          a6_cap_l: 'STACKED AMPLIFIER TOWER', a6_cap_r: 'DIVIDING BY √x LOCKS THE GOLDEN LINE',
          a7_tag: 'ACT 07 · BEHIND THE SCENES · 180K CORE LINES',
          a7_h1: 'Three Heavy Engines Forged to Hold That One Squeeze.',
          a7_cite: '<code>Engine A (47.7k)</code> · <code>Engine B (59.2k)</code> · <code>Engine C (73.8k)</code>',
          tA_title: 'Engine A · The Top Press (47.7k lines)',
          tA_sub: 'Pushes the ceiling as tight as possible while planting the prime-error “ant” cleanly inside the top deduction.',
          tB_title: 'Engine B · Leak-Proof Coverage (59.2k lines)',
          tB_sub: 'Largest folder in the repo: guarantees enough valid tools to cover 99.9% of the space with zero leaks.',
          tC_title: 'Engine C · The Grid Jack (73.8k lines)',
          tC_sub: 'Toughest lift: slices the massive floor into tiny squares and props every single one up from underneath.',
          a8_tag: 'ACT 08 · ZERO-TOLERANCE 3D STRESS TEST',
          a8_h1: 'Pull One Brick.<br/>Watch the 53-Floor Proof Shatter.',
          a8_p: 'In prose, a typo barely matters. In math, one cracked lemma topples everything above it. Pull any real module below to watch red domino shockwaves race up the 803-file 3D tower!',
          chip_rows: 'Pull: Top Press Hub', chip_star: 'Pull: Cancellation Core', chip_b: 'Pull: Engine B Coverage', chip_c: 'Pull: Engine C Jack', chip_base: 'Pull: Ground Base',
          a8_compact_bonus: '<strong>Bonus Twist:</strong> The team also compressed all 477,124 lines by <strong>4.23×</strong> into a <strong>112,827-line</strong> compact edition — trimming 364,297 lines with the exact same 5 theorems intact.',
          a8_cap_l: '3D ROTATING TOWER · 803 REAL FILES · 1,733 LINKS', a8_cap_r: 'GOLD BOLT = FASTEST CRACK TO THE ROOF',
          a9_tag: 'ACT 09 · THE TWIST · WHY NO $1M PRIZE YET?',
          a9_h1: 'The Robot Signed Off.<br/>Why Are Humans Still Judging?',
          a9_p: 'Lean 4 guarantees zero logical slips across 477,124 lines — but cannot judge two human gates: (1) does the top <strong>38-line contract</strong> state Riemann’s genuine 1859 problem? (2) are all <strong>228 textbook citations</strong> pinned cleanly (66 exact pages confirmed, 122 files unchecked)?',
          j_pass: '🏆 Pass: 38 lines match, breakthrough!',
          j_wait: '🔍 Hold Prize: Finish human audit first',
          a9_cap_l: 'HUMAN AUDIT SURFACE (38-LINE CONTRACT + 228 CITATIONS)', a9_cap_r: '66 EXACT PAGES CONFIRMED · 162 OPEN · 122 UNCHECKED',
          a10_tag: 'ACT 10 · WHAT YOU WALK AWAY WITH',
          a10_h1: '3 Lasting Insights You Can<br/>Explain at Dinner Tonight.',
          tk1_num: 'TAKEAWAY 01 · THE MYSTERY',
          tk1_title: 'Primes &amp; the Fair Coin ±√x Law',
          tk1_body: 'The Riemann Hypothesis asks whether prime counts wobble like nature’s fairest coin — never drifting beyond ±√x from their smooth curve.',
          tk2_num: 'TAKEAWAY 02 · THE PLAYBOOK',
          tk2_title: 'Flip, Cancel, and Stack',
          tk2_body: 'Stuck on a 167-year frontal assault? Lock one ceiling, embed the tiny signal in a 10,000-ton sandwich to cancel background, then stack √x copies to crush noise.',
          tk3_num: 'TAKEAWAY 03 · THE AI ERA',
          tk3_title: 'Trust Compression (38 vs 477k)',
          tk3_body: 'When human-AI proofs outgrow human reading speed, trust shifts to auditing a 38-line top contract while proof checkers guarantee the 477k steps below.',
          cta_copy: '📋 Copy 3 Takeaways',
          cta_mode: '🎓 Switch to Expert Math Mode',
          cta_replay: '▶ Replay 60s Cinema',
          cta_obs: 'Launch Deep Observatory →',
          cta_dl_mp4: '⬇ 1080p MP4',
          cta_dl_png: '⬇ 3D Poster PNG',
          cta_star: '★ GitHub',
          sub0: 'For 167 years, humanity asked one deceptively simple question: are primes truly random, or do they obey a hidden law? See for yourself →',
          sub1: 'Supercomputers checked trillions of points — all inside the corridor — yet checking is never proving. Then, in 2026, something unprecedented landed… →',
          sub2: '477k lines is 60 novels long. Forget reading it line by line — first see the three reversals that bypassed a 167-year brick wall… →',
          sub3: 'Playbook #1: lock one directional ceiling instead of chasing infinite failures! New problem: prime wobble is too faint to weigh directly. How? →',
          sub4: 'Playbook #2: hide a tiny signal inside a 10,000-ton sandwich and cancel the giant! Yet one squeeze is still far noisier than √x — what now? →',
          sub5: 'Playbook #3: stack √x copies and divide to crush noise into the golden line! What heavy mathematical engines hold this tower upright? →',
          sub6: 'Three engines atop a base form an 803-file, 53-story tower — what happens if even a single brick inside it cracks? →',
          sub7: 'Now the million-dollar question: if the computer verified every step with zero errors, why hasn’t the $1,000,000 prize been awarded yet? →',
          sub8: 'For the first time in history, humans and AI wrote a proof too vast to read straight through — take its 3 lasting insights with you →',
          sub9: 'Copy the 3 takeaways above, flip to Expert Mode for exact formulas, or launch the 803-file Deep Observatory!'
        }
      },
      expert: {
        zh: {
          brand: 'GRH ATLAS · 数学专家版',
          btn_dl_mp4: '⬇ 下载中文 1080p 视频',
          btn_obs: '深度审计台 ↗',
          btn_github: '★ Star',
          a1_tag: '第一幕 · 1859 临界线与形式化里程碑',
          a1_h1: '从 1859 年黎曼 8 页论文<br/>到 47.7 万行 Lean 4 证明。',
          a1_p: '一份基于 Levent Alpöge 与 Claude 路线、由 Anthropic 协同完成的广义黎曼猜想 Lean 4 形式化证明：横跨 803 文件、53 层无环 DAG、23,132 条形式化声明，仅依赖 3 条标准公理（propext / Classical.choice / Quot.sound）。',
          m_1: 'LEAN 4 文件', m_2: '形式化声明', m_3: 'SORRY / 漏洞', m_4: 'DAG 层深',
          a2_tag: '第二幕 · 素数计数误差的平方根律',
          a2_h1: 'RH ⟺ |π(x) − Li(x)| ≪ √x log x',
          a2_p: '黎曼猜想等价于素数计数函数 <code>π(x)</code> 与对数积分 <code>Li(x)</code> 的误差满足平方根级相消。拖动滑块实时运行埃氏筛，观察真实 <code>π(x) − Li(x)</code> 曲线在 <code>±√x</code> 包络内的振荡。',
          a2_slider_lbl: '埃氏筛实测上界 <strong>x</strong>：',
          pm_actual: 'π(x) 真实素数', pm_err: '|π(x) − Li(x)|', pm_limit: '√x 临界标度',
          a2_cap_l: '实时埃氏筛：π(x) − Li(x) 误差波', a2_cap_r: '黄金包络 = ±√x 临界标度',
          a3_tag: '第三幕 · 2026 机器校验金字塔与 0 反向导入',
          a3_h1: '803 文件 · 53 层严格无环 DAG。<br/>Lib → New 反向依赖为 0。',
          a3_p: '仓库分层严密：306 个核心新证明模块（<code>New/*</code>）稳立于 495 个背景理论库模块（<code>Lib/*</code>）之上，顶层仅由 16 行 <code>Statements.lean</code>（仅导入 Mathlib）与 22 行 <code>Main.lean</code> 收口。',
          a3_quote: '“The proof has passed machine checks only. No mathematician has read it through, and no paper comes with it.”',
          a3_plaque: '<strong>TCB 放大比：</strong>38 行 → 477,124 行（<strong>12,556×</strong>） · <strong>公理集：</strong>[propext, Classical.choice, Quot.sound]',
          a3_cap_l: '803 模块 DAG 金字塔 · LAYER 0 → 53', a3_cap_r: '金：TCB · 青：New/* · 紫：Lib/*',
          a4_tag: '第四幕 · 范式转折 · 单侧加权余项界',
          a4_h1: '不直接构造零点无区。<br/>单侧压死 R_{q₀}(x) + Landau 引理。',
          a4_p: '证明绕开传统零点无区：只需建立单侧上界 <code>R_{q₀}(x) ≤ x^(-1/2 + ε)</code>，选取合适二次扭曲素数 <code>d</code>，<strong>Landau 引理</strong>直接排除整个 <code>Re(s) &gt; 1/2</code> 半平面零点。',
          a4_plaque: 'R<sub>q₀</sub>(x) ≤ x<sup>−1/2 + ε</sup> &nbsp;⟹&nbsp; <strong>∀ χ, ∀ Re(ρ) &gt; 1/2: L(ρ, χ) ≠ 0</strong>',
          a4_cite: '源码锚点：<code>New/Reduction/OneSidedBound.lean#L239</code> · <code>Zeros/Criterion.lean#L37</code>',
          a4_cap_l: '单侧包络 R(x) ≤ x^(-1/2+ε)', a4_cap_r: 'LANDAU 引理清除 Re(s) > 1/2 零点',
          a5_tag: '第五幕 · 证明的心脏 · star_inequality',
          a5_h1: '双边夹逼扭曲格余体积。<br/>mainAmount 精确抵消。',
          a5_p: '在 <code>star_inequality</code> 中，素数余项被编码进酉群自守形式的<strong>扭曲格</strong>：定理 C 给出下界，定理 A+B 给出上界，两边巨大的 <code>mainAmount</code> 精确对消。点击按钮演练对消！',
          btn_cancel: '⚡ 抵消两边 mainAmount 主项',
          a5_cite: '源码锚点：<code>New/Reduction/MainInequality.lean#L87</code>',
          a5_cap_l: 'TWISTED LATTICE COVOLUME SQUEEZE', a5_cap_r: 'MAINAMOUNT 精确抵消闪爆',
          a6_tag: '第六幕 · -1/2 临界指数的由来',
          a6_h1: 'm ≈ √x 步酉群 Theta 提升链<br/>一举击穿临界屏障。',
          a6_p: '将 <code>m · rem ≤ f · a · log⁵ b</code> 两边同除以链长 <code>m ≈ √x</code>，分母直接送出黎曼临界指数 <code>x^(-1/2 + 6ε)</code>。拖动滑块检验链长缩短时防线如何崩溃！',
          a6_slider_lbl: 'Theta 提升链长度：<strong>m = x<sup>α</sup></strong>',
          a6_cite: '源码锚点：<code>New/Reduction/OneSidedBound.lean#L33</code> · <code>SeesawIdentity.lean</code>',
          a6_cap_l: '酉群提升链 U(Y₀) → ... → U(Yₘ)', a6_cap_r: '迭代跷跷板对偶 (ITERATED SEESAW)',
          a7_tag: '第七幕 · 三大支柱定理（18.1 万行）',
          a7_h1: '三座数论重型引擎，驱动同一条 star_inequality。',
          a7_cite: '<code>New/UpperBound</code> · <code>New/Spanning</code> · <code>New/Determinant + Congruences</code>',
          tA_title: '定理 A · 短形式 (4.77 万行)',
          tA_sub: '迭代跷跷板恒等式 + 高阶 Theta 导数：阿基米德体积上界扣除 p-进整除增益，将 <code>−m·rem</code> 注入上界。',
          tB_title: '定理 B · 够多形式 (5.92 万行)',
          tB_sub: '全仓最大核心目录：Petersson 二阶矩与 Bessel 展开证明少量平移即可张成至少 (1 − 4/b²)d 维空间。',
          tC_title: '定理 C · 整形式必长 (7.38 万行)',
          tC_sub: 'm² 方格交换拆解单步 Hecke L-值，动用自守 Galois 表示、Selmer 群上界与 p-进 Hodge 压住同余分母。',
          a8_tag: '第八幕 · 真 3D 依赖崩塌与 4.23× 压缩',
          a8_h1: '抽掉任一咽喉枢纽。<br/>实时反向 BFS 击穿 Main.lean。',
          a8_p: '每一颗星都是 <code>grh/src</code> 的真实 Lean 4 文件。点击下方枢纽触发反向 BFS 崩塌波纹与直达 <code>Main.lean</code> 的最短断裂链。',
          chip_rows: 'UpperBound.Rows', chip_star: 'star_inequality', chip_b: 'Theorem B', chip_c: 'Theorem C', chip_base: 'Lib.Base',
          a8_compact_bonus: '<strong>双版本压缩不变量：</strong><code>grh/</code>（477,124 行）→ <code>grh-compact/</code>（112,827 行，<strong>4.23× 压缩</strong>，净省 364,297 行），0 sorry 与 5 大顶层定理完全一致。',
          a8_cap_l: 'TRUE 3D PERSPECTIVE · 803 MODULES · 1,733 EDGES', a8_cap_r: '金色闪电 = 到 MAIN.LEAN 最短断裂链',
          a9_tag: '第九幕 · 最小人工审计面与学界终审',
          a9_h1: '内核担保 47.7 万行推理。<br/>人类专家只需聚焦两大边界。',
          a9_p: '人类审稿聚焦：① <strong>38 行 TCB 定义对齐</strong>（<code>Statements.lean</code> 与 Mathlib 语义核对）；② <strong><code>REFERENCES.md</code> 文献核查</strong>（228 条已查中仅 66 条精核页码/定理号，另有 122 文件未核查）。',
          j_pass: '🏆 认可：TCB 语义无误即完成形式化证明',
          j_wait: '🔍 审慎：仍需补齐文献溯源与可读论文',
          a9_cap_l: 'REFERENCES.MD 审计环 (228 已查 + 122 未查)', a9_cap_r: '66 精核 · 162 待定位置 · 122 未查文件',
          a10_tag: '第十幕 · 核心架构三要点与深度审计入口',
          a10_h1: '三大形式化架构总结。',
          tk1_num: '要点 01 · 等价转化',
          tk1_title: '单侧余项界 + 二次扭曲 + Landau',
          tk1_body: '将 Re(s) > 1/2 零点排除转化为单侧加权素数余项界 R_{q₀}(x) ≤ x^(-1/2 + 6ε)。',
          tk2_num: '要点 02 · 核心机关',
          tk2_title: 'star_inequality + √x Theta 链',
          tk2_body: '定理 C 下界与定理 A+B 上界双边夹逼扭曲格余体积，抵消 mainAmount 后除以 m ≈ √x 击穿 -1/2。',
          tk3_num: '要点 03 · 最小 TCB',
          tk3_title: '38 行 TCB 锚定 47.7 万行（12,556×）',
          tk3_body: '仅依赖 3 条 Lean 标准公理，最小人工审计面收敛至 Statements.lean + Main.lean 与 228 条文献溯源。',
          cta_copy: '📋 复制专家架构摘要',
          cta_mode: '🎬 切回「纪录片故事版」',
          cta_replay: '▶ 重播 60 秒电影',
          cta_obs: '进入深度观测站 →',
          cta_dl_mp4: '⬇ 中文 1080p MP4',
          cta_dl_png: '⬇ 3D 星云海报',
          cta_star: '★ GitHub',
          sub0: '专家锚点：803 Lean 4 文件、53 层无环 DAG、23,132 声明、0 sorry，仅用 3 条标准公理 →',
          sub1: '专家锚点：实测埃氏筛验证 |π(x) − Li(x)| 紧贴 √x 标度，进入 2026 机器校验金字塔 →',
          sub2: '专家锚点：38 行 TCB 撬动 477,124 行（12,556×），306 New/* 稳立于 495 Lib/* 之上 →',
          sub3: '专家锚点：单侧余项界 R_{q₀}(x) ≤ x^(-1/2+ε) + 二次扭曲 + Landau 引理清空 Re(s) > 1/2 →',
          sub4: '专家锚点：star_inequality 双边夹逼扭曲格余体积并精确抵消 mainAmount →',
          sub5: '专家锚点：m ≈ √x 酉群 Theta 提升链将 m·rem 除以 √x 直接导出临界指数 -1/2 + 6ε →',
          sub6: '专家锚点：定理 A（跷跷板+p进增益）、定理 B（Petersson+Bessel）、定理 C（m²交换+Galois/Selmer/p进Hodge）→',
          sub7: '专家锚点：3D 反向 BFS 崩塌模拟 + grh/ vs grh-compact/ 4.23× 压缩不变量 →',
          sub8: '专家锚点：最小人工审计面 = 38 行 TCB 语义核对 + REFERENCES.md 剩余 162 待定与 122 未查文件 →',
          sub9: '进入 Deep Observatory 检索 23,132 条声明、源码行号锚定 BLUEPRINT.md 与 228 条参考文献核对表。'
        },
        en: {
          brand: 'GRH ATLAS · EXPERT KEYNOTE',
          btn_dl_mp4: '⬇ 1080p MP4',
          btn_obs: 'Deep Observatory ↗',
          btn_github: '★ Star',
          a1_tag: 'ACT 01 · FROM 1859 TO FORMAL VERIFICATION',
          a1_h1: 'From Riemann’s 1859 Paper<br/>to a 477k-Line Lean 4 Proof.',
          a1_p: 'A machine-checked Lean 4 proof of GRH for Dirichlet L-functions (based on Levent Alpöge’s approach with Claude &amp; Anthropic): 803 files, 53-layer DAG, 23,132 declarations, and only 3 standard axioms.',
          m_1: 'LEAN 4 FILES', m_2: 'DECLARATIONS', m_3: 'SORRY / GAPS', m_4: 'DAG LAYERS',
          a2_tag: 'ACT 02 · SQUARE-ROOT PRIME CANCELLATION',
          a2_h1: 'RH ⟺ |π(x) − Li(x)| ≪ √x log x',
          a2_p: 'The Riemann Hypothesis is equivalent to square-root cancellation in the prime counting error <code>π(x) − Li(x)</code>. Drag the live in-browser sieve below to inspect actual deviations against the <code>±√x</code> scale.',
          a2_slider_lbl: 'Live Sieve Upper Bound <strong>x</strong>:',
          pm_actual: 'π(x) PRIMES', pm_err: '|π(x) − Li(x)|', pm_limit: '√x SCALE',
          a2_cap_l: 'LIVE SIEVE: π(x) − Li(x) ERROR WAVE', a2_cap_r: 'GOLD ENVELOPE = ±√x CRITICAL SCALE',
          a3_tag: 'ACT 03 · 803-FILE DAG &amp; ZERO REVERSE IMPORTS',
          a3_h1: '803 Files · 53 Acyclic Layers.<br/>Zero Lib → New Imports.',
          a3_p: '306 new proof modules (<code>New/*</code>) sit cleanly atop 495 background library files (<code>Lib/*</code>), capped by a 38-line TCB: <code>Statements.lean</code> (16 lines, Mathlib-only) and <code>Main.lean</code> (22 lines).',
          a3_quote: '“The proof has passed machine checks only. No mathematician has read it through, and no paper comes with it.”',
          a3_plaque: '<strong>TCB Amplification:</strong> 38 lines → 477,124 LOC (<strong>12,556×</strong>) · <strong>Axioms:</strong> [propext, Classical.choice, Quot.sound]',
          a3_cap_l: 'LIVE 803-MODULE PYRAMID · LAYER 0 → 53', a3_cap_r: 'GOLD: TCB · CYAN: NEW · INDIGO: LIB',
          a4_tag: 'ACT 04 · THE PARADIGM TWIST',
          a4_h1: "Don't Chase Zeros.<br/>Crush One Side of Primes.",
          a4_p: 'Bypassing direct zero-free regions, the proof proves a <strong>one-sided upper bound</strong> <code>R_{q₀}(x) ≤ x^(-1/2 + ε)</code>, chooses a quadratic twist <code>d</code>, and invokes <strong>Landau’s lemma</strong> to clear <code>Re(s) &gt; 1/2</code>.',
          a4_plaque: 'R<sub>q₀</sub>(x) ≤ x<sup>−1/2 + ε</sup> &nbsp;⟹&nbsp; <strong>∀ χ, ∀ Re(ρ) &gt; 1/2: L(ρ, χ) ≠ 0</strong>',
          a4_cite: 'Source anchor: <code>New/Reduction/OneSidedBound.lean#L239</code> · <code>Zeros/Criterion.lean#L37</code>',
          a4_cap_l: 'ONE-SIDED ENVELOPE R(x) ≤ x^(-1/2+ε)', a4_cap_r: 'LANDAU ZERO REPULSION IN Re(s) > 1/2',
          a5_tag: 'ACT 05 · THE HEART · star_inequality',
          a5_h1: 'Squeeze a Twisted Lattice.<br/>Cancel mainAmount Identically.',
          a5_p: 'Inside <code>star_inequality</code>, Theorem C pushes the twisted lattice covolume up while Theorems A + B press it down. Click below to cancel the shared <code>mainAmount</code> identically.',
          btn_cancel: '⚡ Cancel Shared mainAmount',
          a5_cite: 'Source anchor: <code>New/Reduction/MainInequality.lean#L87</code>',
          a5_cap_l: 'TWISTED LATTICE COVOLUME SQUEEZE', a5_cap_r: 'MAINAMOUNT CANCELLATION FLASH',
          a6_tag: 'ACT 06 · WHY THE EXPONENT IS -1/2',
          a6_h1: 'A Chain of m ≈ √x<br/>Theta Lifts Pierces the Barrier.',
          a6_p: 'Dividing <code>m · rem ≤ f · a · log⁵ b</code> by <code>m ≈ √x</code> places <code>√x</code> straight into the denominator, yielding <code>x^(-1/2 + 6ε)</code>. Drag α below to test the barrier.',
          a6_slider_lbl: 'Theta-Lift Chain Length: <strong>m = x<sup>α</sup></strong>',
          a6_cite: 'Source anchor: <code>New/Reduction/OneSidedBound.lean#L33</code> · <code>SeesawIdentity.lean</code>',
          a6_cap_l: 'UNITARY LIFT CHAIN U(Y₀) → ... → U(Yₘ)', a6_cap_r: 'ITERATED SEESAW DUALITY',
          a7_tag: 'ACT 07 · THE THREE PILLARS (180.7K LOC)',
          a7_h1: 'Three Heavy Engines Powering One Inequality.',
          a7_cite: '<code>New/UpperBound</code> · <code>New/Spanning</code> · <code>New/Determinant + Congruences</code>',
          tA_title: 'Theorem A · Short Forms (47.7k LOC)',
          tA_sub: 'Iterated seesaw identity + high-order theta derivatives: archimedean bounds minus p-adic gains inject <code>−m·rem</code>.',
          tB_title: 'Theorem B · Enough Forms (59.2k LOC)',
          tB_sub: 'Largest proof folder: Petersson second-moment Bessel unfolding proves Poincaré translates span ≥ (1 − 4/b²)d.',
          tC_title: 'Theorem C · Long Forms (73.8k LOC)',
          tC_sub: 'm² exchange squares decompose the determinant into Hecke L-values, with Galois reps, Selmer &amp; p-adic Hodge control.',
          a8_tag: 'ACT 08 · 3D COLLAPSE &amp; 4.23× COMPRESSION',
          a8_h1: 'Pull One Bottleneck.<br/>Watch Reverse-BFS Hit Main.lean.',
          a8_p: 'Every star is a real Lean 4 file orbiting by DAG layer. Trigger live reverse-BFS shockwaves straight to <code>Main.lean</code>.',
          chip_rows: 'UpperBound.Rows', chip_star: 'star_inequality', chip_b: 'Theorem B', chip_c: 'Theorem C', chip_base: 'Lib.Base',
          a8_compact_bonus: '<strong>Edition Compression:</strong> <code>grh/</code> (477,124 LOC) → <code>grh-compact/</code> (112,827 LOC, <strong>4.23× smaller</strong>, −364,297 LOC) with identical 5 theorems and 0 sorry.',
          a8_cap_l: 'TRUE 3D PERSPECTIVE · 803 REAL MODULES · 1,733 EDGES', a8_cap_r: 'GOLD BOLT = SHORTEST FAILURE CHAIN TO MAIN.LEAN',
          a9_tag: 'ACT 09 · THE MINIMAL HUMAN AUDIT SURFACE',
          a9_h1: 'Kernel Verifies 477k LOC.<br/>Humans Audit Two Boundaries.',
          a9_p: 'Human review reduces to (1) semantic alignment of the <strong>38-line TCB</strong> against Mathlib definitions and (2) <code>REFERENCES.md</code> attribution (66/228 exact theorem/page pins confirmed + 122 unchecked files).',
          j_pass: '🏆 Accept: TCB aligns, machine proof stands',
          j_wait: '🔍 Hold: Complete citation &amp; paper audit',
          a9_cap_l: 'REFERENCES.MD AUDIT RING (228 CHECKED + 122 UNCHECKED)', a9_cap_r: '66 EXACT-PLACE CONFIRMED · 162 OPEN · 122 UNCHECKED',
          a10_tag: 'ACT 10 · ARCHITECTURAL SYNTHESIS',
          a10_h1: 'Three Core Formal Proof Takeaways.',
          tk1_num: 'POINT 01 · REDUCTION',
          tk1_title: 'One-Sided Bound + Quadratic Twist + Landau',
          tk1_body: 'Eliminates all Re(s) > 1/2 zeros via a one-sided weighted prime remainder bound R_{q₀}(x) ≤ x^(-1/2 + 6ε).',
          tk2_num: 'POINT 02 · ENGINE',
          tk2_title: 'star_inequality + √x Theta Chain',
          tk2_body: 'Squeezes twisted lattice covolume between Theorem C and Theorems A+B, cancels mainAmount, and divides by m ≈ √x.',
          tk3_num: 'POINT 03 · MINIMAL TCB',
          tk3_title: '38-Line TCB Anchors 477k LOC (12,556×)',
          tk3_body: 'Only 3 standard Lean axioms; human verification collapses to Statements.lean, Main.lean, and 228 literature references.',
          cta_copy: '📋 Copy Expert Summary',
          cta_mode: '🎬 Switch to Documentary Story Mode',
          cta_replay: '▶ Replay 60s Cinema',
          cta_obs: 'Launch Deep Observatory →',
          cta_dl_mp4: '⬇ 1080p MP4',
          cta_dl_png: '⬇ 3D Poster PNG',
          cta_star: '★ GitHub',
          sub0: 'Expert note: 803 Lean 4 modules, 53-layer acyclic DAG, 23,132 declarations, 0 sorry, 3 standard axioms →',
          sub1: 'Expert note: live Sieve of Eratosthenes illustrates |π(x) − Li(x)| bounded at √x scale →',
          sub2: 'Expert note: 38-line TCB anchors 477,124 LOC (12,556×) with zero Lib → New reverse imports →',
          sub3: 'Expert note: R_{q₀}(x) ≤ x^(-1/2+ε) + quadratic twist d + Landau lemma clears Re(s) > 1/2 →',
          sub4: 'Expert note: star_inequality squeezes twisted lattice covolume and cancels mainAmount identically →',
          sub5: 'Expert note: length m ≈ √x unitary theta-lift chain divides m·rem by √x to hit exponent -1/2 + 6ε →',
          sub6: 'Expert note: Theorem A (seesaw+p-adic), Theorem B (Petersson+Bessel), Theorem C (m² exchange+Galois/Selmer/p-adic Hodge) →',
          sub7: 'Expert note: live 3D reverse-BFS collapse across 803 modules + 4.23× grh-compact compression invariant →',
          sub8: 'Expert note: minimal human audit surface = 38-line TCB semantic check + 162 open citations &amp; 122 unchecked files →',
          sub9: 'Launch Deep Observatory to search all 23,132 declarations, BLUEPRINT.md, and the 228-citation ledger.'
        }
      }
    };

    const params = new URLSearchParams(window.location.search);
    const paramLang = params.get('lang');
    const paramMode = params.get('mode');
    const browserZh = (navigator.language || '').toLowerCase().startsWith('zh');
    let lang = (paramLang === 'zh' || paramLang === 'en') ? paramLang : (browserZh ? 'zh' : 'en');
    let mode = (paramMode === 'expert' || paramMode === 'layperson') ? paramMode : 'layperson';

    function T(layZh, layEn, expZh, expEn) {
      if (mode === 'layperson') return lang === 'zh' ? layZh : layEn;
      return lang === 'zh' ? expZh : expEn;
    }

    // Slide Director State
    const slides = Array.from(document.querySelectorAll('.slide'));
    const ACT_COUNT = slides.length;
    const ACT_DURATIONS = [6600, 6600, 6200, 6200, 7200, 6600, 6200, 7400, 6200, 5600];
    let currentAct = 0;
    let actStartTime = performance.now();
    let cinemaPlaying = false;
    let soundOn = false, audioCtx = null;

    // Interactive States
    let primeStopIdx = 3; // x = 10,000
    let squeezeCancelled = false;
    let squeezeFlashAt = 0;
    let sliderAlpha = 0.50;
    let pickedJudge = null;

    function updateSubtitle() {
      const dict = COPY[mode][lang];
      document.getElementById('cinema-subtitle-text').textContent = dict['sub' + currentAct] || '';
    }

    function updateHeroMetrics() {
      const v1 = document.getElementById('hm-v1');
      const v2 = document.getElementById('hm-decls');
      const v3 = document.getElementById('hm-v3');
      const v4 = document.getElementById('hm-v4');
      if (mode === 'layperson') {
        v1.textContent = '1859';
        v2.textContent = lang === 'zh' ? '167 年' : '167 yrs';
        v3.textContent = lang === 'zh' ? '100万$' : '$1M';
        v4.textContent = lang === 'zh' ? '47.7万行' : '477k';
      } else {
        v1.textContent = String(meta.total_files);
        v2.textContent = meta.total_declarations.toLocaleString();
        v3.textContent = '0';
        v4.textContent = String(meta.max_depth);
      }
    }

    function updatePrimeLabUI() {
      const x = PRIME_STOPS[primeStopIdx] || 10000;
      const realPi = piTable[x];
      const estLi = Math.round(liTable[x]);
      const diff = Math.abs(realPi - estLi);
      const sqrtX = Math.round(Math.sqrt(x));
      document.getElementById('prime-x-val').textContent = `x = ${x.toLocaleString()}`;
      document.getElementById('pm-v-real').textContent = realPi.toLocaleString();
      document.getElementById('pm-v-err').textContent = `${diff} (${Math.max(1, Math.round(100 * diff / Math.max(1, sqrtX)))}%)`;
      document.getElementById('pm-v-sqrt').textContent = `±${sqrtX.toLocaleString()}`;
    }

    function renderCancelUI() {
      const box = document.getElementById('cancel-box');
      const eq = document.getElementById('cancel-eq');
      const res = document.getElementById('cancel-result');
      const btn = document.getElementById('btn-cancel-squeeze');
      box.classList.toggle('cancelled', squeezeCancelled);
      btn.classList.toggle('active', squeezeCancelled);
      if (mode === 'layperson' && lang === 'zh') {
        eq.innerHTML = `<span class="cancel-term">10,000</span> − 12 &nbsp;≤&nbsp; 巨箱总重 &nbsp;≤&nbsp; <span class="cancel-term">10,000</span> − <strong style="color:var(--cyan)">蚂蚁误差</strong>`;
        res.textContent = '⚡ 10,000 抵消蒸发！⇒ 蚂蚁误差 ≤ 12（微弱信号瞬间锁死！）';
        btn.textContent = squeezeCancelled ? '↺ 还原 10,000 巨箱再看一次' : '⚡ 一键划掉两边的 10,000！';
      } else if (mode === 'layperson' && lang === 'en') {
        eq.innerHTML = `<span class="cancel-term">10,000</span> − 12 &nbsp;≤&nbsp; Total Box &nbsp;≤&nbsp; <span class="cancel-term">10,000</span> − <strong style="color:var(--cyan)">Ant Error</strong>`;
        res.textContent = '⚡ 10,000 EVAPORATES! ⇒ Ant Error ≤ 12 (Invisible signal trapped!)';
        btn.textContent = squeezeCancelled ? '↺ Reset 10,000 Container' : '⚡ Cancel 10,000 from Both Sides!';
      } else if (lang === 'zh') {
        eq.innerHTML = `<span class="cancel-term">mainAmount</span> − 3·loss &nbsp;≤&nbsp; (V+2δ)/d &nbsp;≤&nbsp; <span class="cancel-term">mainAmount</span> − <strong style="color:var(--cyan)">(n/d)·m·rem</strong>`;
        res.textContent = '⚡ mainAmount 精确抵消！⇒ m · totalRemainder ≤ f · a · log⁵ b';
        btn.textContent = squeezeCancelled ? '↺ 恢复未抵消形态' : '⚡ 抵消两边 mainAmount 主项';
      } else {
        eq.innerHTML = `<span class="cancel-term">mainAmount</span> − 3·loss &nbsp;≤&nbsp; (V+2δ)/d &nbsp;≤&nbsp; <span class="cancel-term">mainAmount</span> − <strong style="color:var(--cyan)">(n/d)·m·rem</strong>`;
        res.textContent = '⚡ mainAmount CANCELS! ⇒ m · totalRemainder ≤ f · a · log⁵ b';
        btn.textContent = squeezeCancelled ? '↺ Restore Uncancelled Inequality' : '⚡ Cancel Shared mainAmount';
      }
    }

    function renderJudgeFeedback() {
      const fb = document.getElementById('judge-feedback');
      document.querySelectorAll('#judge-btns .judge-btn').forEach(b =>
        b.classList.toggle('picked', b.dataset.judge === pickedJudge)
      );
      if (!pickedJudge) { fb.classList.remove('show'); return; }
      fb.classList.add('show');
      if (pickedJudge === 'pass') {
        fb.textContent = T(
          '你站在了形式化先锋派一边！确实，只要 38 行顶层定义与经典黎曼猜想严格等价，Lean 4 内核就能保证 47.7 万行推理滴水不漏——不过百万美元大奖规则仍要求经学术界公开同行评议并沉淀两年。',
          'You side with formal-proof pioneers! Once the 38-line top contract matches the classical statement, Lean 4 guarantees the 477k steps below — though Millennium Prize rules still require formal peer review and a 2-year verification window.',
          '形式化视角成立：在仅用 3 条标准公理且 Statements.lean 语义对齐的前提下，内核已给出机械完备性；但克雷千禧年大奖仍要求正式期刊发表与两年同行检验。',
          'Formalist view holds: with 3 standard axioms and semantic alignment of Statements.lean, the kernel guarantees soundness — though Clay Millennium rules still require peer-reviewed publication and a 2-year window.'
        );
      } else {
        fb.textContent = T(
          '你的谨慎与全球顶尖数学界完全一致！虽然机器没报错，但把 162 条待定文献、122 个未查文件核实清楚，并整理出人类可读的数学思路论文，正是此刻学界正在推进的“最后一道门”。',
          'Your caution matches top mathematicians! Even with zero kernel errors, pinning the remaining 162 open citations, checking 122 files, and distilling a human-readable paper is the exact final gate underway now.',
          '审慎审计视角：除核对 38 行 TCB 外，补齐 REFERENCES.md 剩余 162 条精确位置与 122 个未查文件，并提炼可供社区复用的数学框架，是学界达成共识的必经之路。',
          'Rigorous audit view: beyond auditing the 38-line TCB, pinning the 162 open references, checking 122 files, and extracting a human-readable exposition remain essential for community consensus.'
        );
      }
    }

    function applyCopy() {
      const dict = COPY[mode][lang];
      document.documentElement.lang = lang === 'zh' ? 'zh-CN' : 'en';
      document.querySelectorAll('[data-i18n]').forEach(el => {
        const k = el.dataset.i18n;
        if (dict[k]) el.innerHTML = dict[k];
      });
      const isCompactNav = window.innerWidth <= 768;
      const modeBtn = document.getElementById('btn-mode');
      modeBtn.classList.toggle('expert', mode === 'expert');
      if (mode === 'layperson') {
        modeBtn.textContent = isCompactNav
          ? (lang === 'zh' ? '🎬 故事·切专家' : '🎬 Story')
          : (lang === 'zh' ? '🎬 纪录片故事版 · 切专家' : '🎬 Story Mode · Switch Expert');
      } else {
        modeBtn.textContent = isCompactNav
          ? (lang === 'zh' ? '🎓 专家·切故事' : '🎓 Expert')
          : (lang === 'zh' ? '🎓 数学专家版 · 切故事' : '🎓 Expert · Switch Story');
      }
      document.getElementById('btn-lang').textContent = isCompactNav
        ? (lang === 'en' ? '中文' : 'EN')
        : (lang === 'en' ? '切换中文' : 'Switch EN');
      document.getElementById('btn-sound').textContent = soundOn
        ? (lang === 'zh' ? '🔊 音效已开' : '🔊 Sound On')
        : (lang === 'zh' ? '🔇 音效已关' : '🔇 Sound Off');
      const cinBtn = document.getElementById('btn-cinema');
      cinBtn.textContent = cinemaPlaying
        ? (lang === 'zh' ? '❚❚ 暂停播放' : '❚❚ Pause Cinema')
        : (lang === 'zh' ? '▶ 自动播放 60 秒' : '▶ Play 60s Cinema');

      const mp4Href = lang === 'zh' ? 'media/grh-atlas-cinema-zh-1080p.mp4' : 'media/grh-atlas-cinema-1080p.mp4';
      const mp4Name = lang === 'zh' ? 'grh-atlas-cinema-zh-1080p.mp4' : 'grh-atlas-cinema-1080p.mp4';
      ['btn-top-mp4', 'btn-cta-mp4'].forEach(id => {
        const a = document.getElementById(id);
        if (a) { a.setAttribute('href', mp4Href); a.setAttribute('download', mp4Name); }
      });

      updateHeroMetrics();
      updatePrimeLabUI();
      renderCancelUI();
      renderJudgeFeedback();
      updateSubtitle();
      if (typeof updateAlphaUI === 'function') updateAlphaUI();
      if (typeof renderNebulaReadout === 'function') renderNebulaReadout();
    }

    function applyLang(next) { lang = next === 'zh' ? 'zh' : 'en'; applyCopy(); }
    function applyMode(next) { mode = next === 'expert' ? 'expert' : 'layperson'; applyCopy(); }

    document.getElementById('btn-lang').addEventListener('click', () => applyLang(lang === 'en' ? 'zh' : 'en'));
    document.getElementById('btn-mode').addEventListener('click', () => applyMode(mode === 'layperson' ? 'expert' : 'layperson'));
    document.getElementById('btn-cta-mode').addEventListener('click', () => {
      applyMode(mode === 'layperson' ? 'expert' : 'layperson');
      goTo(0);
    });

    // Act 2 Prime Slider
    const primeSlider = document.getElementById('prime-coin-slider');
    primeSlider.addEventListener('input', () => {
      primeStopIdx = parseInt(primeSlider.value, 10) || 0;
      updatePrimeLabUI();
    });

    // Act 5 Cancellation Button
    function setCancelState(on) {
      squeezeCancelled = Boolean(on);
      if (squeezeCancelled) squeezeFlashAt = performance.now();
      renderCancelUI();
    }
    document.getElementById('btn-cancel-squeeze').addEventListener('click', () => setCancelState(!squeezeCancelled));

    // Act 9 Reviewer Buttons
    document.querySelectorAll('#judge-btns .judge-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        pickedJudge = btn.dataset.judge;
        renderJudgeFeedback();
      });
    });

    // Act 10 Copy Takeaways Button
    document.getElementById('btn-copy-takeaways').addEventListener('click', async () => {
      const dict = COPY[mode][lang];
      const text = [
        `GRH Atlas (https://zhangcy122.github.io/grh-atlas/)`,
        `1. ${dict.tk1_title} — ${dict.tk1_body}`,
        `2. ${dict.tk2_title} — ${dict.tk2_body}`,
        `3. ${dict.tk3_title} — ${dict.tk3_body}`
      ].join('\\n');
      const btn = document.getElementById('btn-copy-takeaways');
      try {
        await navigator.clipboard.writeText(text);
        btn.textContent = lang === 'zh' ? '✅ 已复制到剪贴板！' : '✅ Copied to Clipboard!';
      } catch (_) {
        btn.textContent = lang === 'zh' ? '✅ 底牌已整理就绪' : '✅ Takeaways Ready';
      }
      setTimeout(() => { btn.textContent = COPY[mode][lang].cta_copy; }, 2200);
    });

    // Ethereal Web Audio Harmonic Synth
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
      applyCopy();
      if (soundOn) playChime(currentAct);
    });

    const segWrap = document.getElementById('segments');
    segWrap.innerHTML = Array.from({ length: ACT_COUNT }, (_, i) =>
      `<div class="seg" data-seg="${i}"><div class="seg-fill"></div></div>`
    ).join('');
    const segEls = Array.from(segWrap.querySelectorAll('.seg'));
    segEls.forEach(s => s.addEventListener('click', () => goTo(Number(s.dataset.seg))));

    const moreBtn = document.getElementById('btn-more-mobile');
    const moreDrawer = document.getElementById('top-more-drawer');
    function setMoreDrawer(open) {
      if (!moreBtn || !moreDrawer) return;
      moreDrawer.classList.toggle('open', open);
      moreBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    }
    if (moreBtn && moreDrawer) {
      moreBtn.addEventListener('click', (e) => {
        e.stopPropagation();
        setMoreDrawer(!moreDrawer.classList.contains('open'));
      });
      moreDrawer.addEventListener('click', (e) => {
        if (e.target.closest('button, a')) setMoreDrawer(false);
      });
      document.addEventListener('click', (e) => {
        if (moreDrawer.classList.contains('open') && !moreDrawer.contains(e.target) && e.target !== moreBtn) {
          setMoreDrawer(false);
        }
      });
    }
    window.addEventListener('resize', () => {
      if (window.innerWidth > 768) setMoreDrawer(false);
      applyCopy();
    });

    function goTo(idx) {
      currentAct = (idx + ACT_COUNT) % ACT_COUNT;
      actStartTime = performance.now();
      setMoreDrawer(false);
      slides.forEach((s, i) => {
        const active = i === currentAct;
        s.classList.toggle('active', active);
        if (active) s.scrollTop = 0;
      });
      segEls.forEach((s, i) => {
        s.classList.toggle('done', i < currentAct);
        const fill = s.querySelector('.seg-fill');
        if (i > currentAct) fill.style.width = '0%';
        if (i === currentAct && !cinemaPlaying) fill.style.width = '100%';
      });
      document.getElementById('act-counter').textContent = `${String(currentAct + 1).padStart(2, '0')} / ${ACT_COUNT}`;
      updateSubtitle();
      if (currentAct === 7) triggerNebulaCollapse(activeNebulaMod);
      playChime(currentAct);
    }

    function setCinema(on) {
      cinemaPlaying = on;
      actStartTime = performance.now();
      const btn = document.getElementById('btn-cinema');
      btn.classList.toggle('playing', on);
      applyCopy();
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

    // Mobile Horizontal Touch Swipe Navigation
    const deckEl = document.getElementById('deck');
    let touchStartX = 0, touchStartY = 0, touchIgnore = false;
    deckEl.addEventListener('touchstart', (e) => {
      if (!e.touches || e.touches.length !== 1) { touchIgnore = true; return; }
      const target = e.target;
      touchIgnore = Boolean(target && target.closest('input, button, a, pre, .secondary-controls'));
      touchStartX = e.touches[0].clientX;
      touchStartY = e.touches[0].clientY;
    }, { passive: true });
    deckEl.addEventListener('touchend', (e) => {
      if (touchIgnore || !e.changedTouches || e.changedTouches.length !== 1) return;
      const dx = e.changedTouches[0].clientX - touchStartX;
      const dy = e.changedTouches[0].clientY - touchStartY;
      if (Math.abs(dx) >= 48 && Math.abs(dx) > Math.abs(dy) * 1.35) {
        setCinema(false);
        goTo(dx < 0 ? currentAct + 1 : currentAct - 1);
      }
    }, { passive: true });

    // Act 6 Paper-Stacking / Theta-Lift Slider
    const alphaSlider = document.getElementById('k-alpha-slider');
    function updateAlphaUI() {
      sliderAlpha = parseFloat(alphaSlider.value);
      const eps = 0.005;
      const gamma = -sliderAlpha + 6 * eps;
      const ok = gamma <= -0.5 + 7 * eps && sliderAlpha >= 0.49;
      document.getElementById('k-alpha-val').textContent = `α = ${sliderAlpha.toFixed(2)} ${sliderAlpha >= 0.495 && sliderAlpha <= 0.505 ? '(√x)' : ''}`;
      const vEl = document.getElementById('k-alpha-verdict');
      vEl.style.color = ok ? 'var(--emerald)' : 'var(--crimson)';
      if (ok) {
        vEl.textContent = T(
          `✓ 叠得够厚！除以高塔层数后误差压进抛硬币生死线（指数 ${gamma.toFixed(3)}）→ 黎曼猜想守住`,
          `✓ Stack tall enough! Error locked below coin-flip line (exp ${gamma.toFixed(3)}) → RH HOLDS`,
          `✓ R_q0(x) ≤ C · x^(${gamma.toFixed(3)}) — 击穿 -1/2 临界屏障 → GRH 成立`,
          `✓ R_q0(x) ≤ C · x^(${gamma.toFixed(3)}) — PIERCES -1/2 BARRIER → GRH HOLDS`
        );
      } else {
        vEl.textContent = T(
          `✗ 叠得太矮！误差冲破生死线（指数 ${gamma.toFixed(3)}）→ 防线当场碎裂`,
          `✗ Stack too short! Error breaks past golden line (exp ${gamma.toFixed(3)}) → SHIELD BREAKS`,
          `✗ R_q0(x) ≤ C · x^(${gamma.toFixed(3)}) — 未达 -1/2 屏障（提升链过短）`,
          `✗ R_q0(x) ≤ C · x^(${gamma.toFixed(3)}) — FAILS -1/2 BARRIER (CHAIN TOO SHORT)`
        );
      }
    }
    alphaSlider.addEventListener('input', updateAlphaUI);

    // Act 8 3D Nebula Data & Collapse State
    const maxLayer = Math.max(1, meta.max_depth);
    const nebulaPts = nodes.map((n, i) => {
      const yNorm = -0.82 + (n.layer / maxLayer) * 1.64;
      const radius = n.id === 'Main' ? 0.01 : 0.14 + Math.pow(n.layer / maxLayer, 0.72) * 0.78 + ((i * 29) % 13) * 0.012;
      const angle = i * 2.399963229728653;
      return {
        x: Math.cos(angle) * radius,
        y: yNorm,
        z: Math.sin(angle) * radius,
        group: n.group,
        inDeg: n.in_deg,
        id: n.id
      };
    });
    const MOD_FRIENDLY_ZH = {
      'New.UpperBound.Objects.Rows': 'A军压顶枢纽',
      'New.Reduction.MainInequality': '夹逼对消核心',
      'New.Spanning.SecondMoment.SpanningTheorem': 'B军补漏引擎',
      'New.Determinant.Twist.LongForms': 'C军托底引擎',
      'Lib.Base': '整栋大楼底层地基'
    };
    let activeNebulaMod = 'New.UpperBound.Objects.Rows';
    let nebulaCollapse = null;
    let nebulaWaveStart = performance.now();

    function renderNebulaReadout() {
      if (!nebulaCollapse) return;
      const chainPreview = nebulaCollapse.path.slice(0, 4).map(i => nodes[i].id.split('.').pop()).join(' → ') + (nebulaCollapse.path.length > 4 ? ' → … → Main' : '');
      const zhName = MOD_FRIENDLY_ZH[activeNebulaMod] || activeNebulaMod;
      if (mode === 'layperson' && lang === 'zh') {
        document.getElementById('nebula-readout').innerHTML =
          `<span style="color:var(--crimson)">⚠ 抽掉承重模块：${zhName}</span><br/>` +
          `连带震塌：<strong>${nebulaCollapse.count} / ${nodes.length} 个文件（${nebulaCollapse.pct}%）</strong> · 震波传导：<strong>${nebulaCollapse.maxW} 层</strong><br/>` +
          `<span style="color:var(--gold);font-size:11.5px;">⚡ 金色断裂链已直击楼顶最终结论！</span>`;
      } else if (mode === 'layperson' && lang === 'en') {
        document.getElementById('nebula-readout').innerHTML =
          `<span style="color:var(--crimson)">⚠ PULLED MODULE: ${activeNebulaMod.split('.').pop()}</span><br/>` +
          `Files toppled: <strong>${nebulaCollapse.count} / ${nodes.length} (${nebulaCollapse.pct}%)</strong> · Domino hops: <strong>${nebulaCollapse.maxW}</strong><br/>` +
          `<span style="color:var(--gold);font-size:11.5px;">⚡ Crack races straight to the roof theorem!</span>`;
      } else {
        document.getElementById('nebula-readout').innerHTML =
          `<span style="color:var(--crimson)">⚠ REMOVED: ${activeNebulaMod}</span><br/>` +
          `Collapsed: <strong>${nebulaCollapse.count} / ${nodes.length} (${nebulaCollapse.pct}%)</strong> · Waves to Main: <strong>${nebulaCollapse.maxW}</strong><br/>` +
          `<span style="color:var(--gold);font-size:11.5px;">⚡ ${chainPreview}</span>`;
      }
    }

    function triggerNebulaCollapse(modId) {
      const idx = idToIdx.get(modId);
      if (idx === undefined) return;
      activeNebulaMod = modId;
      nebulaCollapse = runCollapse(idx);
      nebulaWaveStart = performance.now();
      document.querySelectorAll('#nebula-presets .p-chip').forEach(c => c.classList.toggle('active', c.dataset.mod === modId));
      renderNebulaReadout();
    }
    document.querySelectorAll('#nebula-presets .p-chip').forEach(c =>
      c.addEventListener('click', () => triggerNebulaCollapse(c.dataset.mod))
    );
    triggerNebulaCollapse(activeNebulaMod);
    applyCopy();

    // Background Starfield
    const bgCanvas = document.getElementById('bg-stars');
    const bgCtx = bgCanvas.getContext('2d');
    const bgStars = Array.from({ length: 140 }, () => ({
      x: Math.random(), y: Math.random(), r: Math.random() * 1.4 + 0.3,
      sp: Math.random() * 0.00018 + 0.00004, ph: Math.random() * 6.28
    }));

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

    function fitText(ctx, text, x, y, maxW) {
      if (maxW && maxW > 24) ctx.fillText(text, x, y, maxW);
      else ctx.fillText(text, x, y);
    }

    const ZETA_ZEROS = [14.1347, 21.0220, 25.0109, 30.4249, 32.9351, 37.5862, 40.9187, 43.3271, 48.0052, 49.7738];

    // Act 0: 1859 Critical Line + Zeta Spiral
    function drawAct0(t) {
      const p = prepCanvas('c-act0'); if (!p) return;
      const { ctx, W, H } = p;
      ctx.clearRect(0, 0, W, H);
      const cx = W * 0.5, cy = H * 0.52;
      const compact = W < 520;

      ctx.strokeStyle = 'rgba(56,189,248,0.06)';
      ctx.lineWidth = 1;
      for (let gx = -6; gx <= 6; gx++) {
        ctx.beginPath(); ctx.moveTo(cx + gx * (W / 12), 0); ctx.lineTo(cx + gx * (W / 12), H); ctx.stroke();
      }
      for (let gy = -4; gy <= 4; gy++) {
        ctx.beginPath(); ctx.moveTo(0, cy + gy * (H / 8)); ctx.lineTo(W, cy + gy * (H / 8)); ctx.stroke();
      }

      const grad = ctx.createLinearGradient(cx, 0, cx, H);
      grad.addColorStop(0, 'rgba(245,196,81,0.05)');
      grad.addColorStop(0.5, 'rgba(245,196,81,0.85)');
      grad.addColorStop(1, 'rgba(245,196,81,0.05)');
      ctx.strokeStyle = grad;
      ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.moveTo(cx, 0); ctx.lineTo(cx, H); ctx.stroke();

      const tHead = 10 + ((t * 4.5) % 42);
      ctx.beginPath();
      for (let s = 0; s <= 260; s++) {
        const u = tHead - (260 - s) * 0.08;
        if (u < 0) continue;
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

      ZETA_ZEROS.forEach((z, idx) => {
        const y = H * (0.92 - (z / 54) * 0.84);
        const pulse = (Math.sin(t * 2.4 - idx * 0.7) + 1) * 0.5;
        ctx.fillStyle = `rgba(245,196,81,${0.35 + pulse * 0.65})`;
        ctx.beginPath(); ctx.arc(cx, y, 3.2 + pulse * 2.8, 0, Math.PI * 2); ctx.fill();
        ctx.strokeStyle = `rgba(245,196,81,${0.45 * (1 - pulse)})`;
        ctx.lineWidth = 1.5;
        ctx.beginPath(); ctx.arc(cx, y, 6 + pulse * 22, 0, Math.PI * 2); ctx.stroke();
      });

      ctx.fillStyle = 'rgba(245,196,81,0.82)';
      ctx.font = compact ? '700 10.5px sans-serif' : '700 12px sans-serif';
      if (compact) {
        ctx.textAlign = 'center';
        fitText(ctx, T('◆ 1859 黎曼黄金平衡轴', '◆ 1859 RIEMANN GOLDEN LINE', '◆ 临界线 Re(s) = 1/2', '◆ CRITICAL LINE Re(s) = 1/2'), cx, 20, W - 24);
        ctx.textAlign = 'left';
      } else {
        fitText(ctx, T('◀ 1859 黎曼黄金平衡轴（所有素数节奏精准对齐）', '◀ 1859 RIEMANN GOLDEN LINE (PRIME RHYTHM AXIS)', '◀ 临界线 Re(s) = 1/2', '◀ CRITICAL LINE Re(s) = 1/2'), cx + 16, 26, W - cx - 28);
      }
    }

    // Act 1: Real Prime Error Wave inside Golden Coin-Flip ±sqrt(x) Corridor
    function drawAct1(t) {
      const p = prepCanvas('c-act1'); if (!p) return;
      const { ctx, W, H } = p;
      ctx.clearRect(0, 0, W, H);
      const compact = W < 480;
      const maxN = PRIME_STOPS[primeStopIdx] || 10000;
      const maxSqrt = Math.sqrt(maxN);
      const padL = compact ? 18 : 34, padR = compact ? 16 : 28;
      const padT = compact ? 34 : 44, padB = compact ? 52 : 52;
      const plotW = Math.max(40, W - padL - padR);
      const plotH = Math.max(60, H - padT - padB);
      const midY = padT + plotH * 0.5;
      const scaleY = (plotH * 0.44) / Math.max(1, maxSqrt);

      // Center zero line
      ctx.strokeStyle = 'rgba(148,163,184,0.25)';
      ctx.setLineDash([4, 4]);
      ctx.beginPath(); ctx.moveTo(padL, midY); ctx.lineTo(padL + plotW, midY); ctx.stroke();
      ctx.setLineDash([]);

      // Golden ±sqrt(x) coin-flip corridor fill
      const samples = 140;
      ctx.beginPath();
      for (let i = 0; i <= samples; i++) {
        const f = i / samples;
        const n = Math.max(2, Math.round(2 + f * (maxN - 2)));
        const x = padL + f * plotW;
        const y = midY - Math.sqrt(n) * scaleY;
        if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
      }
      for (let i = samples; i >= 0; i--) {
        const f = i / samples;
        const n = Math.max(2, Math.round(2 + f * (maxN - 2)));
        const x = padL + f * plotW;
        const y = midY + Math.sqrt(n) * scaleY;
        ctx.lineTo(x, y);
      }
      ctx.closePath();
      ctx.fillStyle = 'rgba(245,196,81,0.09)';
      ctx.fill();

      // Golden corridor borders
      ctx.strokeStyle = '#f5c451';
      ctx.lineWidth = 2.2;
      [1, -1].forEach(sign => {
        ctx.beginPath();
        for (let i = 0; i <= samples; i++) {
          const f = i / samples;
          const n = Math.max(2, Math.round(2 + f * (maxN - 2)));
          const x = padL + f * plotW;
          const y = midY - sign * Math.sqrt(n) * scaleY;
          if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
        }
        ctx.stroke();
      });

      // Real Prime Error Curve: pi(n) - Li(n)
      ctx.beginPath();
      let lastX = padL, lastY = midY;
      for (let i = 0; i <= samples; i++) {
        const f = i / samples;
        const n = Math.max(2, Math.round(2 + f * (maxN - 2)));
        const err = piTable[n] - liTable[n];
        const x = padL + f * plotW;
        const y = midY - err * scaleY;
        if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
        lastX = x; lastY = y;
      }
      ctx.strokeStyle = '#38bdf8';
      ctx.lineWidth = 2.4;
      ctx.stroke();

      // Glowing live head dot
      const pulse = 4.5 + Math.sin(t * 4) * 1.8;
      ctx.fillStyle = '#34d399';
      ctx.beginPath(); ctx.arc(lastX, lastY, pulse, 0, Math.PI * 2); ctx.fill();
      ctx.strokeStyle = 'rgba(52,211,153,0.45)';
      ctx.lineWidth = 2;
      ctx.beginPath(); ctx.arc(lastX, lastY, pulse + 6, 0, Math.PI * 2); ctx.stroke();

      // Labels
      ctx.fillStyle = '#fde68a';
      ctx.font = compact ? '700 10.5px sans-serif' : '700 12px sans-serif';
      fitText(ctx, T(`+√x 公平硬币上限 (+${Math.round(maxSqrt)})`, `+√x Coin Corridor (+${Math.round(maxSqrt)})`, `+√x 临界上界 (+${Math.round(maxSqrt)})`, `+√x Upper Bound (+${Math.round(maxSqrt)})`), padL + 6, padT + 12, plotW - 12);
      ctx.fillStyle = '#38bdf8';
      fitText(ctx, T(`真实素数误差（x = ${maxN.toLocaleString()}）：牢牢锁在走廊内！`, `Real Prime Error (x = ${maxN.toLocaleString()}): Locked Inside!`, `真实 π(x) − Li(x)（x = ${maxN.toLocaleString()}）`, `Actual π(x) − Li(x) (x = ${maxN.toLocaleString()})`), padL + 6, midY + plotH * 0.44 - 4, plotW - 12);
    }

    // Act 2: 803-Module 53-Layer Proof Pyramid
    function drawAct2(t) {
      const p = prepCanvas('c-act2'); if (!p) return;
      const { ctx, W, H } = p;
      ctx.clearRect(0, 0, W, H);
      const compact = W < 480;
      const padT = compact ? 42 : 54, padB = compact ? 42 : 46;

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

      const glowR = (compact ? 12 : 16) + Math.sin(t * 3) * 3.5;
      ctx.strokeStyle = 'rgba(245,196,81,0.85)';
      ctx.lineWidth = 2;
      ctx.beginPath(); ctx.arc(W * 0.5, padT, glowR, 0, Math.PI * 2); ctx.stroke();
      ctx.fillStyle = '#fef08a';
      ctx.font = compact ? '700 11px sans-serif' : '700 12.5px sans-serif';
      ctx.textAlign = 'center';
      fitText(
        ctx,
        T('2026：803 个文件、53 层无环大厦（顶层仅 38 行）', '2026: 803 FILES · 53 LAYERS (38-LINE APEX)', '38 行 TCB (Statements + Main)', '38-LINE TCB (Statements + Main)'),
        W * 0.5, padT - (compact ? 18 : 24), W - 20
      );
      ctx.textAlign = 'left';
    }

    // Act 3: One-Sided Trap & Ghost Annihilation
    function drawAct3(t) {
      const p = prepCanvas('c-act3'); if (!p) return;
      const { ctx, W, H } = p;
      ctx.clearRect(0, 0, W, H);
      const compact = W < 480;
      const midX = W * (compact ? 0.54 : 0.56);

      const lx0 = compact ? 14 : 28, lx1 = midX - (compact ? 10 : 20), lyMid = H * 0.52;
      const envScale = Math.min(122, H * 0.34);
      ctx.strokeStyle = 'rgba(148,163,184,0.22)';
      ctx.beginPath(); ctx.moveTo(lx0, lyMid); ctx.lineTo(lx1, lyMid); ctx.stroke();

      ctx.beginPath();
      for (let i = 0; i <= 120; i++) {
        const f = i / 120;
        const x = lx0 + f * (lx1 - lx0);
        const env = envScale / Math.pow(1 + f * 6.5, 0.52);
        const y = lyMid - env;
        if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
      }
      ctx.strokeStyle = '#f5c451';
      ctx.lineWidth = 2.4;
      ctx.stroke();

      ctx.beginPath();
      for (let i = 0; i <= 160; i++) {
        const f = i / 160;
        const x = lx0 + f * (lx1 - lx0);
        const env = (envScale * 0.92) / Math.pow(1 + f * 6.5, 0.52);
        const osc = Math.sin(f * 24 - t * 2.5) * 0.45 + Math.cos(f * 53 + t * 1.4) * 0.35 - 0.15;
        const val = Math.min(env * 0.88, osc * env);
        const y = lyMid - val;
        if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
      }
      ctx.strokeStyle = '#38bdf8';
      ctx.lineWidth = 1.9;
      ctx.stroke();

      const leftMaxW = Math.max(80, lx1 - lx0 - 6);
      ctx.fillStyle = '#f5c451'; ctx.font = compact ? '700 10.5px sans-serif' : '700 12px sans-serif';
      fitText(ctx, T('金色天花板（绝不超标）', 'Golden Upper Ceiling', '单侧上界: x^(-1/2 + ε)', 'Upper Bound: x^(-1/2 + ε)'), lx0 + 4, Math.max(22, lyMid - envScale - 8), leftMaxW);
      ctx.fillStyle = '#38bdf8';
      fitText(ctx, T('素数波动曲线', 'Prime Wobble Curve', '素数余项 R_q0(x)', 'Prime Remainder R_q0(x)'), lx0 + 4, Math.min(H - 54, lyMid + envScale * 0.72), leftMaxW);

      const rxLine = midX + (W - midX) * (compact ? 0.16 : 0.34);
      const rightPad = compact ? 12 : 22;
      const rightW = Math.max(40, W - rxLine - rightPad);
      const topBox = compact ? 24 : 36;
      const botBox = compact ? H - 54 : H - 48;
      ctx.fillStyle = 'rgba(52,211,153,0.06)';
      ctx.fillRect(rxLine, topBox, rightW, botBox - topBox);
      ctx.strokeStyle = '#f5c451'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(rxLine, topBox); ctx.lineTo(rxLine, botBox); ctx.stroke();

      ctx.fillStyle = '#34d399'; ctx.font = compact ? '700 10px sans-serif' : '700 11.5px sans-serif';
      fitText(ctx, T('禁区：反例清零', 'GHOST-FREE ZONE', '零点清零 Re>1/2', 'ZERO-FREE Re>1/2'), rxLine + 8, topBox + 18, rightW - 12);

      for (let k = 0; k < 5; k++) {
        const cycle = (t * 0.55 + k * 0.21) % 1;
        const spanX = Math.max(20, rightW - 24);
        const zx = rxLine + 14 + ((k * 0.16 + cycle * 0.35) % 0.88) * spanX;
        const zy = topBox + 36 + k * ((botBox - topBox - 52) / 4);
        const alpha = Math.max(0, 1 - cycle * 1.45);
        if (alpha > 0.02) {
          ctx.strokeStyle = `rgba(244,63,94,${alpha})`;
          ctx.lineWidth = 1.8;
          ctx.beginPath(); ctx.arc(zx, zy, 4 + cycle * (compact ? 14 : 22), 0, Math.PI * 2); ctx.stroke();
          ctx.fillStyle = `rgba(244,63,94,${alpha})`;
          ctx.beginPath(); ctx.arc(zx, zy, 3.6 * alpha, 0, Math.PI * 2); ctx.fill();
        }
        ctx.fillStyle = '#f5c451';
        ctx.beginPath(); ctx.arc(rxLine, zy, 4, 0, Math.PI * 2); ctx.fill();
      }
    }

    // Act 4: Interactive 10,000 Sandwich Cancellation Squeeze
    function drawAct4(t) {
      const p = prepCanvas('c-act4'); if (!p) return;
      const { ctx, W, H } = p;
      ctx.clearRect(0, 0, W, H);
      const compact = W < 480;
      const cycle = (t * 0.34) % 1;
      const autoSqueeze = cycle < 0.55 ? (cycle / 0.55) : (cycle < 0.8 ? 1.0 : Math.max(0, 1 - (cycle - 0.8) / 0.2));
      const squeeze = squeezeCancelled ? 1.0 : autoSqueeze;
      const ease = squeeze * squeeze * (3 - 2 * squeeze);
      const clickAge = (performance.now() - squeezeFlashAt) * 0.001;
      const clickFlash = squeezeCancelled ? Math.max(0.45, Math.exp(-clickAge * 1.4)) : 0;
      const autoFlash = (cycle >= 0.52 && cycle <= 0.72) ? Math.sin(((cycle - 0.52) / 0.20) * Math.PI) : 0;
      const flash = Math.max(clickFlash, autoFlash);

      const bx = compact ? 14 : W * 0.10, bw = compact ? W - 28 : W * 0.80;
      const topBase = compact ? 44 : 58;
      const botBase = H - (compact ? 64 : 72);
      const travel = compact ? H * 0.17 : H * 0.23;
      const topY = topBase + ease * travel;
      const botY = botBase - ease * travel;

      // Upper Piston
      ctx.fillStyle = 'rgba(56,189,248,0.18)';
      ctx.fillRect(bx, 16, bw, Math.max(12, topY - 16));
      ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(bx, topY); ctx.lineTo(bx + bw, topY); ctx.stroke();
      ctx.fillStyle = '#bae6fd'; ctx.font = compact ? '700 11px sans-serif' : '700 13px sans-serif';
      fitText(
        ctx,
        T('▼ 上界压顶：10,000 − 蚂蚁误差', '▼ UPPER PRESS: 10,000 − ANT ERROR', '▼ 定理 A + B（上界）：mainAmount − (n/d)·m·rem', '▼ THEOREM A + B (UPPER): mainAmount − (n/d)·m·rem'),
        bx + 8, topY - 10, bw - 16
      );

      // Lower Piston
      ctx.fillStyle = 'rgba(245,196,81,0.16)';
      ctx.fillRect(bx, botY, bw, Math.max(12, H - (compact ? 42 : 36) - botY));
      ctx.strokeStyle = '#f5c451'; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(bx, botY); ctx.lineTo(bx + bw, botY); ctx.stroke();
      ctx.fillStyle = '#fde68a'; ctx.font = compact ? '700 11px sans-serif' : '700 13px sans-serif';
      fitText(
        ctx,
        T('▲ 下界托底：10,000 − 12', '▲ LOWER JACK: 10,000 − 12', '▲ 定理 C（下界）：mainAmount − 3·loss', '▲ THEOREM C (LOWER): mainAmount − 3·loss'),
        bx + 8, botY + (compact ? 18 : 24), bw - 16
      );

      // Center Box
      const midY = (topY + botY) * 0.5;
      const boxPad = compact ? 10 : 22;
      const boxH = Math.max(compact ? 40 : 48, botY - topY - 14);
      ctx.fillStyle = `rgba(129,140,248,${0.22 + flash * 0.35})`;
      ctx.strokeStyle = flash > 0.2 ? '#fef08a' : '#818cf8';
      ctx.lineWidth = 2.2;
      ctx.fillRect(bx + boxPad, midY - boxH * 0.5, bw - boxPad * 2, boxH);
      ctx.strokeRect(bx + boxPad, midY - boxH * 0.5, bw - boxPad * 2, boxH);

      ctx.textAlign = 'center';
      ctx.fillStyle = '#ffffff';
      ctx.font = compact ? '800 12px sans-serif' : '800 15px sans-serif';
      const innerMaxW = bw - boxPad * 2 - 12;
      if (flash > 0.25) {
        ctx.fillStyle = '#fef08a';
        fitText(
          ctx,
          T('⚡ 10,000 抵消蒸发！⇒ 蚂蚁误差 ≤ 12', '⚡ 10,000 EVAPORATES! ⇒ ANT ERROR ≤ 12', '⚡ mainAmount 抵消！ ⟹ m·rem ≤ f·a·log⁵b', '⚡ mainAmount CANCELS! ⟹ m·rem ≤ f·a·log⁵b'),
          W * 0.5, midY + 5, innerMaxW
        );
        ctx.strokeStyle = `rgba(245,196,81,${flash * 0.85})`;
        ctx.lineWidth = 3;
        ctx.beginPath(); ctx.arc(W * 0.5, midY, 18 + (1 - flash) * (compact ? 80 : 130), 0, Math.PI * 2); ctx.stroke();
      } else {
        fitText(
          ctx,
          T('📦 10,000 吨巨箱 + 藏在里面的“素数误差蚂蚁”', '📦 10,000-TON BOX + HIDDEN PRIME-ERROR ANT', '扭曲格余体积：(Covolume + 2·Index) / dim', 'TwistedLattice: (Covolume + 2·Index) / dim'),
          W * 0.5, midY + 5, innerMaxW
        );
      }
      ctx.textAlign = 'left';
    }

    // Act 5: Paper-Stacking / Theta-Lift Chain
    function drawAct5(t) {
      const p = prepCanvas('c-act5'); if (!p) return;
      const { ctx, W, H } = p;
      ctx.clearRect(0, 0, W, H);
      const compact = W < 480;
      const steps = Math.max(2, Math.round(2 + sliderAlpha * 14));
      const ok = sliderAlpha >= 0.49;
      const xY = W * 0.30, xX = W * 0.72;
      const topY = compact ? 44 : 58, botY = H - (compact ? 62 : 64);

      ctx.font = compact ? '700 11px sans-serif' : '700 12px sans-serif';
      ctx.textAlign = 'center';
      ctx.fillStyle = '#38bdf8';
      fitText(ctx, T('叠层主塔（分摊误差）', 'Stacked Signal Tower', '不定链 U(Y_j)', 'Indefinite Chain U(Y_j)'), xY, compact ? 24 : 34, W * 0.44);
      ctx.fillStyle = '#f5c451';
      fitText(ctx, T('配重辅助塔', 'Counterweight Tower', '定源 U(X_j)', 'Definite Source U(X_j)'), xX, compact ? 24 : 34, W * 0.42);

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
        ctx.strokeStyle = `rgba(245,196,81,${0.15 + pulse * 0.4})`;
        ctx.setLineDash([4, 4]);
        ctx.beginPath(); ctx.moveTo(xY + 10, y); ctx.lineTo(xX - 10, y); ctx.stroke();
        ctx.setLineDash([]);

        ctx.fillStyle = ok ? '#38bdf8' : '#f43f5e';
        ctx.beginPath(); ctx.arc(xY, y, (compact ? 4.5 : 6) + pulse * 2.5, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = '#f5c451';
        ctx.beginPath(); ctx.arc(xX, y, (compact ? 4 : 5) + pulse * 2, 0, Math.PI * 2); ctx.fill();
      }
      ctx.fillStyle = ok ? '#34d399' : '#f43f5e';
      ctx.font = compact ? '800 11.5px sans-serif' : '800 13px sans-serif';
      fitText(
        ctx,
        ok
          ? T(`叠层高度 x^${sliderAlpha.toFixed(2)} ⇒ 压进抛硬币生死线`, `Stack x^${sliderAlpha.toFixed(2)} ⇒ GOLDEN LINE LOCKED`, `m = x^${sliderAlpha.toFixed(2)} ⇒ 临界线锁定`, `m = x^${sliderAlpha.toFixed(2)} ⇒ CRITICAL LINE LOCKED`)
          : T(`叠层高度 x^${sliderAlpha.toFixed(2)} ⇒ 叠得太矮，防线碎裂！`, `Stack x^${sliderAlpha.toFixed(2)} ⇒ SHIELD SHATTERED!`, `m = x^${sliderAlpha.toFixed(2)} ⇒ 屏障失守`, `m = x^${sliderAlpha.toFixed(2)} ⇒ BARRIER SHATTERED`),
        W * 0.5, H - (compact ? 42 : 22), W - 20
      );
      ctx.textAlign = 'left';
    }

    // Act 6: Three Heavy Engines Mini Canvases
    function drawAct6(t) {
      const pA = prepCanvas('c-act6a');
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
          const h = 26 + ((Math.sin(t * 2.5 + idx) + 1) * 0.5) * (H * 0.42);
          ctx.fillStyle = 'rgba(56,189,248,0.72)';
          ctx.fillRect(x - 4, H - 14 - h, 8, h);
        });
      }
      const pB = prepCanvas('c-act6b');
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
        ctx.fillStyle = '#6ee7b7'; ctx.font = W < 360 ? '700 11px sans-serif' : '700 12px sans-serif'; ctx.textAlign = 'center';
        fitText(ctx, T('覆盖率 ≥ 99.9%（绝不漏风）', 'COVERAGE ≥ 99.9%', 'SPAN ≥ (1 − 4/b²)·dim', 'SPAN ≥ (1 − 4/b²)·dim'), cx, cy + 4, W - 20);
        ctx.textAlign = 'left';
      }
      const pC = prepCanvas('c-act6c');
      if (pC) {
        const { ctx, W, H } = pC; ctx.clearRect(0, 0, W, H);
        const N = 5, pad = 20, cw = (W - pad * 2) / N, ch = (H - pad * 2) / N;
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

    // Act 7: TRUE 3D Rotating 803-Node Proof Nebula + Live Crimson Shockwave Lightning
    function drawAct7(t) {
      const p = prepCanvas('c-act7'); if (!p) return;
      const { ctx, W, H } = p;
      ctx.clearRect(0, 0, W, H);
      const rot = t * 0.28;
      const cosR = Math.cos(rot), sinR = Math.sin(rot);
      const fov = 2.6, scale = Math.min(W, H) * 0.56;
      const cx = W * 0.5, cy = H * 0.51;
      const waveAge = (performance.now() - nebulaWaveStart) / 240;

      const proj = new Float32Array(nodes.length * 3);
      for (let i = 0; i < nebulaPts.length; i++) {
        const pt = nebulaPts[i];
        const rx = pt.x * cosR - pt.z * sinR;
        const rz = pt.x * sinR + pt.z * cosR;
        const k = fov / (fov + rz + 1.15);
        proj[i * 3] = cx + rx * scale * k;
        proj[i * 3 + 1] = cy + pt.y * scale * 0.92 * k;
        proj[i * 3 + 2] = rz;
      }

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

    // Act 8: Citations Radial Audit Ring
    function drawAct8(t) {
      const p = prepCanvas('c-act8'); if (!p) return;
      const { ctx, W, H } = p;
      ctx.clearRect(0, 0, W, H);
      const compact = W < 480 || H < 290;
      const cx = W * 0.5, cy = H * (compact ? 0.42 : 0.48);
      const R = Math.min(W, H) * (compact ? 0.28 : 0.31);
      const total = Math.max(1, audit.total_checked);
      const segs = [
        { val: audit.confirmed_count, col: '#34d399' },
        { val: audit.state_counts['work found, no place given'] || 0, col: '#f5c451' },
        { val: audit.state_counts['place confirmed at second hand'] || 0, col: '#38bdf8' },
        { val: audit.state_counts['not compared, no place given'] || 0, col: '#f43f5e' }
      ];
      let ang = -Math.PI / 2 + Math.sin(t * 0.6) * 0.08;
      ctx.lineWidth = compact ? 18 : 28;
      segs.forEach(s => {
        const span = (s.val / total) * Math.PI * 2;
        ctx.strokeStyle = s.col;
        ctx.beginPath(); ctx.arc(cx, cy, R, ang, ang + span - 0.03); ctx.stroke();
        ang += span;
      });
      ctx.textAlign = 'center';
      ctx.fillStyle = '#fff'; ctx.font = compact ? '800 22px ui-monospace, monospace' : '800 32px ui-monospace, monospace';
      fitText(ctx, `${audit.confirmed_count}/${audit.total_checked}`, cx, cy + (compact ? 3 : 4), R * 1.55);
      ctx.fillStyle = '#94a3b8'; ctx.font = compact ? '10.5px sans-serif' : '12.5px sans-serif';
      fitText(
        ctx,
        T(`另有 ${audit.unchecked_files_count} 个文件未核对`, `+ ${audit.unchecked_files_count} FILES UNCHECKED`, `+ ${audit.unchecked_files_count} 个未查文件`, `+ ${audit.unchecked_files_count} UNCHECKED FILES`),
        cx, cy + (compact ? 20 : 28), R * 1.75
      );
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

      if (cinemaPlaying) {
        const dur = ACT_DURATIONS[currentAct];
        const frac = Math.min(1, (now - actStartTime) / dur);
        segEls[currentAct].querySelector('.seg-fill').style.width = `${(frac * 100).toFixed(1)}%`;
        if (frac >= 1) {
          if (currentAct < ACT_COUNT - 1) goTo(currentAct + 1);
          else setCinema(false);
        }
      }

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

    // Deterministic Control API for keyboard, embeds, tests, and 1080p MP4 video renderer
    window.GRH_KEYNOTE = {
      count: ACT_COUNT,
      goTo,
      setLang: applyLang,
      setMode: applyMode,
      setPrimeRange: (idx) => {
        primeStopIdx = Math.max(0, Math.min(PRIME_STOPS.length - 1, Number(idx) || 0));
        primeSlider.value = String(primeStopIdx);
        updatePrimeLabUI();
      },
      setCancelState,
      triggerCollapse: triggerNebulaCollapse,
      setCinema,
      getAct: () => currentAct,
      getMode: () => mode,
      getLang: () => lang
    };

    goTo(0);
    requestAnimationFrame(tick);
  })();
  </script>
</body>
</html>
"""
