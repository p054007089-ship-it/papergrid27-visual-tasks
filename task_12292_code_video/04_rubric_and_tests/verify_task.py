#!/usr/bin/env python3
"""Automated verification harness for KEPLER K1 code-generated product launch film."""
import hashlib
import json
import pathlib
import re
import subprocess
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
import io

BASE = pathlib.Path(__file__).resolve().parent.parent
HTML = BASE / "03_reference_solution" / "index.html"
MP4 = BASE / "03_reference_solution" / "renders" / "kepler_k1_launch_1080p.mp4"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def img_diff_mean(b1: bytes, b2: bytes) -> float:
    a1 = np.array(Image.open(io.BytesIO(b1)).convert("RGB"), dtype=np.float32)
    a2 = np.array(Image.open(io.BytesIO(b2)).convert("RGB"), dtype=np.float32)
    return float(np.mean(np.abs(a1 - a2)))


def main() -> None:
    report = {"checks": {}, "passed": 0, "total": 0}
    console_errors = []

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME, headless=True)
        # Check clean mode
        page = browser.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
        page.on("pageerror", lambda e: console_errors.append(str(e)))
        page.on("console", lambda m: console_errors.append(m.text) if m.type == "error" else None)
        page.goto(HTML.as_uri() + "?clean=1", wait_until="load")

        hud_hidden = page.evaluate("getComputedStyle(document.getElementById('hud')).display === 'none'")
        report["checks"]["F4_clean_mode_hides_hud"] = bool(hud_hidden)

        # Determinism check at t=7.8s (exploded state)
        page.evaluate("window.renderAtTime(7.8)")
        shot_a = page.locator("#film").screenshot(type="png")
        page.evaluate("window.renderAtTime(1.2)")
        page.evaluate("window.renderAtTime(7.8)")
        shot_b = page.locator("#film").screenshot(type="png")
        report["checks"]["F2_deterministic_pixel_exact"] = (hashlib.sha256(shot_a).hexdigest() == hashlib.sha256(shot_b).hexdigest())

        # Scene keyframe motion diffs
        ts = [1.5, 4.5, 8.0, 11.2, 14.3, 17.1]
        shots = []
        for t in ts:
            page.evaluate(f"window.renderAtTime({t})")
            shots.append(page.locator("#film").screenshot(type="png"))
        diffs = [round(img_diff_mean(shots[i], shots[i+1]), 2) for i in range(len(shots)-1)]
        report["scene_diffs"] = diffs
        report["checks"]["M4_scene_motion_energy_gt_3"] = all(d > 3.0 for d in diffs)

        # Interactive mode HUD check
        page2 = browser.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1)
        page2.goto(HTML.as_uri(), wait_until="load")
        hud_vis = page2.evaluate("getComputedStyle(document.getElementById('hud')).display !== 'none' && document.querySelectorAll('.scene-chip').length === 6")
        report["checks"]["F3_interactive_controls_present"] = bool(hud_vis)
        browser.close()

    report["checks"]["F1_zero_console_errors"] = (len(console_errors) == 0)
    report["console_errors"] = console_errors

    # Video quantitative verification via ffprobe / ffmpeg
    if MP4.exists():
        probe = json.loads(subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(MP4)],
            text=True,
        ))
        vs = next(s for s in probe["streams"] if s["codec_type"] == "video")
        aus = next(s for s in probe["streams"] if s["codec_type"] == "audio")
        dur = float(probe["format"]["duration"])
        w, h = int(vs["width"]), int(vs["height"])
        num, den = map(int, vs["r_frame_rate"].split("/"))
        fps = num / den
        report["video_stats"] = {
            "width": w, "height": h, "fps": fps, "duration": round(dur, 3),
            "vcodec": vs["codec_name"], "pix_fmt": vs["pix_fmt"],
            "acodec": aus["codec_name"], "size_kb": round(MP4.stat().st_size / 1024, 1),
        }
        report["checks"]["Q1_res_1920x1080_30fps"] = (w == 1920 and h == 1080 and abs(fps - 30.0) < 0.01)
        report["checks"]["Q2_duration_18s_h264_yuv420p"] = (abs(dur - 18.0) <= 0.15 and vs["codec_name"] == "h264" and vs["pix_fmt"] == "yuv420p")

        ln = subprocess.run(["ffmpeg", "-i", str(MP4), "-af", "loudnorm=I=-14:TP=-1.0:LRA=7:print_format=json", "-f", "null", "-"], capture_output=True, text=True)
        m = re.search(r"\{[^{}]*input_i[^{}]*\}", ln.stderr, re.S)
        lstats = json.loads(m.group(0))
        lufs = float(lstats["input_i"])
        tp = float(lstats["input_tp"])
        report["audio_stats"] = {"lufs": lufs, "true_peak_db": tp}
        report["checks"]["Q3_loudness_minus14_tp_safe"] = (-15.5 <= lufs <= -12.5 and tp <= -0.9)

        bd = subprocess.run(["ffmpeg", "-i", str(MP4), "-vf", "blackdetect=d=0.1:pix_th=0.05", "-af", "silencedetect=n=-50dB:d=3.0", "-f", "null", "-"], capture_output=True, text=True)
        has_black = "black_start" in bd.stderr
        has_silence = "silence_start" in bd.stderr
        report["checks"]["Q4_zero_black_zero_long_silence"] = (not has_black and not has_silence)

    report["total"] = len(report["checks"])
    report["passed"] = sum(1 for v in report["checks"].values() if v)
    out = BASE / "04_rubric_and_tests" / "verification_report.json"
    out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    if report["passed"] != report["total"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
