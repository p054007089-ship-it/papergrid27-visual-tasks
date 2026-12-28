#!/usr/bin/env python3
"""Deterministic headless-Chrome + procedural foley MP4 exporter for KEPLER K1."""
import math
import pathlib
import random
import struct
import subprocess
import sys
import wave
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent
HTML_URL = (ROOT / "index.html").as_uri() + "?clean=1"
OUT_DIR = ROOT / "renders"
OUT_DIR.mkdir(exist_ok=True)
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

W, H, FPS, DURATION = 1920, 1080, 30, 18.0
FRAMES = int(FPS * DURATION)
SR = 48000


def synthesize_foley(wav_path: pathlib.Path) -> None:
    """Synthesize frame-accurate stereo mechanical detent ticks, air sweeps, and brass chime."""
    random.seed(42)
    n = int(SR * DURATION)
    left = [0.0] * n
    right = [0.0] * n

    def add_tone(start_s, dur_s, fn, amp=0.2, pan=0.0):
        i0 = max(0, int(start_s * SR))
        i1 = min(n, int((start_s + dur_s) * SR))
        gL = amp * math.sqrt(0.5 * (1.0 - pan))
        gR = amp * math.sqrt(0.5 * (1.0 + pan))
        for i in range(i0, i1):
            dt = (i - i0) / SR
            val = fn(dt, dur_s)
            left[i] += val * gL
            right[i] += val * gR

    # 1. Subtle continuous warm studio ambient harmonic bed (-32 dB) across full 18s
    add_tone(0.0, DURATION, lambda t, d: (math.sin(2 * math.pi * 110.0 * t) * 0.5 + math.sin(2 * math.pi * 164.81 * t) * 0.35 + math.sin(2 * math.pi * 220.0 * t) * 0.15) * (0.72 + 0.28 * math.sin(2 * math.pi * 0.22 * t)) * min(1.0, t / 0.4) * min(1.0, (d - t) / 0.6), amp=0.045)

    # 2. 12 crisp brass detent clicks synced exactly to Scene 2 (2.8 - 5.8s)
    for k in range(12):
        tk = 2.8 + (k / 12.0) * 3.0
        pan = -0.25 + 0.5 * (k / 11.0)
        def click_fn(t, d, pitch=1480 + (k % 3) * 70):
            env = math.exp(-t * 95.0)
            body = math.sin(2 * math.pi * (pitch * math.exp(-t * 18.0)) * t)
            tick = math.sin(2 * math.pi * 3200 * t) * math.exp(-t * 280.0) * 0.55
            return (body + tick) * env
        add_tone(tk, 0.06, click_fn, amp=0.38, pan=pan)

    # 3. Airy precision sweep during exploded view opening (6.0 - 7.6s)
    add_tone(6.0, 1.7, lambda t, d: (random.uniform(-1, 1) * 0.14 + math.sin(2 * math.pi * (180 + 220 * t / d) * t) * 0.45) * math.sin(math.pi * t / d) ** 2, amp=0.14)

    # 4. Subtle callout tick blips (7.0 - 7.7s)
    for idx in range(5):
        add_tone(6.95 + idx * 0.14, 0.05, lambda t, d: math.sin(2 * math.pi * 2200 * t) * math.exp(-t * 90.0), amp=0.09, pan=0.35)

    # 5. Magnetic reassembly thud + latch (11.2 - 11.55s)
    add_tone(11.25, 0.35, lambda t, d: (math.sin(2 * math.pi * (95 * math.exp(-t * 9.0) + 46) * t) * 0.9 + math.sin(2 * math.pi * 1120 * t) * math.exp(-t * 110.0) * 0.4) * math.exp(-t * 12.0), amp=0.45)

    # 6. Specs strip 3 subtle ticks (13.2, 13.36, 13.52s)
    for idx in range(3):
        add_tone(13.2 + idx * 0.16, 0.07, lambda t, d, f=660 + idx * 110: math.sin(2 * math.pi * f * t) * math.exp(-t * 48.0), amp=0.14, pan=-0.15 + idx * 0.25)

    # 7. Warm brass/bell harmonic lockup chord (16.0 - 18.0s)
    for freq, a in [(220.0, 0.11), (329.63, 0.09), (440.0, 0.08), (659.25, 0.05)]:
        add_tone(16.0, 2.0, lambda t, d, f=freq: math.sin(2 * math.pi * f * t) * math.exp(-t * 1.9) * min(1.0, t / 0.03), amp=a)

    # Soft limiter & write 16-bit PCM WAV
    buf = bytearray()
    for i in range(n):
        l = max(-0.98, min(0.98, left[i]))
        r = max(-0.98, min(0.98, right[i]))
        buf.extend(struct.pack("<hh", int(l * 32767), int(r * 32767)))

    with wave.open(str(wav_path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(bytes(buf))


def main() -> None:
    wav_path = OUT_DIR / "kepler_k1_foley.wav"
    raw_mp4 = OUT_DIR / "kepler_k1_raw.mp4"
    final_mp4 = OUT_DIR / "kepler_k1_launch_1080p.mp4"
    sheet_png = OUT_DIR / "contact_sheet_3x2.png"

    print("1/4 Synthesizing frame-accurate stereo foley...")
    synthesize_foley(wav_path)

    print(f"2/4 Capturing {FRAMES} deterministic frames via headless Chrome...")
    ff = subprocess.Popen(
        [
            "ffmpeg", "-y", "-loglevel", "error",
            "-f", "image2pipe", "-vcodec", "png", "-r", str(FPS), "-i", "-",
            "-i", str(wav_path),
            "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
            str(raw_mp4),
        ],
        stdin=subprocess.PIPE,
    )

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME, headless=True)
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        page.goto(HTML_URL, wait_until="load")
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        canvas = page.locator("#film")

        for f in range(FRAMES):
            t = f / FPS
            page.evaluate(f"window.renderAtTime({t:.6f})")
            png_bytes = canvas.screenshot(type="png")
            ff.stdin.write(png_bytes)
            if f % 90 == 0 or f == FRAMES - 1:
                print(f"   frame {f+1}/{FRAMES} (t={t:.2f}s)")
        browser.close()

    ff.stdin.close()
    if ff.wait() != 0:
        raise RuntimeError("FFmpeg encoding failed")
    if errors:
        raise RuntimeError(f"Browser errors detected: {errors}")

    print("3/4 Two-pass loudnorm to -14 LUFS...")
    p1 = subprocess.run(
        ["ffmpeg", "-i", str(raw_mp4), "-af", "loudnorm=I=-14:TP=-1.0:LRA=7:print_format=json", "-f", "null", "-"],
        capture_output=True, text=True, check=True,
    )
    import json, re
    m = re.search(r"\{[^{}]*input_i[^{}]*\}", p1.stderr, re.S)
    stats = json.loads(m.group(0))
    af = (
        f"loudnorm=I=-14:TP=-1.0:LRA=7:measured_I={stats['input_i']}"
        f":measured_TP={stats['input_tp']}:measured_LRA={stats['input_lra']}"
        f":measured_thresh={stats['input_thresh']}:offset={stats['target_offset']}:linear=true"
    )
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw_mp4), "-c:v", "copy", "-af", af, "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(final_mp4)],
        check=True,
    )
    raw_mp4.unlink(missing_ok=True)

    print("4/4 Building 3x2 scene contact sheet...")
    subprocess.run(
        [
            "ffmpeg", "-y", "-loglevel", "error", "-i", str(final_mp4),
            "-vf", "select='eq(n\\,45)+eq(n\\,135)+eq(n\\,240)+eq(n\\,335)+eq(n\\,430)+eq(n\\,515)',scale=640:360,tile=3x2:margin=8:padding=6:color=0x1C1A17",
            "-frames:v", "1", str(sheet_png),
        ],
        check=True,
    )
    print(f"DONE -> {final_mp4} ({final_mp4.stat().st_size / 1024:.1f} KB)")
    print(f"SHEET -> {sheet_png}")


if __name__ == "__main__":
    main()
