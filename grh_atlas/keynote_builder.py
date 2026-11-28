"""Cinematic 10-Act 16:9 Interactive Keynote builder for GRH Atlas (`docs/index.html`).

Renders a full-bleed Apple Keynote x 3Blue1Brown visual storytelling experience with:
- Dual-track audience modes: Layperson Intuitive Story Mode (default, zero PhD jargon,
  everyday physical metaphors) and Expert Mathematical Mode (one-click toggle).
- Bottom cinema subtitle bar with 1-sentence plain-language takeaways per Act.
- Live 60fps Canvas animations, a true 3D rotating 803-node proof nebula,
  EN/ZH bilingual toggle, Play 60s Cinema auto-director mode, and Web Audio synthesis.
"""

from __future__ import annotations


def render_keynote_html() -> str:
    """Return the self-contained 10-Act Cinematic Keynote HTML (`docs/index.html`)."""
    return """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
  <title>GRH Atlas — 10-Act Visual Story for the 477k-Line Lean 4 Proof of GRH</title>
  <meta name="description" content="A 10-act cinematic visual story & 3D proof observatory explaining the 477,124-line Lean 4 proof of the Generalized Riemann Hypothesis — in both plain-language Layperson Mode and full Expert Mode." />
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%2303050c'/%3E%3Ccircle cx='32' cy='32' r='22' fill='none' stroke='%2338bdf8' stroke-width='2.5' opacity='0.55'/%3E%3Cpath d='M32 10l4.5 17.5L54 32l-17.5 4.5L32 54l-4.5-17.5L10 32l17.5-4.5z' fill='%23f5c451'/%3E%3C/svg%3E" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="https://zhangcy122.github.io/grh-atlas/" />
  <meta property="og:title" content="GRH Atlas — Inside the 477k-Line Lean 4 Proof of the Generalized Riemann Hypothesis" />
  <meta property="og:description" content="Understand the 477,124-line Lean 4 GRH proof in 60 seconds with Layperson Story Mode, physical metaphors, live 3D collapse nebula, and Expert Mode." />
  <meta property="og:image" content="https://zhangcy122.github.io/grh-atlas/og-preview.png" />
  <meta property="og:image:width" content="1280" />
  <meta property="og:image:height" content="640" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="GRH Atlas — 10-Act Visual Story for the 477k-Line Lean 4 GRH Proof" />
  <meta name="twitter:description" content="Weighing an invisible ant inside a 10-ton shipping container: understand the 477,124-line Lean 4 GRH proof in 60 seconds, then collapse its 3D proof galaxy live." />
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
    .stage-grid-nebula { grid-template-columns: 0.88fr 1.32fr; }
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
      .stage-grid { gap: 24px; max-height: 490px; }
      .headline { font-size: clamp(26px, 3.6vw, 46px); }
      .headline-sm { font-size: clamp(22px, 2.5vw, 32px); }
      .lead { font-size: 13.5px; line-height: 1.5; margin-top: 8px; }
      .math-plaque { margin-top: 10px; padding: 9px 13px; font-size: 12px; }
      .preset-row { margin-top: 10px; gap: 6px; }
      .p-chip { padding: 4px 9px; font-size: 11px; }
      .viz-frame { min-height: 280px; max-height: 450px; }
      .cinema-subtitle { bottom: 48px; padding: 7px 16px; font-size: 12.5px; }
      .director-bar { padding: 6px 24px 10px; }
    }

    /* Typography */
    .act-tag {
      font-family: var(--mono); font-size: 11.5px; letter-spacing: 0.18em; text-transform: uppercase;
      color: var(--gold); margin-bottom: 12px; display: inline-flex; align-items: center; gap: 8px;
    }
    .act-tag::before {
      content: ""; width: 22px; height: 1.5px; background: var(--gold); display: inline-block;
    }
    .headline {
      font-size: clamp(30px, 4.1vw, 58px); font-weight: 800; line-height: 1.1;
      letter-spacing: -0.03em;
      background: linear-gradient(120deg, #ffffff 18%, #bae6fd 62%, #f5c451 100%);
      -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    }
    .headline-sm {
      font-size: clamp(24px, 3.0vw, 42px); font-weight: 800; line-height: 1.15;
      letter-spacing: -0.025em; color: #fff;
    }
    .lead {
      font-size: clamp(14.5px, 1.32vw, 18px); color: var(--text-1); line-height: 1.68;
      margin-top: 14px; max-width: 590px;
    }
    .math-plaque {
      margin-top: 18px; padding: 14px 18px; border-radius: 12px;
      background: rgba(5, 10, 24, 0.86); border: 1px solid rgba(56,189,248,0.28);
      font-family: var(--mono); font-size: clamp(12px, 1.08vw, 14px); color: #e0f2fe;
      line-height: 1.6;
      box-shadow: 0 12px 32px rgba(0,0,0,0.42);
    }
    .math-plaque strong { color: var(--gold); }
    .cite-pin {
      margin-top: 11px; font-family: var(--mono); font-size: 11.5px; color: var(--text-2);
    }
    .cite-pin code { color: var(--cyan); }

    /* Visual Frames */
    .viz-frame {
      position: relative; width: 100%; height: 100%; min-height: 340px; max-height: 560px;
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
      position: relative; z-index: 2; padding: 26px 34px; border-radius: 20px;
      background: radial-gradient(circle, rgba(3,5,12,0.78) 0%, rgba(3,5,12,0.34) 100%);
      backdrop-filter: blur(4px); max-width: 980px;
    }
    .hero-metrics {
      display: flex; justify-content: center; flex-wrap: wrap; gap: 28px; margin-top: 24px;
    }
    .hm-item .v { font-size: clamp(22px, 2.5vw, 34px); font-weight: 800; font-family: var(--mono); }
    .hm-item .k { font-size: 11.5px; font-family: var(--mono); letter-spacing: 0.1em; text-transform: uppercase; color: var(--text-2); margin-top: 2px; }

    /* Triptych (Act 6) */
    .triptych {
      width: 100%; display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; margin-top: 18px;
    }
    @media (max-width: 960px) { .triptych { grid-template-columns: 1fr; } }
    .titan-card {
      background: rgba(9, 14, 28, 0.86); border: 1px solid var(--border); border-radius: 16px;
      padding: 15px; display: flex; flex-direction: column; text-align: left; gap: 9px;
    }
    .titan-viz { height: 200px; border-radius: 11px; overflow: hidden; background: #040712; border: 1px solid rgba(148,163,184,0.12); }
    .titan-viz canvas { width: 100%; height: 100%; display: block; }
    .titan-title { font-size: 16px; font-weight: 700; color: #fff; }
    .titan-sub { font-size: 13px; color: var(--text-1); line-height: 1.55; }

    /* Interactive Controls on Slides */
    .slider-panel {
      margin-top: 16px; padding: 14px 16px; border-radius: 12px;
      background: rgba(7, 12, 26, 0.86); border: 1px solid rgba(56,189,248,0.3);
    }
    .slider-row { display: flex; justify-content: space-between; font-family: var(--mono); font-size: 12.5px; margin-bottom: 6px; }
    input[type="range"] { width: 100%; accent-color: var(--gold); cursor: pointer; }
    .preset-row { display: flex; flex-wrap: wrap; gap: 7px; margin-top: 14px; }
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
      border-radius: 14px; padding: 14px; font-family: var(--mono); font-size: 11.8px;
      line-height: 1.5; color: #e2e8f0; text-align: left; overflow-x: auto; max-height: 270px;
      margin-top: 12px;
    }

    /* Act 10 CTA */
    .cta-row { display: flex; flex-wrap: wrap; justify-content: center; gap: 12px; margin-top: 26px; }
    .cta-btn {
      padding: 13px 20px; border-radius: 12px; font-size: 14px; font-weight: 700;
      text-decoration: none; cursor: pointer; border: 1px solid var(--border);
      background: rgba(15, 23, 42, 0.86); color: #fff; transition: all 0.18s;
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

    /* Cinema Bottom Subtitle Bar */
    .cinema-subtitle {
      position: fixed; bottom: 58px; left: 50%; transform: translateX(-50%); z-index: 38;
      width: min(1040px, 92vw);
      padding: 10px 20px; border-radius: 12px;
      background: rgba(4, 8, 20, 0.86);
      border: 1px solid rgba(245, 196, 81, 0.34);
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.55);
      backdrop-filter: blur(14px);
      display: flex; align-items: center; justify-content: center; gap: 10px;
      text-align: center;
      font-size: clamp(13px, 1.2vw, 15.5px); font-weight: 600; color: #fef9c3;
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

    /* Mobile Responsive Shell (placed last so media rules override desktop chrome cleanly) */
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
      .stage-center {
        justify-content: flex-start;
      }
      .act-tag { font-size: 10.5px; letter-spacing: 0.12em; margin-bottom: 8px; }
      .act-tag::before { width: 14px; }
      .headline { font-size: clamp(24px, 6.8vw, 34px); line-height: 1.18; }
      .headline-sm { font-size: clamp(21px, 6vw, 29px); line-height: 1.22; }
      .lead { font-size: 13.8px; line-height: 1.62; margin-top: 10px; max-width: 100%; }
      .math-plaque {
        margin-top: 12px; padding: 10px 12px; font-size: 12px; line-height: 1.55;
        overflow-wrap: anywhere;
      }
      .cite-pin { margin-top: 8px; font-size: 11px; overflow-wrap: anywhere; }

      .hero-canvas-bg { border-radius: 16px; }
      .hero-foreground {
        margin-top: 26px; padding: 18px 14px 16px; border-radius: 16px; width: 100%;
      }
      .hero-metrics {
        display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px;
        margin-top: 16px; width: 100%;
      }
      .hm-item {
        background: rgba(8, 14, 30, 0.72);
        border: 1px solid rgba(148, 163, 184, 0.16);
        border-radius: 12px; padding: 10px 8px;
      }
      .hm-item .v { font-size: 22px; }
      .hm-item .k { font-size: 10.5px; letter-spacing: 0.05em; }

      .viz-frame {
        min-height: 240px; height: 260px; max-height: 300px; border-radius: 14px;
      }
      .viz-frame-nebula { min-height: 280px; height: 310px; max-height: 340px; }
      .viz-caption {
        bottom: 8px; left: 8px; right: 8px;
        flex-direction: column; align-items: flex-start; gap: 2px;
        font-size: 10px; line-height: 1.35;
        background: rgba(3, 5, 12, 0.72); padding: 5px 8px; border-radius: 8px;
      }

      .slider-panel { margin-top: 12px; padding: 11px 12px; }
      .slider-row { font-size: 11.5px; gap: 8px; flex-wrap: wrap; }
      .preset-row { margin-top: 10px; gap: 6px; }
      .p-chip { font-size: 11px; padding: 6px 10px; }
      .tcb-pre { max-height: 180px; font-size: 11px; padding: 10px; max-width: 100%; }

      .triptych { gap: 12px; margin-top: 12px; }
      .titan-card { padding: 12px; border-radius: 14px; }
      .titan-viz { height: 155px; }
      .titan-title { font-size: 14.5px; }
      .titan-sub { font-size: 12.5px; }

      .cta-row {
        display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px;
        margin-top: 16px; width: 100%;
      }
      .cta-btn {
        justify-content: center; text-align: center; padding: 10px 10px;
        font-size: 12.5px; border-radius: 10px; width: 100%;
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
        font-size: 11.8px; line-height: 1.4;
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
      <span class="brand-full" data-i18n="brand">GRH ATLAS · VISUAL STORY</span>
      <span class="brand-short">GRH ATLAS</span>
    </div>
    <div class="top-controls">
      <div class="primary-controls">
        <button class="pill pill-mode" id="btn-mode">🌱 Layperson Mode</button>
        <button class="pill" id="btn-lang">切换中文</button>
        <button class="pill mobile-more-btn" id="btn-more-mobile" aria-expanded="false" aria-controls="top-more-drawer" aria-label="More options">⋯</button>
      </div>
      <div class="secondary-controls" id="top-more-drawer">
        <button class="pill" id="btn-sound">🔇 Sound Off</button>
        <button class="pill pill-gold" id="btn-cinema">▶ Play 60s Cinema</button>
        <a class="pill" id="btn-top-mp4" href="media/grh-atlas-cinema-1080p.mp4" download="grh-atlas-cinema-1080p.mp4" data-i18n="btn_dl_mp4">⬇ 1080p MP4</a>
        <a class="pill" href="observatory.html" data-i18n="btn_obs">Deep Observatory ↗</a>
      </div>
    </div>
  </header>

  <main class="deck" id="deck">
    <!-- ACT 1: PRIMES & THE $1M MYSTERY -->
    <section class="slide active" data-act="0">
      <div class="stage-center">
        <div class="hero-canvas-bg"><canvas id="c-act0"></canvas></div>
        <div class="hero-foreground">
          <div class="act-tag" data-i18n="a1_tag">ACT 01 · THE $1M PRIME MYSTERY</div>
          <h1 class="headline" data-i18n="a1_h1">Primes Seem Random.<br/>A 477,124-Line Proof Says No.</h1>
          <p class="lead" style="margin:14px auto 0;" data-i18n="a1_p">
            Prime numbers (2, 3, 5, 7, 11…) are the atoms of math and power modern banking encryption. The 167-year-old $1M Riemann Hypothesis bets their wobble stays locked inside a razor-thin cage. Someone just wrote 477,124 lines of code verified by an incorruptible robot referee — yet no human has read it.
          </p>
          <div class="hero-metrics">
            <div class="hm-item"><div class="v" style="color:var(--gold)">803</div><div class="k" data-i18n="m_files">CODE FILES</div></div>
            <div class="hm-item"><div class="v" style="color:var(--cyan)" id="hm-decls">23,132</div><div class="k" data-i18n="m_decls">VERIFIED STEPS</div></div>
            <div class="hm-item"><div class="v" style="color:var(--emerald)">0</div><div class="k" data-i18n="m_sorry">LOGIC GAPS</div></div>
            <div class="hm-item"><div class="v" style="color:var(--indigo)">53</div><div class="k" data-i18n="m_depth">TOWER FLOORS</div></div>
          </div>
        </div>
      </div>
    </section>

    <!-- ACT 2: ROBOT REFEREE & 38-LINE CONTRACT -->
    <section class="slide" data-act="1">
      <div class="stage-grid">
        <div>
          <div class="act-tag" data-i18n="a2_tag">ACT 02 · THE 38-LINE CONTRACT</div>
          <h2 class="headline-sm" data-i18n="a2_h1">38 Lines You Check.<br/>477,124 Lines Checked by Robot.</h2>
          <p class="lead" data-i18n="a2_p">
            Think of Lean 4 as an incorruptible robot referee that verified every logical step from bottom to top. Humans only need to inspect the top <strong>38-line contract</strong> (did the author write the true math question?), while 803 strictly layered code blocks hold up the pyramid below.
          </p>
          <div class="math-plaque" data-i18n="a2_plaque">
            <strong>Trust Leverage:</strong> 38-line top contract → 477,124 lines verified (<strong>12,556×</strong>)<br/>
            <strong>Circular Cheating:</strong> 0 · <strong>Skipped Steps:</strong> 0
          </div>
          <div class="cite-pin" data-i18n="a2_cite">Top contract files: <code>Statements.lean (16 lines)</code> · <code>Main.lean (22 lines)</code></div>
        </div>
        <div class="viz-frame">
          <canvas id="c-act1"></canvas>
          <div class="viz-caption"><span data-i18n="a2_cap_l">803-BLOCK PYRAMID · TOP TO BASE</span><span data-i18n="a2_cap_r">GOLD: 38-LINE CONTRACT · CYAN: NEW PROOF · INDIGO: BASE</span></div>
        </div>
      </div>
    </section>

    <!-- ACT 3: LOCK ONE DOOR, VANISH EVERY GHOST -->
    <section class="slide" data-act="2">
      <div class="stage-grid">
        <div>
          <div class="act-tag" data-i18n="a3_tag">ACT 03 · THE CLEVER FLIP</div>
          <h2 class="headline-sm" data-i18n="a3_h1">Don't Hunt Ghosts.<br/>Lock One Ceiling Instead.</h2>
          <p class="lead" data-i18n="a3_p">
            For 167 years, mathematicians hunted counterexample “ghosts” one by one across an infinite ocean. This proof flips the board: prove prime fluctuations <strong>never break through one upper ceiling</strong> — and a classic math rule automatically vaporizes every counterexample ghost on the forbidden side.
          </p>
          <div class="math-plaque" data-i18n="a3_plaque">
            <strong>Strategy Flip:</strong> Prime wobble never exceeds ceiling &nbsp;⟹&nbsp; <strong>All counterexample ghosts vanish!</strong>
          </div>
          <div class="cite-pin" data-i18n="a3_cite">Key pivot files: <code>OneSidedBound.lean</code> · <code>Criterion.lean</code></div>
        </div>
        <div class="viz-frame">
          <canvas id="c-act2"></canvas>
          <div class="viz-caption"><span data-i18n="a3_cap_l">PRIME WOBBLE TRAPPED BELOW CEILING</span><span data-i18n="a3_cap_r">FORBIDDEN ZONE CLEARED AUTOMATICALLY</span></div>
        </div>
      </div>
    </section>

    <!-- ACT 4: WEIGHING AN ANT INSIDE A 10-TON CONTAINER -->
    <section class="slide" data-act="3">
      <div class="stage-grid">
        <div>
          <div class="act-tag" data-i18n="a4_tag">ACT 04 · THE HEART OF THE PROOF</div>
          <h2 class="headline-sm" data-i18n="a4_h1">Weigh an Invisible Ant<br/>Inside a 10-Ton Container.</h2>
          <p class="lead" data-i18n="a4_p">
            Prime errors are too elusive to weigh directly. So the proof hides the “ant” inside a giant <strong>10-ton shipping container</strong>: a hydraulic jack pushes up from below, a steel press pushes down from above — then the identical <strong>10-ton container cancels out in a flash</strong>, exposing the ant’s exact upper limit!
          </p>
          <div class="math-plaque" data-i18n="a4_plaque">
            <span style="color:var(--gold)">10-Ton Container − Loss</span> ≤ Box ≤ <span style="color:var(--cyan)">10-Ton Container − Ant Weight</span><br/>
            ⟹ &nbsp;<strong>Subtract the 10-Ton Container → Ant Error is Trapped!</strong>
          </div>
          <div class="cite-pin" data-i18n="a4_cite">Heart of the proof: <code>New/Reduction/MainInequality.lean#L87</code></div>
        </div>
        <div class="viz-frame">
          <canvas id="c-act3"></canvas>
          <div class="viz-caption"><span data-i18n="a4_cap_l">TWO-SIDED CONTAINER SQUEEZE</span><span data-i18n="a4_cap_r">10-TON MAIN TERM CANCELS OUT</span></div>
        </div>
      </div>
    </section>

    <!-- ACT 5: HUMAN-PYRAMID AMPLIFIER -->
    <section class="slide" data-act="4">
      <div class="stage-grid">
        <div>
          <div class="act-tag" data-i18n="a5_tag">ACT 05 · THE AMPLIFIER TRICK</div>
          <h2 class="headline-sm" data-i18n="a5_h1">Stack √x Copies Tall<br/>to Sharpen the Scale.</h2>
          <p class="lead" data-i18n="a5_p">
            Weighing one ant once has too much scale noise. So the proof clones the ant into a tall tower of <strong>√x floors</strong>, weighs the whole tower together, and divides by the floor count — shrinking the error right inside the Riemann Hypothesis golden line. Drag the slider below to test!
          </p>
          <div class="slider-panel">
            <div class="slider-row">
              <span data-i18n="a5_slider_lbl">Tower Height Exponent: <strong>floors = x<sup>α</sup></strong></span>
              <span id="k-alpha-val" style="color:var(--gold);font-weight:700;">α = 0.50 (√x)</span>
            </div>
            <input type="range" id="k-alpha-slider" min="0.00" max="0.60" step="0.01" value="0.50" />
            <div id="k-alpha-verdict" style="font-family:var(--mono);font-size:12px;margin-top:8px;color:var(--emerald);"></div>
          </div>
          <div class="cite-pin" data-i18n="a5_cite">Chain scaling: <code>New/Reduction/OneSidedBound.lean#L33</code></div>
        </div>
        <div class="viz-frame">
          <canvas id="c-act4"></canvas>
          <div class="viz-caption"><span data-i18n="a5_cap_l">STACKED AMPLIFIER TOWER</span><span data-i18n="a5_cap_r">DIVIDING BY HEIGHT SHRINKS ERROR</span></div>
        </div>
      </div>
    </section>

    <!-- ACT 6: THE THREE ENGINEERING CREWS -->
    <section class="slide" data-act="5">
      <div class="stage-center" style="align-items:stretch;text-align:left;">
        <div style="display:flex;justify-content:space-between;align-items:flex-end;flex-wrap:wrap;gap:12px;">
          <div>
            <div class="act-tag" data-i18n="a6_tag">ACT 06 · THE THREE CREWS</div>
            <h2 class="headline-sm" data-i18n="a6_h1">Three Giant Engineering Crews Building One Squeeze.</h2>
          </div>
          <div class="cite-pin" style="margin:0;" data-i18n="a6_cite"><code>Team A (47.7k lines)</code> · <code>Team B (59.2k lines)</code> · <code>Team C (73.8k lines)</code></div>
        </div>
        <div class="triptych">
          <div class="titan-card">
            <div class="titan-viz"><canvas id="c-act5a"></canvas></div>
            <div class="titan-title" style="color:var(--cyan)" data-i18n="tA_title">Crew A · The Top Steel Press (47.7k lines)</div>
            <div class="titan-sub" data-i18n="tA_sub">Pushes the upper ceiling down as tight as possible while planting the prime-error “ant” inside the top deduction.</div>
          </div>
          <div class="titan-card">
            <div class="titan-viz"><canvas id="c-act5b"></canvas></div>
            <div class="titan-title" style="color:var(--emerald)" data-i18n="tB_title">Crew B · The Brick Suppliers (59.2k lines)</div>
            <div class="titan-sub" data-i18n="tB_sub">Largest folder in the repo: guarantees there are enough valid building blocks to cover 99.9% of the roof with no leaks.</div>
          </div>
          <div class="titan-card">
            <div class="titan-viz"><canvas id="c-act5c"></canvas></div>
            <div class="titan-title" style="color:var(--gold)" data-i18n="tC_title">Crew C · The Hydraulic Jack (73.8k lines)</div>
            <div class="titan-sub" data-i18n="tC_sub">Splits the heavy base into tiny squares and props up every single one from underneath so the container floor never collapses.</div>
          </div>
        </div>
      </div>
    </section>

    <!-- ACT 7: 3D SKYSCRAPER JENGA TEST -->
    <section class="slide" data-act="6">
      <div class="stage-grid stage-grid-nebula">
        <div>
          <div class="act-tag" data-i18n="a7_tag">ACT 07 · 3D SKYSCRAPER JENGA</div>
          <h2 class="headline-sm" data-i18n="a7_h1">Pull One Pillar.<br/>Watch the 3D Tower Collapse.</h2>
          <p class="lead" data-i18n="a7_p">
            Every glowing star in this rotating 3D galaxy is one of the 803 real code files. Click any load-bearing pillar below to pull it out and watch the red domino shockwave race up to the roof!
          </p>
          <div class="preset-row" id="nebula-presets">
            <button class="p-chip active" data-mod="New.UpperBound.Objects.Rows" data-i18n="chip_rows">Top Press Hub</button>
            <button class="p-chip" data-mod="New.Reduction.MainInequality" data-i18n="chip_star">Container Squeeze</button>
            <button class="p-chip" data-mod="New.Spanning.SecondMoment.SpanningTheorem" data-i18n="chip_b">Crew B Bricks</button>
            <button class="p-chip" data-mod="New.Determinant.Twist.LongForms" data-i18n="chip_c">Crew C Jack</button>
            <button class="p-chip" data-mod="Lib.Base" data-i18n="chip_base">Ground Foundation</button>
          </div>
          <div class="math-plaque" id="nebula-readout" style="border-color:rgba(244,63,94,0.45);">
            Loading 3D collapse telemetry...
          </div>
        </div>
        <div class="viz-frame viz-frame-nebula" style="max-height:580px;">
          <canvas id="c-act6"></canvas>
          <div class="viz-caption"><span data-i18n="a7_cap_l">3D ROTATING TOWER · 803 REAL FILES · 1,733 LINKS</span><span data-i18n="a7_cap_r">GOLD BOLT = FASTEST CRACK TO THE ROOF</span></div>
        </div>
      </div>
    </section>

    <!-- ACT 8: 4.23x CODE SLIM-DOWN -->
    <section class="slide" data-act="7">
      <div class="stage-grid">
        <div>
          <div class="act-tag" data-i18n="a8_tag">ACT 08 · 4.23× CODE SLIM-DOWN</div>
          <h2 class="headline-sm" data-i18n="a8_h1">Same 5 Theorems.<br/>Shrunk 4.23× Smaller.</h2>
          <p class="lead" data-i18n="a8_p">
            The repo ships two complete robot-verified editions: the readable novel (477,124 lines) and a razor-compact script (112,827 lines) — cutting <strong>364,297 lines</strong> while proving the exact same 5 headline theorems with zero errors.
          </p>
          <div class="math-plaque" data-i18n="a8_plaque">
            Readable Edition (<code>grh/</code>): 803 files · <strong>477,124 lines</strong><br/>
            Compact Edition (<code>grh-compact/</code>): 794 files · <strong style="color:var(--emerald)">112,827 lines (4.23× smaller)</strong>
          </div>
        </div>
        <div class="viz-frame">
          <canvas id="c-act7"></canvas>
          <div class="viz-caption"><span data-i18n="a8_cap_l">LIVE 4.23× COMPRESSION ANIMATION</span><span data-i18n="a8_cap_r">364,297 LINES TRIMMED · 5 THEOREMS INTACT</span></div>
        </div>
      </div>
    </section>

    <!-- ACT 9: THE ONLY TWO THINGS HUMANS MUST AUDIT -->
    <section class="slide" data-act="8">
      <div class="stage-grid">
        <div>
          <div class="act-tag" data-i18n="a9_tag">ACT 09 · WHAT HUMANS MUST CHECK</div>
          <h2 class="headline-sm" data-i18n="a9_h1">No Need to Read 477k Lines.<br/>Check Just Two Things.</h2>
          <p class="lead" data-i18n="a9_p">
            Because the robot referee already checked every logical step, mathematicians only need to audit two doors: (1) does the <strong>38-line top contract</strong> define the true Riemann problem? (2) are the <strong>228 textbook citations</strong> pinned to real pages (only 66 verified so far, plus 122 unchecked files)?
          </p>
          <pre class="tcb-pre" id="k-tcb-code"></pre>
        </div>
        <div class="viz-frame">
          <canvas id="c-act8"></canvas>
          <div class="viz-caption"><span data-i18n="a9_cap_l">TEXTBOOK CITATION AUDIT (228 CHECKED + 122 UNCHECKED)</span><span data-i18n="a9_cap_r">66 EXACT PAGES CONFIRMED · 162 STILL OPEN</span></div>
        </div>
      </div>
    </section>

    <!-- ACT 10: EXPLORE OR SWITCH TO EXPERT MODE -->
    <section class="slide" data-act="9">
      <div class="stage-center">
        <div class="hero-canvas-bg"><canvas id="c-act9"></canvas></div>
        <div class="hero-foreground">
          <div class="act-tag" data-i18n="a10_tag">ACT 10 · YOUR TURN TO EXPLORE</div>
          <h2 class="headline" data-i18n="a10_h1">Now You Get the Big Picture.<br/>Ready to Dive Deeper?</h2>
          <p class="lead" style="margin:14px auto 0;" data-i18n="a10_p">
            Switch to Expert Mode anytime for exact mathematical formulas, step into the 803-file Deep Observatory to test collapses yourself, or download the 1080p subtitled video and 3D poster.
          </p>
          <div class="cta-row">
            <button class="cta-btn cta-primary" id="btn-replay" data-i18n="cta_replay">▶ Replay 60s Cinema</button>
            <button class="cta-btn cta-cyan" id="btn-cta-mode" data-i18n="cta_mode">🎓 Switch to Expert Math Mode</button>
            <a class="cta-btn" href="observatory.html" data-i18n="cta_obs">Launch Deep Observatory →</a>
            <a class="cta-btn" id="btn-cta-mp4" href="media/grh-atlas-cinema-1080p.mp4" download="grh-atlas-cinema-1080p.mp4" data-i18n="cta_dl_mp4">⬇ Download 1080p MP4</a>
            <a class="cta-btn" href="og-preview.png" download="grh-atlas-3d-nebula.png" data-i18n="cta_dl_png">⬇ Download 3D Poster PNG</a>
            <a class="cta-btn" href="https://github.com/zhangcy122/grh-atlas" target="_blank" rel="noopener" data-i18n="cta_star">★ Star on GitHub</a>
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

    document.getElementById('hm-decls').textContent = meta.total_declarations.toLocaleString();
    document.getElementById('k-tcb-code').textContent = (meta.tcb_snippets['Statements.lean'] || '').trim();

    // 2x2 Content Matrix: COPY[mode][lang]
    // Layperson Chinese strictly avoids unexplained graduate-level jargon.
    const COPY = {
      layperson: {
        zh: {
          brand: 'GRH ATLAS · 小白图解版',
          btn_dl_mp4: '⬇ 下载中文 1080p 视频',
          btn_obs: '深度观测站 ↗',
          a1_tag: '第一幕 · 悬赏百万美元的素数谜题',
          a1_h1: '素数看似杂乱无章。<br/>47.7 万行代码却说：它有铁律。',
          a1_p: '素数（2、3、5、7、11……只能被 1 和自己整除）是数字世界的原子，现代银行密码全靠它。167 年前的<strong>黎曼猜想</strong>（悬赏 100 万美元）赌的就是：素数的分布绝不是瞎乱跳，它的偏差被锁在极窄的铁笼里。有人写出了 47.7 万行代码并让机器人裁判逐行验完零报错，但至今没有人类通读过。',
          m_files: '代码文件数', m_decls: '机器人已验步骤', m_sorry: '逻辑漏洞', m_depth: '大厦总层数',
          a2_tag: '第二幕 · 机器人裁判与 38 行合同',
          a2_h1: '只需检查 38 行合同。<br/>底下 47 万行由电脑担保。',
          a2_p: '你可以把 Lean 4 想象成一台<strong>绝不算错账的铁面机器人裁判</strong>，它已经把 47.7 万行推演的每一步都盖了章。人类根本不用逐行通读，只需检查最顶上 <strong>38 行合同</strong>（题目有没有写歪），下面 803 块代码积木像金字塔一样层层托起最终结论。',
          a2_plaque: '<strong>信任杠杆：</strong>顶层 38 行合同 → 撬动 477,124 行零报错证明（<strong>12,556 倍</strong>）<br/><strong>循环作弊：</strong>0 处 · <strong>跳步留白：</strong>0 处',
          a2_cite: '顶层合同文件：<code>Statements.lean（16 行）</code> · <code>Main.lean（22 行）</code>',
          a2_cap_l: '803 块积木搭成的 53 层金字塔', a2_cap_r: '金色：38行合同 · 青色：核心证明 · 紫色：地基库',
          a3_tag: '第三幕 · 颠覆性的神来之笔',
          a3_h1: '不直接去大海捞鬼。<br/>改用“关门打狗”封死一侧。',
          a3_p: '167 年来，传统做法像在大海里一个一个抓“反例幽灵”。这份证明反其道而行之：只要证明素数的波动<strong>绝不会突破一侧的天花板铁笼</strong>，自然法则就会像拉闸断电一样，把禁区里所有反例幽灵瞬间清零！',
          a3_plaque: '<strong>破局思路：</strong>死死压住素数波动不超上限 &nbsp;⟹&nbsp; <strong>禁区反例幽灵全部自动消失！</strong>',
          a3_cite: '核心转折文件：<code>OneSidedBound.lean</code> · <code>Criterion.lean</code>',
          a3_cap_l: '左侧：素数波动被金色天花板压住', a3_cap_r: '右侧：反例幽灵全部湮灭清零',
          a4_tag: '第四幕 · 整座大厦最惊艳的一招',
          a4_h1: '怎么称一只看不见的蚂蚁？<br/>把它装进 10 吨集装箱！',
          a4_p: '素数误差太隐蔽，直接称不出来。作者把它悄悄塞进一个巨大的<strong>10 吨集装箱</strong>里：下面用千斤顶托出下限，上面用铁板压出上限——然后把两边一模一样的 <strong>10 吨集装箱精准抵消</strong>，藏在里面的“蚂蚁误差”上限瞬间赤裸暴露！',
          a4_plaque: '<span style="color:var(--gold)">10 吨箱子 − 少量损耗</span> ≤ 体积 ≤ <span style="color:var(--cyan)">10 吨箱子 − 蚂蚁重量</span><br/>⟹ &nbsp;<strong>两边减掉 10 吨箱子 → 素数误差上限直接锁死！</strong>',
          a4_cite: '核心机关所在文件：<code>MainInequality.lean 第 87 行</code>',
          a4_cap_l: '上下夹逼“10 吨集装箱 + 蚂蚁”', a4_cap_r: '金光闪爆：10 吨箱子精准抵消',
          a5_tag: '第五幕 · 叠罗汉放大器',
          a5_h1: '称一次误差太大？<br/>叠成 √x 层高塔一起称！',
          a5_p: '单称一只蚂蚁，秤的底噪会把结果淹没。于是证明把蚂蚁复制成一座 <strong>√x 层高塔</strong>一起称重，最后再按层数平均分摊——刚好把误差压缩到黎曼猜想梦寐以求的黄金生死线。拖动下面滑块，把高塔变矮试试看！',
          a5_slider_lbl: '高塔叠层高度指数：<strong>层数 = x<sup>α</sup></strong>',
          a5_cite: '高塔尺度设定：<code>OneSidedBound.lean 第 33 行</code>',
          a5_cap_l: '左右双塔协同叠罗汉放大信号', a5_cap_r: '除以塔高，把误差压进生死线',
          a6_tag: '第六幕 · 三支王牌工程队',
          a6_h1: '三支重型工程队，联手完成这次双边夹逼。',
          a6_cite: '<code>A 队（4.77 万行）</code> · <code>B 队（5.92 万行）</code> · <code>C 队（7.38 万行）</code>',
          tA_title: 'A 队 · 压顶铁板（4.77 万行）',
          tA_sub: '负责从上方把天花板压到最低，同时把想测量的“素数误差蚂蚁”精准塞进上界扣分项里。',
          tB_title: 'B 队 · 砖块补给（5.92 万行）',
          tB_sub: '全仓规模最大的工程队：负责证明手里合规砖块足够多，铺满 99.9% 的顶面绝不漏风。',
          tC_title: 'C 队 · 托底千斤顶（7.38 万行）',
          tC_sub: '把沉重的底座拆成密密麻麻的小方格逐块托住，保证 10 吨集装箱底板绝不塌陷。',
          a7_tag: '第七幕 · 3D 摩天大楼“抽积木”',
          a7_h1: '抽掉一根承重柱。<br/>看 3D 证明星系瞬间坍塌。',
          a7_p: '右边旋转的 3D 星云里，每一颗亮点都是真实的 1 个代码文件（共 803 个）。点击下面任意承重柱把它抽掉，观察红色多米诺骨牌如何一路震塌到楼顶！',
          chip_rows: '抽掉：压顶枢纽', chip_star: '抽掉：集装箱夹逼', chip_b: '抽掉：B队砖块', chip_c: '抽掉：C队千斤顶', chip_base: '抽掉：底层地基',
          a7_cap_l: '真 3D 旋转大楼 · 803 个真实文件 · 1,733 条连线', a7_cap_r: '金色闪电 = 直击楼顶的最短断裂链',
          a8_tag: '第八幕 · 从长篇小说到精炼剧本',
          a8_h1: '同样的 5 大结论。<br/>代码硬生生瘦身 4.23 倍。',
          a8_p: '仓库附带两份都能通过机器人校验的完整版本：详细版像长篇小说（477,124 行），精简版像紧凑剧本（112,827 行）——净删 <strong>364,297 行</strong>，但顶层结论一字不差、依然零漏洞。',
          a8_plaque: '详细可读版（<code>grh/</code>）：803 个文件 · <strong>477,124 行</strong><br/>极限精简版（<code>grh-compact/</code>）：794 个文件 · <strong style="color:var(--emerald)">112,827 行（瘦身 4.23 倍）</strong>',
          a8_cap_l: '实时 4.23 倍瘦身对比动画', a8_cap_r: '净省 364,297 行 · 5 大结论纹丝不动',
          a9_tag: '第九幕 · 人类专家只需查两件事',
          a9_h1: '不用读完 47 万行。<br/>重点只核查两道大门。',
          a9_p: '既然机器人裁判已经担保中间 47.7 万行没算错一步，人类数学家只需要像律师审合同一样核查两处：① 最顶上 <strong>38 行合同</strong>有没有写错题目；② 引用的 <strong>228 处参考书</strong>有没有抄错页码（目前仅 66 处核实了精确页码，另有 122 个文件未查）。',
          a9_cap_l: '参考书引文核查进度环（228 已查 + 122 未查）', a9_cap_r: '66 处页码精核 · 162 处待补页码',
          a10_tag: '第十幕 · 恭喜！你已经看懂了全貌',
          a10_h1: '大局已在胸中。<br/>想看专业公式或亲自拆大楼？',
          a10_p: '你随时可以一键切到「数学专家版」看硬核原始公式，或者进入 803 文件深度观测站自由搜索、拆积木，也可以直接下载带字幕的 1080p 视频和高清海报分享给朋友。',
          cta_replay: '▶ 重播 60 秒电影',
          cta_mode: '🎓 切换「数学专家版」看原公式',
          cta_obs: '进入 803 文件深度观测站 →',
          cta_dl_mp4: '⬇ 下载中文小白 1080p 视频',
          cta_dl_png: '⬇ 下载 3D 星云高清海报',
          cta_star: '★ GitHub 点赞收藏',
          sub0: '一句话秒懂：素数是数字世界的原子，167 年的黎曼猜想赌它的分布有铁律——有人写了 47.7 万行代码让电脑验完零报错，但人类还没读完。',
          sub1: '一句话秒懂：机器人裁判已经担保了底下 47 万行绝无算错，人类只需要检查最顶上 38 行“合同题目”有没有写歪。',
          sub2: '一句话秒懂：与其大海捞针抓反例幽灵，不如一侧封顶关门打狗——素数只要不超上限，所有反例幽灵就会自动清零。',
          sub3: '一句话秒懂：想称看不见的蚂蚁？把它装进 10 吨集装箱上下夹逼，把两边相同的 10 吨箱子一减，蚂蚁误差上限瞬间露馅！',
          sub4: '一句话秒懂：单称一次底噪太大，就把蚂蚁复制成 √x 层高塔一起称再平摊，刚好把精度压进黎曼猜想的黄金生死线。',
          sub5: '一句话秒懂：三支工程队各司其职——A 队铁板压顶、B 队凑齐砖块不漏风、C 队千斤顶死死托住底板。',
          sub6: '一句话秒懂：803 个代码文件构成一座 3D 摩天大楼，抽掉任何一根承重柱，红浪多米诺都会瞬间传导并震塌楼顶。',
          sub7: '一句话秒懂：同样的 5 个数学结论，精简版把 47.7 万行代码瘦身 4.23 倍缩到 11.2 万行，逻辑依然滴水不漏。',
          sub8: '一句话秒懂：人类数学家不用硬啃 47 万行，只需要像律师审合同一样盯紧两处：38 行顶层定义 + 228 条参考书页码。',
          sub9: '一句话秒懂：现在你已经比 99% 的人更懂这份 47 万行证明的骨架了——点右上角随时切专家版，或进观测站亲自拆积木！'
        },
        en: {
          brand: 'GRH ATLAS · VISUAL STORY',
          btn_dl_mp4: '⬇ 1080p MP4',
          btn_obs: 'Deep Observatory ↗',
          a1_tag: 'ACT 01 · THE $1M PRIME MYSTERY',
          a1_h1: 'Primes Seem Random.<br/>477,124 Lines Say They Obey Law.',
          a1_p: 'Prime numbers (2, 3, 5, 7, 11…) are the atoms of math and secure modern banking. The 167-year-old $1M Riemann Hypothesis bets their wobble stays locked inside a razor-thin cage. Someone just wrote 477,124 lines of code verified with zero errors by a robot referee — yet no human has read it.',
          m_files: 'CODE FILES', m_decls: 'VERIFIED STEPS', m_sorry: 'LOGIC GAPS', m_depth: 'TOWER FLOORS',
          a2_tag: 'ACT 02 · THE 38-LINE CONTRACT',
          a2_h1: 'Check 38 Lines Yourself.<br/>A Robot Checked the Other 477k.',
          a2_p: 'Think of Lean 4 as an incorruptible robot referee that verified every single logical step. Humans only need to inspect the top <strong>38-line contract</strong> (did it ask the right math question?), while 803 strictly layered blocks hold up the pyramid below.',
          a2_plaque: '<strong>Trust Leverage:</strong> 38-line top contract → 477,124 lines verified (<strong>12,556×</strong>)<br/><strong>Circular Cheating:</strong> 0 · <strong>Skipped Steps:</strong> 0',
          a2_cite: 'Top contract files: <code>Statements.lean (16 lines)</code> · <code>Main.lean (22 lines)</code>',
          a2_cap_l: '803-BLOCK PYRAMID · TOP TO BASE', a2_cap_r: 'GOLD: 38-LINE CONTRACT · CYAN: NEW PROOF · INDIGO: BASE',
          a3_tag: 'ACT 03 · THE CLEVER FLIP',
          a3_h1: "Don't Hunt Ghosts.<br/>Lock One Ceiling Instead.",
          a3_p: 'For 167 years, mathematicians hunted counterexample “ghosts” one by one in an infinite ocean. This proof flips the board: prove prime fluctuations <strong>never break through one upper ceiling</strong> — and nature’s law automatically vaporizes every ghost on the forbidden side.',
          a3_plaque: '<strong>Strategy Flip:</strong> Prime wobble stays below ceiling &nbsp;⟹&nbsp; <strong>All counterexample ghosts vanish!</strong>',
          a3_cite: 'Pivot files: <code>OneSidedBound.lean</code> · <code>Criterion.lean</code>',
          a3_cap_l: 'PRIME WOBBLE TRAPPED BELOW CEILING', a3_cap_r: 'FORBIDDEN ZONE CLEARED AUTOMATICALLY',
          a4_tag: 'ACT 04 · THE HEART OF THE PROOF',
          a4_h1: 'Weigh an Invisible Ant<br/>Inside a 10-Ton Container.',
          a4_p: 'Prime errors are too elusive to weigh directly. So the proof hides the “ant” inside a giant <strong>10-ton shipping container</strong>: a hydraulic jack pushes up from below, a steel press pushes down from above — then the identical <strong>10-ton container cancels out in a flash</strong>, exposing the ant’s upper limit!',
          a4_plaque: '<span style="color:var(--gold)">10-Ton Container − Loss</span> ≤ Box ≤ <span style="color:var(--cyan)">10-Ton Container − Ant Weight</span><br/>⟹ &nbsp;<strong>Subtract the 10-Ton Container → Ant Error is Trapped!</strong>',
          a4_cite: 'Heart of the proof: <code>MainInequality.lean#L87</code>',
          a4_cap_l: 'TWO-SIDED CONTAINER SQUEEZE', a4_cap_r: '10-TON MAIN TERM CANCELS OUT',
          a5_tag: 'ACT 05 · THE AMPLIFIER TRICK',
          a5_h1: 'Stack √x Copies Tall<br/>to Sharpen the Scale.',
          a5_p: 'Weighing one ant once has too much scale noise. So the proof clones the ant into a tall tower of <strong>√x floors</strong>, weighs the whole tower together, and divides by the floor count — shrinking the error right inside the Riemann golden line. Drag the slider below to test!',
          a5_slider_lbl: 'Tower Height Exponent: <strong>floors = x<sup>α</sup></strong>',
          a5_cite: 'Chain scaling: <code>OneSidedBound.lean#L33</code>',
          a5_cap_l: 'STACKED AMPLIFIER TOWER', a5_cap_r: 'DIVIDING BY HEIGHT SHRINKS ERROR',
          a6_tag: 'ACT 06 · THE THREE CREWS',
          a6_h1: 'Three Giant Engineering Crews Building One Squeeze.',
          a6_cite: '<code>Crew A (47.7k lines)</code> · <code>Crew B (59.2k lines)</code> · <code>Crew C (73.8k lines)</code>',
          tA_title: 'Crew A · Top Steel Press (47.7k lines)',
          tA_sub: 'Pushes the upper ceiling down as tight as possible while planting the prime-error “ant” inside the top deduction.',
          tB_title: 'Crew B · Brick Suppliers (59.2k lines)',
          tB_sub: 'Largest folder in the repo: guarantees enough valid building blocks to cover 99.9% of the roof with zero leaks.',
          tC_title: 'Crew C · Hydraulic Jack (73.8k lines)',
          tC_sub: 'Splits the heavy base into tiny squares and props up every single one from underneath so the container floor never collapses.',
          a7_tag: 'ACT 07 · 3D SKYSCRAPER JENGA',
          a7_h1: 'Pull One Pillar.<br/>Watch the 3D Tower Collapse.',
          a7_p: 'Every glowing star in this rotating 3D galaxy is one of the 803 real code files. Click any load-bearing pillar below to pull it out and watch the red domino shockwave race straight up to the roof!',
          chip_rows: 'Pull: Top Press Hub', chip_star: 'Pull: Container Squeeze', chip_b: 'Pull: Crew B Bricks', chip_c: 'Pull: Crew C Jack', chip_base: 'Pull: Ground Base',
          a7_cap_l: '3D ROTATING TOWER · 803 REAL FILES · 1,733 LINKS', a7_cap_r: 'GOLD BOLT = FASTEST CRACK TO THE ROOF',
          a8_tag: 'ACT 08 · 4.23× CODE SLIM-DOWN',
          a8_h1: 'Same 5 Theorems.<br/>Shrunk 4.23× Smaller.',
          a8_p: 'The repo ships two complete robot-verified editions: the readable novel (477,124 lines) and a compact script (112,827 lines) — cutting <strong>364,297 lines</strong> while proving the exact same 5 headline theorems with zero errors.',
          a8_plaque: 'Readable Edition (<code>grh/</code>): 803 files · <strong>477,124 lines</strong><br/>Compact Edition (<code>grh-compact/</code>): 794 files · <strong style="color:var(--emerald)">112,827 lines (4.23× smaller)</strong>',
          a8_cap_l: 'LIVE 4.23× COMPRESSION ANIMATION', a8_cap_r: '364,297 LINES TRIMMED · 5 THEOREMS INTACT',
          a9_tag: 'ACT 09 · WHAT HUMANS MUST CHECK',
          a9_h1: 'No Need to Read 477k Lines.<br/>Check Just Two Doors.',
          a9_p: 'Because the robot referee already checked every logical step, mathematicians only need to audit two things: (1) does the <strong>38-line top contract</strong> define the true Riemann problem? (2) are all <strong>228 textbook citations</strong> pinned to real pages (only 66 verified so far)?',
          a9_cap_l: 'TEXTBOOK CITATION AUDIT (228 CHECKED + 122 UNCHECKED)', a9_cap_r: '66 EXACT PAGES CONFIRMED · 162 STILL OPEN',
          a10_tag: 'ACT 10 · YOUR TURN TO EXPLORE',
          a10_h1: 'Now You Get the Big Picture.<br/>Ready to Dive Deeper?',
          a10_p: 'Switch to Expert Mode anytime for exact formulas, step into the 803-file Deep Observatory to test collapses yourself, or download the 1080p subtitled video and 3D poster.',
          cta_replay: '▶ Replay 60s Cinema',
          cta_mode: '🎓 Switch to Expert Math Mode',
          cta_obs: 'Launch Deep Observatory →',
          cta_dl_mp4: '⬇ Download 1080p MP4',
          cta_dl_png: '⬇ Download 3D Poster PNG',
          cta_star: '★ Star on GitHub',
          sub0: 'Takeaway: Primes are the atoms of numbers. The $1M Riemann Hypothesis bets they obey a tight cage — now backed by 477k robot-checked lines.',
          sub1: 'Takeaway: An incorruptible robot referee checked all 477k lines; humans only need to audit the 38-line contract on top.',
          sub2: 'Takeaway: Instead of hunting counterexample ghosts one by one, lock prime wobble below one ceiling and every ghost vanishes automatically.',
          sub3: 'Takeaway: Hide the prime-error “ant” inside a 10-ton shipping container, squeeze from both sides, cancel the container, and trap the ant!',
          sub4: 'Takeaway: Clone the ant into a √x-story tower to drown out scale noise, then divide by the height to hit the golden Riemann line.',
          sub5: 'Takeaway: Three massive crews power the squeeze — Crew A presses the ceiling, Crew B supplies leak-proof bricks, Crew C jacks up the floor.',
          sub6: 'Takeaway: All 803 files form a 3D skyscraper — pull any load-bearing pillar and watch red domino waves shatter the roof.',
          sub7: 'Takeaway: The compact edition trims 364,297 lines (4.23× smaller) while keeping the exact same 5 machine-verified theorems.',
          sub8: 'Takeaway: Humans don’t need to read 477k lines — just verify the 38-line top contract and pin the remaining textbook page numbers.',
          sub9: 'Takeaway: You now understand the architecture of the 477k-line proof — flip to Expert Mode anytime or explore all 803 files live!'
        }
      },
      expert: {
        zh: {
          brand: 'GRH ATLAS · 数学专家版',
          btn_dl_mp4: '⬇ 下载中文 1080p 视频',
          btn_obs: '深度审计台 ↗',
          a1_tag: '第一幕 · 临界线苏醒',
          a1_h1: '47.7 万行代码。<br/>零位人类通读。',
          a1_p: '一份通过 Lean 4 内核校验的广义黎曼猜想形式化证明——横跨 803 个文件、53 层 DAG、23,132 条形式化声明，仅依赖 3 条标准公理（propext / Classical.choice / Quot.sound）。',
          m_files: 'LEAN 4 文件', m_decls: '形式化声明', m_sorry: 'SORRY / 公理', m_depth: 'DAG 层深',
          a2_tag: '第二幕 · 12,556 倍信任金字塔',
          a2_h1: '只需信任 38 行。<br/>托起 47.7 万行大厦。',
          a2_p: '顶层 <code>Statements.lean</code>（16 行，仅导入 Mathlib）与 <code>Main.lean</code>（22 行）构成 TCB。下方是严格无环金字塔：306 个核心证明文件（<code>New/*</code>）稳立于 495 个底座库文件（<code>Lib/*</code>）之上，<strong>Lib → New 反向依赖严格为 0</strong>。',
          a2_plaque: '<strong>TCB 放大比：</strong>38 行 → 477,124 行（<strong>12,556×</strong>）<br/><strong>公理集：</strong>[propext, Classical.choice, Quot.sound] · <strong>Lib → New：</strong>0',
          a2_cite: '源码锚点：<code>grh/src/Statements.lean#L1-L16</code> · <code>grh/src/Main.lean#L1-L22</code>',
          a2_cap_l: '803 模块 DAG 金字塔 · LAYER 0 → 53', a2_cap_r: '金：TCB · 青：New/* · 紫：Lib/*',
          a3_tag: '第三幕 · 颠覆性的神来之笔',
          a3_h1: '不直接追捕零点。<br/>从单侧压死素数余项。',
          a3_p: '传统解析数论正面硬刚零点无区；这份证明另辟蹊径：只需证明加权素数余项满足<strong>单侧上界</strong> <code>R_{q₀}(x) ≤ x^(-1/2 + ε)</code>，选出合适的二次扭曲素数 <code>d</code>，<strong>Landau 引理</strong>瞬间清扫整个 <code>Re(s) &gt; 1/2</code> 半平面！',
          a3_plaque: 'R<sub>q₀</sub>(x) ≤ x<sup>−1/2 + ε</sup> &nbsp;⟹&nbsp; <strong>∀ χ, ∀ Re(ρ) &gt; 1/2: L(ρ, χ) ≠ 0</strong>',
          a3_cite: '源码锚点：<code>New/Reduction/OneSidedBound.lean#L239</code> · <code>New/Reduction/Zeros/Criterion.lean#L37</code>',
          a3_cap_l: '单侧包络 R(x) ≤ x^(-1/2+ε)', a3_cap_r: 'LANDAU 引理清除 Re(s) > 1/2 零点',
          a4_tag: '第四幕 · 证明的心脏',
          a4_h1: '双边夹逼扭曲格体积。<br/>巨大主项瞬间湮灭。',
          a4_p: '在核心主不等式 <code>star_inequality</code> 中，素数余项被编码进酉群自守形式的<strong>扭曲格</strong>里。定理 C 从下方顶起下界，定理 A+B 从上方压低上界——两边巨大的 <code>mainAmount</code> 精确抵消，素数余项被死死锁住！',
          a4_plaque: '<span style="color:var(--gold)">mainAmount − 3·loss</span> ≤ (V + 2δ)/d ≤ <span style="color:var(--cyan)">mainAmount − (n/d)·m·rem</span><br/>⟹ &nbsp;<strong>m · totalRemainder ≤ f · a · log⁵ b</strong>',
          a4_cite: '源码锚点：<code>New/Reduction/MainInequality.lean#L87</code>',
          a4_cap_l: 'TWISTED LATTICE COVOLUME SQUEEZE', a4_cap_r: 'MAINAMOUNT 精确抵消闪爆',
          a5_tag: '第五幕 · -1/2 临界指数的由来',
          a5_h1: 'm ≈ √x 步 Theta 提升链<br/>一举击穿临界屏障。',
          a5_p: '把 <code>m · rem ≤ f · a · log⁵ b</code> 两边同除以链长 <code>m ≈ √x</code>，分母天然送出黎曼猜想的黄金指数 <code>x^(-1/2 + 6ε)</code>。拖动下方滑块亲自验证链长缩短时防线如何碎裂！',
          a5_slider_lbl: 'Theta 提升链长度：<strong>m = x<sup>α</sup></strong>',
          a5_cite: '源码锚点：<code>New/Reduction/OneSidedBound.lean#L33</code> · <code>SeesawIdentity.lean</code>',
          a5_cap_l: '酉群提升链 U(Y₀) → ... → U(Yₘ)', a5_cap_r: '迭代跷跷板对偶 (ITERATED SEESAW)',
          a6_tag: '第六幕 · 三大支柱定理',
          a6_h1: '三座数论重型引擎，驱动同一条不等式。',
          a6_cite: '<code>New/UpperBound</code> · <code>New/Spanning</code> · <code>New/Determinant + Congruences</code>',
          tA_title: '定理 A · 短形式 (4.77 万行)',
          tA_sub: '迭代跷跷板恒等式 + 高阶 Theta 导数：阿基米德体积上界扣除 p-进素数整除增益，将 <code>−m·rem</code> 精准注入上界。',
          tB_title: '定理 B · 够多形式 (5.92 万行)',
          tB_sub: '全仓最大核心模块：Petersson 二阶矩与 Bessel 展开证明少量平移即可张成至少 (1 − 4/b²)d 维目标空间。',
          tC_title: '定理 C · 整形式必长 (7.38 万行)',
          tC_sub: 'm² 方格交换拆解出单步 Hecke L-值，动用自守 Galois 表示、Selmer 群上界与 p-进 Hodge 理论压住同余分母。',
          a7_tag: '第七幕 · 真 3D 证明星云与实时崩塌',
          a7_h1: '抽掉一根承重柱。<br/>看 3D 证明星系瞬间坍塌。',
          a7_p: '每一颗星都是 <code>grh/src</code> 的真实 Lean 4 文件，按 53 层依赖在 3D 空间旋转。点击下方任意咽喉枢纽，实时引爆反向 BFS 猩红崩塌波纹与金色闪电直穿 <code>Main.lean</code>。',
          chip_rows: 'UpperBound.Rows', chip_star: 'star_inequality', chip_b: 'Theorem B', chip_c: 'Theorem C', chip_base: 'Lib.Base',
          a7_cap_l: 'TRUE 3D PERSPECTIVE · 803 MODULES · 1,733 EDGES', a7_cap_r: '金色闪电 = 到 MAIN.LEAN 最短断裂链',
          a8_tag: '第八幕 · AI 证明的 4.23 倍极限压缩',
          a8_h1: '同一套 5 大定理。<br/>体积坍缩 4.23 倍。',
          a8_p: '仓库附带两套完整证明：可读版 <code>grh/</code>（477,124 行）与精简版 <code>grh-compact/</code>（112,827 行）——净省 <strong>364,297 行</strong>，却保持 0 <code>sorry</code> 与完全一致的顶层定理。',
          a8_plaque: '<code>grh/</code>: 803 文件 · <strong>477,124 行</strong><br/><code>grh-compact/</code>: 794 文件 · <strong style="color:var(--emerald)">112,827 行（4.23× 压缩）</strong>',
          a8_cap_l: '双版本粒子压缩演进动画', a8_cap_r: '净省 364,297 行 · 5 定理不变量',
          a9_tag: '第九幕 · 给全球数学家的审稿挑战书',
          a9_h1: '无需通读 47 万行，聚焦最小审查面。',
          a9_p: '逻辑推演由 Lean 内核保证，人类专家只需审查两大边界：<strong>38 行 TCB 定义对齐</strong>与<strong>文献精核</strong>（<code>REFERENCES.md</code> 已查 228 条中仅 66 条精确到页码/定理号，另有 122 个文件未核查）。',
          a9_cap_l: 'REFERENCES.MD 审计环 (228 已查 + 122 未查)', a9_cap_r: '66 精核 · 162 待定位置',
          a10_tag: '第十幕 · 踏入活态证明宇宙',
          a10_h1: '立即探索 803 文件深度观测站。',
          a10_p: '自由检索全部 803 个模块与 23,132 条声明、任意触发崩塌模拟器、筛选 228 条文献核验台，或阅读源码行号锚定的架构蓝图。',
          cta_replay: '▶ 重播 60 秒电影',
          cta_mode: '🌱 切回「小白直觉版」看大白话',
          cta_obs: '进入深度观测站 →',
          cta_dl_mp4: '⬇ 下载中文 1080p 视频',
          cta_dl_png: '⬇ 下载 3D 星云海报 PNG',
          cta_star: '★ Star on GitHub',
          sub0: '专家锚点：grh-lean 包含 803 文件、53 层无环 DAG、23,132 条声明与 0 sorry，仅依赖 3 条 Lean 标准公理。',
          sub1: '专家锚点：Statements.lean (16行) + Main.lean (22行) = 38 行 TCB（12,556× 放大），Lib → New 反向依赖为 0。',
          sub2: '专家锚点：通过单侧加权余项界 R_{q₀}(x) ≤ x^(-1/2+ε) + 二次扭曲 d + Landau 引理排除 Re(s) > 1/2 全部零点。',
          sub3: '专家锚点：star_inequality 用定理 C 下界与定理 A+B 上界双边夹逼扭曲格余体积，精确抵消 mainAmount。',
          sub4: '专家锚点：长度为 m ≈ √x 的酉群 Theta 提升链将 m·rem ≤ f·a·log⁵b 除以 √x，直接导出临界指数 -1/2 + 6ε。',
          sub5: '专家锚点：定理 A（跷跷板+p进增益）、定理 B（Petersson二阶矩+Bessel展开）、定理 C（m²交换+Galois/Selmer/p进Hodge）。',
          sub6: '专家锚点：点击任一枢纽运行精确反向 BFS 依赖崩塌并高亮直达 Main.lean 的最短断裂链。',
          sub7: '专家锚点：grh (477,124 行) vs grh-compact (112,827 行) 实现 4.23× 证明压缩，净省 364,297 行。',
          sub8: '专家锚点：最小人工审计面 = 38 行 TCB 定义语义核对 + REFERENCES.md 剩余 162 条待定位置与 122 未查文件。',
          sub9: '专家锚点：进入 Deep Observatory 检索全量 23,132 声明、查看源码行号锚定 BLUEPRINT.md 与 228 条文献台账。'
        },
        en: {
          brand: 'GRH ATLAS · EXPERT KEYNOTE',
          btn_dl_mp4: '⬇ 1080p MP4',
          btn_obs: 'Deep Observatory ↗',
          a1_tag: 'ACT 01 · THE CRITICAL LINE',
          a1_h1: '477,124 Lines.<br/>Zero Human Readers.',
          a1_p: "A machine-checked Lean 4 proof of the Generalized Riemann Hypothesis — 803 files, 53 layers, 23,132 declarations, using only 3 standard axioms. Let's fly inside it in 60 seconds.",
          m_files: 'LEAN 4 FILES', m_decls: 'DECLARATIONS', m_sorry: 'SORRY / AXIOMS', m_depth: 'DAG LAYERS',
          a2_tag: 'ACT 02 · THE 12,556× TRUST PYRAMID',
          a2_h1: '38 Lines You Trust.<br/>477,124 Lines Underneath.',
          a2_p: '<code>Statements.lean</code> (16 lines, importing <em>only</em> Mathlib) and <code>Main.lean</code> (22 lines) sit at Layer 0. Beneath them lies a strictly acyclic pyramid: 306 files of the new proof (<code>New/*</code>) atop 495 background files (<code>Lib/*</code>) with <strong>zero reverse imports</strong>.',
          a2_plaque: '<strong>TCB Amplification:</strong> 38 lines → 477,124 lines (<strong>12,556×</strong>)<br/><strong>Axioms:</strong> [propext, Classical.choice, Quot.sound] · <strong>Lib → New:</strong> 0',
          a2_cite: 'Source anchor: <code>grh/src/Statements.lean#L1-L16</code> · <code>grh/src/Main.lean#L1-L22</code>',
          a2_cap_l: 'LIVE 803-MODULE PYRAMID · LAYER 0 → 53', a2_cap_r: 'GOLD: TCB · CYAN: NEW · INDIGO: LIB',
          a3_tag: 'ACT 03 · THE PARADIGM TWIST',
          a3_h1: "Don't Chase Zeros.<br/>Crush One Side of Primes.",
          a3_p: 'Classical analytic number theory battles zero-free regions directly. This proof flips the board: establish a <strong>one-sided upper bound</strong> <code>R_{q₀}(x) ≤ x^(-1/2 + ε)</code>, choose a quadratic twist <code>d</code>, and <strong>Landau’s lemma</strong> eliminates every zero in <code>Re(s) &gt; 1/2</code>.',
          a3_plaque: 'R<sub>q₀</sub>(x) ≤ x<sup>−1/2 + ε</sup> &nbsp;⟹&nbsp; <strong>∀ χ, ∀ Re(ρ) &gt; 1/2: L(ρ, χ) ≠ 0</strong>',
          a3_cite: 'Source anchor: <code>New/Reduction/OneSidedBound.lean#L239</code> · <code>New/Reduction/Zeros/Criterion.lean#L37</code>',
          a3_cap_l: 'ONE-SIDED ENVELOPE R(x) ≤ x^(-1/2+ε)', a3_cap_r: 'LANDAU ZERO REPULSION IN Re(s) > 1/2',
          a4_tag: 'ACT 04 · THE HEART OF THE PROOF',
          a4_h1: 'Squeeze a Lattice Volume.<br/>Watch the Main Term Vanish.',
          a4_p: 'Inside <code>star_inequality</code>, the prime remainder is encoded into a <strong>twisted lattice</strong> of unitary automorphic forms. Theorem C pushes the covolume <em>up</em>; Theorems A + B press it <em>down</em>. The giant <code>mainAmount</code> cancels identically in a flash.',
          a4_plaque: '<span style="color:var(--gold)">mainAmount − 3·loss</span> ≤ (V + 2δ)/d ≤ <span style="color:var(--cyan)">mainAmount − (n/d)·m·rem</span><br/>⟹ &nbsp;<strong>m · totalRemainder ≤ f · a · log⁵ b</strong>',
          a4_cite: 'Source anchor: <code>New/Reduction/MainInequality.lean#L87</code>',
          a4_cap_l: 'TWISTED LATTICE COVOLUME SQUEEZE', a4_cap_r: 'MAINAMOUNT CANCELLATION FLASH',
          a5_tag: 'ACT 05 · WHY THE EXPONENT IS -1/2',
          a5_h1: 'A Chain of m ≈ √x<br/>Theta Lifts Pierces the Barrier.',
          a5_p: 'Dividing <code>m · rem ≤ f · a · log⁵ b</code> by <code>m</code> puts <code>√x</code> straight into the denominator — yielding the exact Riemann Hypothesis exponent <code>x^(-1/2 + 6ε)</code>. Drag α below to break or hold the barrier.',
          a5_slider_lbl: 'Theta-Lift Chain Length: <strong>m = x<sup>α</sup></strong>',
          a5_cite: 'Source anchor: <code>New/Reduction/OneSidedBound.lean#L33</code> · <code>SeesawIdentity.lean</code>',
          a5_cap_l: 'UNITARY LIFT CHAIN Y₀ → Y₁ → ... → Yₘ', a5_cap_r: 'ITERATED SEESAW DUALITY',
          a6_tag: 'ACT 06 · THE THREE PILLARS',
          a6_h1: 'Three Massive Engines Powering One Inequality.',
          a6_cite: '<code>New/UpperBound</code> · <code>New/Spanning</code> · <code>New/Determinant + Congruences</code>',
          tA_title: 'Theorem A · Short Forms (47.7k LOC)',
          tA_sub: 'Iterated seesaw identity + high-order theta derivatives: archimedean bounds minus p-adic divisibility gains inject <code>−m·rem</code> into the upper bound.',
          tB_title: 'Theorem B · Enough Forms (59.2k LOC)',
          tB_sub: 'Largest proof folder: Petersson second-moment Bessel unfolding proves few Poincaré translates span ≥ (1 − 4/b²)d of target forms.',
          tC_title: 'Theorem C · Long Forms (73.8k LOC)',
          tC_sub: 'm² exchange squares decompose the determinant into Hecke L-values, with Galois reps, Selmer bounds & p-adic Hodge theory controlling denominators.',
          a7_tag: 'ACT 07 · LIVE 3D PROOF NEBULA',
          a7_h1: 'Pull One Pillar.<br/>Watch GRH Collapse in 3D.',
          a7_p: 'Every glowing star is a real Lean 4 file from <code>grh/src</code> orbiting in 3D by DAG layer. Click any bottleneck below to fire a live reverse-BFS shockwave straight into <code>Main.lean</code>.',
          chip_rows: 'UpperBound.Rows', chip_star: 'star_inequality', chip_b: 'Theorem B', chip_c: 'Theorem C', chip_base: 'Lib.Base',
          a7_cap_l: 'TRUE 3D PERSPECTIVE · 803 REAL MODULES · 1,733 EDGES', a7_cap_r: 'GOLD BOLT = SHORTEST FAILURE CHAIN TO MAIN.LEAN',
          a8_tag: 'ACT 08 · AI PROOF EVOLUTION',
          a8_h1: 'Same 5 Theorems.<br/>Compressed 4.23× Smaller.',
          a8_p: 'The repository ships two complete Lean 4 proofs of the same five theorems: readable <code>grh/</code> (477,124 lines) and <code>grh-compact/</code> (112,827 lines) — saving <strong>364,297 lines</strong> with zero <code>sorry</code>.',
          a8_plaque: '<code>grh/</code>: 803 files · <strong>477,124 LOC</strong><br/><code>grh-compact/</code>: 794 files · <strong style="color:var(--emerald)">112,827 LOC (4.23× compression)</strong>',
          a8_cap_l: 'REAL-TIME PARTICLE COMPRESSION MORPH', a8_cap_r: '364,297 LINES ELIMINATED · 5 THEOREMS INVARIANT',
          a9_tag: 'ACT 09 · THE HUMAN-REVIEW CHALLENGE',
          a9_h1: "You Don't Need to Read 477k Lines to Audit It.",
          a9_p: 'Lean checks internal logic; humans audit two boundaries: the <strong>38-line TCB</strong> and the <strong>literature citations</strong> (66 of 228 checked entries in <code>REFERENCES.md</code> have exact theorem/page pins, plus 122 unchecked files).',
          a9_cap_l: 'REFERENCES.MD AUDIT RING (228 CHECKED + 122 UNCHECKED)', a9_cap_r: '66 EXACT-PLACE CONFIRMED · 162 OPEN',
          a10_tag: 'ACT 10 · EXPLORE THE LIVING PROOF',
          a10_h1: 'Step Inside the 803-File Observatory.',
          a10_p: 'Search all 803 Lean modules & 23,132 declarations, fire custom collapse cascades, audit all 228 citations, or read the source-pinned blueprint.',
          cta_replay: '▶ Replay 60s Cinema',
          cta_mode: '🌱 Switch to Layperson Story Mode',
          cta_obs: 'Launch Deep Observatory →',
          cta_dl_mp4: '⬇ Download 1080p MP4',
          cta_dl_png: '⬇ Download 3D Poster PNG',
          cta_star: '★ Star on GitHub',
          sub0: 'Expert note: 803 Lean 4 modules, 53-layer acyclic DAG, 23,132 declarations, 0 sorry, 3 standard Lean axioms.',
          sub1: 'Expert note: 38-line TCB (Statements.lean + Main.lean = 12,556× amplification), zero Lib → New reverse imports.',
          sub2: 'Expert note: One-sided weighted prime bound R_{q₀}(x) ≤ x^(-1/2+ε) + quadratic twist d + Landau lemma clears Re(s) > 1/2.',
          sub3: 'Expert note: star_inequality squeezes twisted lattice covolume between Theorem C and Theorems A+B, cancelling mainAmount identically.',
          sub4: 'Expert note: Length m ≈ √x unitary theta-lift chain divides m·rem ≤ f·a·log⁵b by √x to yield critical exponent -1/2 + 6ε.',
          sub5: 'Expert note: Theorem A (seesaw + p-adic gains), Theorem B (Petersson 2nd moment + Bessel), Theorem C (m² exchange + Galois/Selmer/p-adic Hodge).',
          sub6: 'Expert note: Live reverse-BFS dependency collapse across all 803 modules with shortest failure path to Main.lean.',
          sub7: 'Expert note: grh/ (477,124 LOC) vs grh-compact/ (112,827 LOC) achieves 4.23× compression (-364,297 LOC) with invariant top theorems.',
          sub8: 'Expert note: Minimal human audit surface = 38-line TCB semantic check + 162 unpinned citations & 122 unchecked files in REFERENCES.md.',
          sub9: 'Expert note: Launch Deep Observatory for full declaration search, source-pinned BLUEPRINT.md, and 228-citation ledger.'
        }
      }
    };

    const params = new URLSearchParams(window.location.search);
    const paramLang = params.get('lang');
    const paramMode = params.get('mode');
    const browserZh = (navigator.language || '').toLowerCase().startsWith('zh');
    let lang = (paramLang === 'zh' || paramLang === 'en') ? paramLang : (browserZh ? 'zh' : 'en');
    let mode = (paramMode === 'expert' || paramMode === 'layperson') ? paramMode : 'layperson';

    // Helper for mode + lang aware Canvas labels
    function T(layZh, layEn, expZh, expEn) {
      if (mode === 'layperson') return lang === 'zh' ? layZh : layEn;
      return lang === 'zh' ? expZh : expEn;
    }

    // Slide Director State (declared early so applyCopy can refresh active subtitle & readouts)
    const slides = Array.from(document.querySelectorAll('.slide'));
    const ACT_COUNT = slides.length;
    const ACT_DURATIONS = [6600, 6000, 6400, 7200, 6400, 6400, 7600, 5800, 5800, 5200];
    let currentAct = 0;
    let actStartTime = performance.now();
    let cinemaPlaying = false;
    let soundOn = false, audioCtx = null;

    function updateSubtitle() {
      const dict = COPY[mode][lang];
      const text = dict['sub' + currentAct] || '';
      document.getElementById('cinema-subtitle-text').textContent = text;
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
          ? (lang === 'zh' ? '🌱 小白·切专家' : '🌱 Layperson')
          : (lang === 'zh' ? '🌱 小白直觉版 · 切专家' : '🌱 Layperson · Switch Expert');
      } else {
        modeBtn.textContent = isCompactNav
          ? (lang === 'zh' ? '🎓 专家·切小白' : '🎓 Expert')
          : (lang === 'zh' ? '🎓 数学专家版 · 切小白' : '🎓 Expert · Switch Layperson');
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

      // Sync MP4 download links to active language
      const mp4Href = lang === 'zh' ? 'media/grh-atlas-cinema-zh-1080p.mp4' : 'media/grh-atlas-cinema-1080p.mp4';
      const mp4Name = lang === 'zh' ? 'grh-atlas-cinema-zh-1080p.mp4' : 'grh-atlas-cinema-1080p.mp4';
      ['btn-top-mp4', 'btn-cta-mp4'].forEach(id => {
        const a = document.getElementById(id);
        if (a) { a.setAttribute('href', mp4Href); a.setAttribute('download', mp4Name); }
      });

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

    // Optional Ethereal Web Audio Harmonic Synth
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
      if (currentAct === 6) triggerNebulaCollapse(activeNebulaMod);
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

    // Mobile Horizontal Touch Swipe Navigation (ignores sliders, buttons, and scrollable code blocks)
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
      if (ok) {
        vEl.textContent = T(
          `✓ 高塔足够高！误差压进黄金生死线（指数 ${gamma.toFixed(3)}）→ 黎曼猜想守住`,
          `✓ Tower tall enough! Error locked below golden line (exp ${gamma.toFixed(3)}) → RH HOLDS`,
          `✓ R_q0(x) ≤ C · x^(${gamma.toFixed(3)}) — 击穿 -1/2 临界屏障 → GRH 成立`,
          `✓ R_q0(x) ≤ C · x^(${gamma.toFixed(3)}) — PIERCES -1/2 BARRIER → GRH HOLDS`
        );
      } else {
        vEl.textContent = T(
          `✗ 高塔太矮！误差超标（指数 ${gamma.toFixed(3)}）→ 防线瞬间碎裂`,
          `✗ Tower too short! Error leaks past golden line (exp ${gamma.toFixed(3)}) → SHIELD BREAKS`,
          `✗ R_q0(x) ≤ C · x^(${gamma.toFixed(3)}) — 未达 -1/2 屏障（提升链过短）`,
          `✗ R_q0(x) ≤ C · x^(${gamma.toFixed(3)}) — FAILS -1/2 BARRIER (CHAIN TOO SHORT)`
        );
      }
    }
    alphaSlider.addEventListener('input', updateAlphaUI);

    // Act 7 3D Nebula Data & Collapse State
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
      'New.UpperBound.Objects.Rows': 'A队压顶枢纽',
      'New.Reduction.MainInequality': '集装箱夹逼核心',
      'New.Spanning.SecondMoment.SpanningTheorem': 'B队砖块补给',
      'New.Determinant.Twist.LongForms': 'C队托底千斤顶',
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
          `<span style="color:var(--crimson)">⚠ 抽掉承重柱：${zhName}</span><br/>` +
          `连带震塌：<strong>${nebulaCollapse.count} / ${nodes.length} 块积木（${nebulaCollapse.pct}%）</strong> · 传导层数：<strong>${nebulaCollapse.maxW} 层</strong><br/>` +
          `<span style="color:var(--gold);font-size:11.5px;">⚡ 断裂链已直击楼顶最终结论！</span>`;
      } else if (mode === 'layperson' && lang === 'en') {
        document.getElementById('nebula-readout').innerHTML =
          `<span style="color:var(--crimson)">⚠ PULLED PILLAR: ${activeNebulaMod.split('.').pop()}</span><br/>` +
          `Blocks toppled: <strong>${nebulaCollapse.count} / ${nodes.length} (${nebulaCollapse.pct}%)</strong> · Domino hops: <strong>${nebulaCollapse.maxW}</strong><br/>` +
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

    // Act 0: Critical Line + Animated Zeta Spiral & Zero Pulses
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
        if (mode === 'expert' && idx % 2 === 0 && !compact) {
          ctx.fillStyle = 'rgba(245,196,81,0.55)';
          ctx.font = '11px ui-monospace, monospace';
          fitText(ctx, `½ + ${z.toFixed(2)}i`, cx + 16, y + 4, W - cx - 24);
        }
      });

      if (mode === 'layperson') {
        ctx.fillStyle = 'rgba(245,196,81,0.82)';
        ctx.font = compact ? '700 10.5px sans-serif' : '700 12px sans-serif';
        if (compact) {
          ctx.textAlign = 'center';
          fitText(ctx, T('◆ 黄金平衡轴（所有素数节奏精准对齐）', '◆ GOLDEN BALANCE LINE (PRIME AXIS)', '', ''), cx, 20, W - 24);
          ctx.textAlign = 'left';
        } else {
          fitText(ctx, T('◀ 黄金平衡轴（所有素数节奏必须精准对齐）', '◀ GOLDEN BALANCE LINE (PRIME RHYTHM AXIS)', '', ''), cx + 16, 26, W - cx - 28);
        }
      }
    }

    // Act 1: 12,556x Trust Pyramid Waterfall (all 803 real modules)
    function drawAct1(t) {
      const p = prepCanvas('c-act1'); if (!p) return;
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
        T('顶层 38 行合同（人类只需核对这里）', 'TOP 38-LINE CONTRACT (HUMANS AUDIT HERE)', '38 行 TCB (Statements + Main)', '38-LINE TCB (Statements + Main)'),
        W * 0.5, padT - (compact ? 18 : 24), W - 20
      );
      ctx.textAlign = 'left';
    }

    // Act 2: One-Sided Trap & Ghost Annihilation
    function drawAct2(t) {
      const p = prepCanvas('c-act2'); if (!p) return;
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
      fitText(ctx, T('禁区：幽灵清零', 'GHOST-FREE ZONE', '零点清零 Re>1/2', 'ZERO-FREE Re>1/2'), rxLine + 8, topBox + 18, rightW - 12);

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

    // Act 3: 10-Ton Shipping Container Squeeze / star_inequality
    function drawAct3(t) {
      const p = prepCanvas('c-act3'); if (!p) return;
      const { ctx, W, H } = p;
      ctx.clearRect(0, 0, W, H);
      const compact = W < 480;
      const cycle = (t * 0.34) % 1;
      const squeeze = cycle < 0.55 ? (cycle / 0.55) : (cycle < 0.8 ? 1.0 : Math.max(0, 1 - (cycle - 0.8) / 0.2));
      const ease = squeeze * squeeze * (3 - 2 * squeeze);
      const flash = (cycle >= 0.52 && cycle <= 0.72) ? Math.sin(((cycle - 0.52) / 0.20) * Math.PI) : 0;

      const bx = compact ? 14 : W * 0.12, bw = compact ? W - 28 : W * 0.76;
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
        T('▼ 压顶铁板 (A+B队)：10 吨集装箱 − 蚂蚁重量', '▼ TOP PRESS (A+B): 10-TON BOX − ANT WEIGHT', '▼ 定理 A + B（上界）：mainAmount − (n/d)·m·rem', '▼ THEOREM A + B (UPPER): mainAmount − (n/d)·m·rem'),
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
        T('▲ 托底千斤顶 (C队)：10 吨集装箱 − 少量损耗', '▲ BOTTOM JACK (C): 10-TON BOX − SMALL LOSS', '▲ 定理 C（下界）：mainAmount − 3·loss', '▲ THEOREM C (LOWER): mainAmount − 3·loss'),
        bx + 8, botY + (compact ? 18 : 24), bw - 16
      );

      // Center Box
      const midY = (topY + botY) * 0.5;
      const boxPad = compact ? 10 : 22;
      const boxH = Math.max(compact ? 38 : 46, botY - topY - 14);
      ctx.fillStyle = `rgba(129,140,248,${0.22 + flash * 0.35})`;
      ctx.strokeStyle = flash > 0.2 ? '#ffffff' : '#818cf8';
      ctx.lineWidth = 2;
      ctx.fillRect(bx + boxPad, midY - boxH * 0.5, bw - boxPad * 2, boxH);
      ctx.strokeRect(bx + boxPad, midY - boxH * 0.5, bw - boxPad * 2, boxH);

      ctx.strokeStyle = 'rgba(255,255,255,0.14)'; ctx.lineWidth = 1;
      for (let gx = 1; gx < 8; gx++) {
        const lx = bx + boxPad + gx * ((bw - boxPad * 2) / 8);
        ctx.beginPath(); ctx.moveTo(lx, midY - boxH * 0.5); ctx.lineTo(lx, midY + boxH * 0.5); ctx.stroke();
      }

      ctx.textAlign = 'center';
      ctx.fillStyle = '#ffffff';
      ctx.font = compact ? '800 12px sans-serif' : '800 15px sans-serif';
      const innerMaxW = bw - boxPad * 2 - 12;
      if (flash > 0.25) {
        ctx.fillStyle = '#fef08a';
        fitText(
          ctx,
          T('⚡ 10 吨集装箱精准抵消！蚂蚁误差上限暴露', '⚡ 10-TON BOX CANCELS! ANT LIMIT EXPOSED', '⚡ mainAmount 抵消！ ⟹ m·rem ≤ f·a·log⁵b', '⚡ mainAmount CANCELS! ⟹ m·rem ≤ f·a·log⁵b'),
          W * 0.5, midY + 4, innerMaxW
        );
        ctx.strokeStyle = `rgba(245,196,81,${flash * 0.85})`;
        ctx.lineWidth = 3;
        ctx.beginPath(); ctx.arc(W * 0.5, midY, 18 + (1 - flash) * (compact ? 85 : 140), 0, Math.PI * 2); ctx.stroke();
      } else {
        fitText(
          ctx,
          T('📦 10 吨集装箱 + 藏在里面的“素数误差蚂蚁”', '📦 10-TON CONTAINER + HIDDEN PRIME-ERROR ANT', '扭曲格余体积：(Covolume + 2·Index) / dim', 'TwistedLattice: (Covolume + 2·Index) / dim'),
          W * 0.5, midY + 4, innerMaxW
        );
      }
      ctx.textAlign = 'left';
    }

    // Act 4: Stacked Tower Amplifier / Theta-Lift Chain
    function drawAct4(t) {
      const p = prepCanvas('c-act4'); if (!p) return;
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
      fitText(ctx, T('叠罗汉主塔（分摊误差）', 'Stacked Ant Tower', '不定链 U(Y_j)', 'Indefinite Chain U(Y_j)'), xY, compact ? 24 : 34, W * 0.44);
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
          ? T(`高塔层数 x^${sliderAlpha.toFixed(2)} ⇒ 精度达标，守住生死线`, `Height x^${sliderAlpha.toFixed(2)} ⇒ GOLDEN LINE LOCKED`, `m = x^${sliderAlpha.toFixed(2)} ⇒ 临界线锁定`, `m = x^${sliderAlpha.toFixed(2)} ⇒ CRITICAL LINE LOCKED`)
          : T(`高塔层数 x^${sliderAlpha.toFixed(2)} ⇒ 塔太矮，防线碎裂！`, `Height x^${sliderAlpha.toFixed(2)} ⇒ SHIELD SHATTERED!`, `m = x^${sliderAlpha.toFixed(2)} ⇒ 屏障失守`, `m = x^${sliderAlpha.toFixed(2)} ⇒ BARRIER SHATTERED`),
        W * 0.5, H - (compact ? 42 : 22), W - 20
      );
      ctx.textAlign = 'left';
    }

    // Act 5: Three Crews / Three Titans Mini Canvases
    function drawAct5(t) {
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
          const h = 28 + ((Math.sin(t * 2.5 + idx) + 1) * 0.5) * (H * 0.42);
          ctx.fillStyle = 'rgba(56,189,248,0.72)';
          ctx.fillRect(x - 4, H - 14 - h, 8, h);
        });
      }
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
        ctx.fillStyle = '#6ee7b7'; ctx.font = W < 360 ? '700 11px sans-serif' : '700 12px sans-serif'; ctx.textAlign = 'center';
        fitText(ctx, T('覆盖率 ≥ 99.9%（绝不漏风）', 'COVERAGE ≥ 99.9%', 'SPAN ≥ (1 − 4/b²)·dim', 'SPAN ≥ (1 − 4/b²)·dim'), cx, cy + 4, W - 20);
        ctx.textAlign = 'left';
      }
      const pC = prepCanvas('c-act5c');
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

    // Act 7: 4.23x Compression Morph
    function drawAct7(t) {
      const p = prepCanvas('c-act7'); if (!p) return;
      const { ctx, W, H } = p;
      ctx.clearRect(0, 0, W, H);
      const compact = W < 480;
      const morph = (Math.sin(t * 1.15 - 1.2) + 1) * 0.5;
      const ease = morph * morph * (3 - 2 * morph);
      const curLines = Math.round(editions.grh.total_lines - ease * editions.lines_saved);
      const x0 = compact ? 16 : W * 0.12;
      const barMaxW = W - x0 * 2;
      const barH = compact ? 34 : 48;

      ctx.fillStyle = 'rgba(56,189,248,0.14)';
      ctx.strokeStyle = 'rgba(56,189,248,0.4)';
      ctx.fillRect(x0, H * 0.28, barMaxW, barH);
      ctx.strokeRect(x0, H * 0.28, barMaxW, barH);
      ctx.fillStyle = '#bae6fd'; ctx.font = compact ? '700 11px sans-serif' : '700 13px sans-serif';
      fitText(
        ctx,
        T(`详细原版（长篇小说）：${editions.grh.total_lines.toLocaleString()} 行`, `Readable Edition: ${editions.grh.total_lines.toLocaleString()} lines`, `grh/ (可读版): ${editions.grh.total_lines.toLocaleString()} LOC`, `grh/ (Readable): ${editions.grh.total_lines.toLocaleString()} LOC`),
        x0 + 4, H * 0.28 - 8, barMaxW - 8
      );

      const curW = barMaxW * (1 - ease * (1 - 1 / editions.compression_ratio));
      const g = ctx.createLinearGradient(x0, 0, x0 + curW, 0);
      g.addColorStop(0, '#38bdf8'); g.addColorStop(1, '#f5c451');
      ctx.fillStyle = g;
      ctx.fillRect(x0, H * 0.54, curW, barH);

      ctx.fillStyle = '#fef08a'; ctx.font = compact ? '800 12px sans-serif' : '800 14.5px sans-serif';
      fitText(
        ctx,
        T(`正在瘦身：${curLines.toLocaleString()} 行（压缩 ${(editions.grh.total_lines / curLines).toFixed(2)} 倍）`, `Shrinking: ${curLines.toLocaleString()} lines (${(editions.grh.total_lines / curLines).toFixed(2)}×)`, `当前版本: ${curLines.toLocaleString()} LOC (${(editions.grh.total_lines / curLines).toFixed(2)}×)`, `Active Edition: ${curLines.toLocaleString()} LOC (${(editions.grh.total_lines / curLines).toFixed(2)}×)`),
        x0, H * 0.54 - 9, barMaxW
      );

      for (let k = 0; k < 5; k++) {
        const sx = W * (0.30 + k * 0.10), sy = H * 0.12;
        ctx.fillStyle = '#f5c451';
        ctx.beginPath(); ctx.arc(sx, sy, (compact ? 4 : 5.5) + Math.sin(t * 3 + k) * 1.2, 0, Math.PI * 2); ctx.fill();
      }
      ctx.textAlign = 'center'; ctx.fillStyle = '#34d399'; ctx.font = compact ? '700 11px sans-serif' : '700 12.5px sans-serif';
      fitText(
        ctx,
        T('5 大核心结论完全不变 · 0 处逻辑漏洞', '5 HEADLINE THEOREMS UNCHANGED · 0 LOGIC GAPS', '5 大顶层定理不变 · 0 SORRY · 相同 3 公理', '5 INVARIANT THEOREMS · 0 SORRY · SAME 3 AXIOMS'),
        W * 0.5, compact ? H - 44 : H * 0.82, W - 24
      );
      ctx.textAlign = 'left';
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

    // Expose deterministic control API for keyboard, embeds, and 1080p MP4 video renderer
    window.GRH_KEYNOTE = {
      count: ACT_COUNT,
      goTo,
      setLang: applyLang,
      setMode: applyMode,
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
