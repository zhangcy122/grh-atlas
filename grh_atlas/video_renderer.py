"""1080p MP4 Cinematic Video Renderer for GRH Atlas Keynote.

Drives Chromium (Playwright) through all 10 Acts of `docs/index.html` at 1920x1080,
synthesizes a subtle ethereal ambient stereo soundtrack in pure Python, and muxes
an H.264 MP4 (`yuv420p`, `+faststart`) via local `ffmpeg`.
"""

from __future__ import annotations

import asyncio
import math
import shutil
import struct
import subprocess
import tempfile
import wave
from pathlib import Path
from typing import Any


def synthesize_ambient_wav(wav_path: Path, duration_sec: float, sample_rate: int = 44100) -> None:
    """Generate a subtle, warm ethereal celestial stereo pad WAV using pure Python stdlib."""
    n_samples = int(duration_sec * sample_rate)
    # Slow evolving pentatonic/ambient chord progression across the 10 Acts
    chords = [
        (110.0, 164.81, 220.0, 329.63),
        (123.47, 185.00, 246.94, 369.99),
        (130.81, 196.00, 261.63, 392.00),
        (146.83, 220.00, 293.66, 440.00),
        (110.0, 164.81, 261.63, 329.63),
    ]
    seg_len = max(1.0, duration_sec / len(chords))
    frames = bytearray()

    for i in range(n_samples):
        t = i / sample_rate
        seg_idx = min(len(chords) - 1, int(t / seg_len))
        freqs = chords[seg_idx]
        # Smooth fade-in and fade-out envelope
        env = min(1.0, t / 1.5) * min(1.0, max(0.0, (duration_sec - t) / 2.0))
        swell = 0.65 + 0.35 * math.sin(2.0 * math.pi * t / 6.0)
        left = 0.0
        right = 0.0
        for k, f in enumerate(freqs):
            w = 0.22 / (k + 1)
            left += w * math.sin(2.0 * math.pi * f * t + k * 0.4)
            right += w * math.sin(2.0 * math.pi * (f * 1.003) * t + k * 0.7)
        # Subtle pulse chime at scene boundaries (every ~4.5s)
        local_t = t % 4.5
        if local_t < 0.9:
            chime_env = math.exp(-local_t * 4.5) * 0.14
            chime = chime_env * math.sin(2.0 * math.pi * freqs[-1] * 2.0 * local_t)
            left += chime
            right += chime

        l_val = max(-1.0, min(1.0, left * env * swell * 0.75))
        r_val = max(-1.0, min(1.0, right * env * swell * 0.75))
        frames.extend(struct.pack("<hh", int(l_val * 32767), int(r_val * 32767)))

    with wave.open(str(wav_path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(bytes(frames))


async def _capture_frames_async(
    html_path: Path,
    frames_dir: Path,
    width: int = 1920,
    height: int = 1080,
    fps: int = 15,
    sec_per_act: float = 4.5,
    lang: str = "en",
    mode: str = "layperson",
    cdp_url: str | None = "http://127.0.0.1:9222",
) -> int:
    from playwright.async_api import async_playwright

    p = await async_playwright().start()
    browser = None
    launched = False
    try:
        if cdp_url:
            try:
                browser = await p.chromium.connect_over_cdp(cdp_url)
            except Exception:
                browser = None
        if browser is None:
            browser = await p.chromium.launch(headless=True)
            launched = True

        context = browser.contexts[0] if browser.contexts else await browser.new_context(
            viewport={"width": width, "height": height}
        )
        page = await context.new_page()
        await page.set_viewport_size({"width": width, "height": height})
        await page.goto(html_path.resolve().as_uri(), wait_until="domcontentloaded", timeout=20000)
        await page.wait_for_timeout(1200)
        await page.evaluate(f"window.GRH_KEYNOTE && window.GRH_KEYNOTE.setMode('{mode}')")
        await page.evaluate(f"window.GRH_KEYNOTE && window.GRH_KEYNOTE.setLang('{lang}')")
        await page.wait_for_timeout(200)

        # Hide hover cursor clutter / keep topbar sleek for cinema export
        act_count = await page.evaluate("window.GRH_KEYNOTE ? window.GRH_KEYNOTE.count : 10")
        frames_per_act = max(12, int(round(fps * sec_per_act)))
        frame_idx = 0

        for act in range(act_count):
            await page.evaluate(f"window.GRH_KEYNOTE.goTo({act})")
            if act == 1:
                await page.evaluate("window.GRH_KEYNOTE.setPrimeRange && window.GRH_KEYNOTE.setPrimeRange(1)")
            elif act == 4:
                await page.evaluate("window.GRH_KEYNOTE.setCancelState && window.GRH_KEYNOTE.setCancelState(false)")
            await page.wait_for_timeout(280)
            for f in range(frames_per_act):
                # Mid-act interactive highlights across the documentary arc
                if act == 1 and f == frames_per_act // 2:
                    await page.evaluate("window.GRH_KEYNOTE.setPrimeRange && window.GRH_KEYNOTE.setPrimeRange(5)")
                elif act == 4 and f == frames_per_act // 2:
                    await page.evaluate("window.GRH_KEYNOTE.setCancelState && window.GRH_KEYNOTE.setCancelState(true)")
                elif act == 7 and f == frames_per_act // 2:
                    await page.evaluate("window.GRH_KEYNOTE.triggerCollapse('New.Spanning.SecondMoment.SpanningTheorem')")
                out_f = frames_dir / f"frame_{frame_idx:05d}.jpg"
                await page.screenshot(path=str(out_f), type="jpeg", quality=92, full_page=False)
                frame_idx += 1
                await page.wait_for_timeout(max(20, int(1000 / fps) - 25))

        await page.close()
        return frame_idx
    finally:
        if launched and browser is not None:
            await browser.close()
        await p.stop()


def render_keynote_video(
    html_path: Path,
    output_mp4: Path,
    width: int = 1920,
    height: int = 1080,
    fps: int = 15,
    sec_per_act: float = 4.5,
    lang: str = "en",
    mode: str = "layperson",
    cdp_url: str | None = "http://127.0.0.1:9222",
) -> dict[str, Any]:
    """Render all 10 Acts of `docs/index.html` into a 1080p H.264 MP4 with ambient audio."""
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("ffmpeg binary not found in PATH")
    html_path = Path(html_path).resolve()
    if not html_path.is_file():
        raise FileNotFoundError(f"Keynote HTML not found: {html_path}")

    output_mp4 = Path(output_mp4).resolve()
    output_mp4.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="grh_atlas_vid_") as tmp:
        tmp_dir = Path(tmp)
        frames_dir = tmp_dir / "frames"
        frames_dir.mkdir()
        wav_path = tmp_dir / "soundtrack.wav"

        total_frames = asyncio.run(
            _capture_frames_async(
                html_path=html_path,
                frames_dir=frames_dir,
                width=width,
                height=height,
                fps=fps,
                sec_per_act=sec_per_act,
                lang=lang,
                mode=mode,
                cdp_url=cdp_url,
            )
        )
        duration = total_frames / float(fps)
        synthesize_ambient_wav(wav_path, duration_sec=duration)

        cmd = [
            ffmpeg,
            "-y",
            "-framerate",
            str(fps),
            "-i",
            str(frames_dir / "frame_%05d.jpg"),
            "-i",
            str(wav_path),
            "-c:v",
            "libx264",
            "-r",
            "30",
            "-pix_fmt",
            "yuv420p",
            "-crf",
            "20",
            "-preset",
            "medium",
            "-c:a",
            "aac",
            "-b:a",
            "160k",
            "-movflags",
            "+faststart",
            "-shortest",
            str(output_mp4),
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
        if proc.returncode != 0:
            raise RuntimeError(f"ffmpeg failed ({proc.returncode}): {proc.stderr[-600:]}")

    return {
        "output_mp4": str(output_mp4),
        "bytes": output_mp4.stat().st_size,
        "frames": total_frames,
        "duration_sec": round(duration, 2),
        "resolution": f"{width}x{height}",
        "lang": lang,
        "mode": mode,
    }
