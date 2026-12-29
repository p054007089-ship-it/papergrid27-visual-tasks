#!/usr/bin/env python3
"""Flagship v2.0 deterministic 480-frame 1920x1080 30fps renderer & verifier for AURA NO. 04."""
import hashlib
import io
import json
import pathlib
import re
import subprocess
import time
from PIL import Image, ImageChops, ImageDraw, ImageStat
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
HTML = ROOT / "03_reference_solution" / "index.html"
WAV  = ROOT / "02_input_assets" / "aura_track.wav"
OUT_DIR = ROOT / "03_reference_solution" / "renders_v2"
OUT_DIR.mkdir(parents=True, exist_ok=True)
MP4     = OUT_DIR / "aura_no04_3d_16s_1080p.mp4"
RAW_MP4 = OUT_DIR / "_tmp_video_only_1080p.mp4"
SHEET   = OUT_DIR / "contact_sheet_v2_3x2.png"
OBS_PNG = OUT_DIR / "obsidian_mode_v2.png"
REPORT  = ROOT / "04_rubric_and_tests" / "verification_report_v2.json"

W, H, FPS, DUR = 1920, 1080, 30, 16.0
TOTAL_FRAMES = int(FPS * DUR)  # 480
SHEET_TIMES = [0.6, 3.6, 6.53, 7.6, 11.4, 15.6]
SHEET_LABELS = [
    "01  0.6s  Opening Left Reveal",
    "02  3.6s  Hero 3/4 Lock",
    "03  6.53s Peak Groove & FFT",
    "04  7.6s  Safe Platter Sweep",
    "05  11.4s KT88 & VU Macro",
    "06  15.6s Resolve Lockoff",
]

def run(cmd):
    return subprocess.run(cmd, check=True, text=True, capture_output=True)

def mean_abs_diff(a, b):
    diff = ImageChops.difference(a.convert("RGB"), b.convert("RGB"))
    return round(sum(ImageStat.Stat(diff).mean) / 3.0, 3)

def main():
    t0 = time.time()
    errs = []
    sheet_imgs = {}

    ffmpeg_pipe = subprocess.Popen(
        [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-f", "image2pipe", "-vcodec", "png", "-framerate", str(FPS), "-i", "-",
            "-c:v", "libx264", "-preset", "medium", "-crf", "18",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart",
            str(RAW_MP4),
        ],
        stdin=subprocess.PIPE,
    )

    with sync_playwright() as p:
        b = p.chromium.launch(
            executable_path="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
            headless=True,
            args=["--use-gl=angle", "--use-angle=metal", "--enable-webgl", "--ignore-gpu-blocklist"],
        )
        page = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        page.on("pageerror", lambda e: errs.append(f"PAGEERR: {e}"))
        page.on("console", lambda m: errs.append(f"CONSOLE[{m.type}]: {m.text}") if m.type == "error" else None)
        page.goto(f"{HTML.as_uri()}?clean=1&cine=1&t=0", wait_until="load")

        # 1) Determinism check at t=6.53
        page.evaluate("window.renderAtTime(6.53)")
        b1 = page.screenshot(type="png")
        page.evaluate("window.renderAtTime(2.0)")
        page.evaluate("window.renderAtTime(6.53)")
        b2 = page.screenshot(type="png")
        det_hashes = [hashlib.sha256(b1).hexdigest()[:16], hashlib.sha256(b2).hexdigest()[:16]]
        det_exact = (det_hashes[0] == det_hashes[1])

        # 2) Cohesive Obsidian Chrome 1080p still (verify synced subtitle too!)
        page.evaluate("window.setAuraView({palette: 1, yaw: 0.24, pitch: 0.41, dist: 8.85, target: [0.04, 0.86, -0.04]}); window.renderAtTime(6.53);")
        obs_sub = page.locator(".hud-sub").inner_text()
        page.screenshot(path=str(OBS_PNG), type="png")
        page.evaluate("window.setAuraView({palette: 0}); window.setAuraCine(true);")

        # 3) Stream all 480 1080p frames directly into H.264 encoder
        sheet_idx = {round(ts * FPS): ts for ts in SHEET_TIMES}
        for i in range(TOTAL_FRAMES):
            sec = i / FPS
            page.evaluate(f"window.renderAtTime({sec:.6f})")
            png_bytes = page.screenshot(type="png")
            ffmpeg_pipe.stdin.write(png_bytes)
            if i in sheet_idx:
                sheet_imgs[sheet_idx[i]] = Image.open(io.BytesIO(png_bytes)).copy()
            if (i + 1) % 60 == 0:
                print(f"Rendered {i+1}/{TOTAL_FRAMES} 1080p frames ({time.time()-t0:.1f}s)", flush=True)
        b.close()

    ffmpeg_pipe.stdin.close()
    if ffmpeg_pipe.wait() != 0:
        raise RuntimeError("ffmpeg encode failed")

    # 4) Mux original 48kHz stereo WAV normalized to -14.5 LUFS, TP <= -2.5 dBTP
    run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", str(RAW_MP4), "-i", str(WAV),
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "copy",
        "-af", "loudnorm=I=-14.5:TP=-2.8:LRA=9.0,aresample=48000,alimiter=limit=0.71:level=false",
        "-ar", "48000", "-ac", "2", "-c:a", "aac", "-b:a", "192k",
        "-shortest", "-movflags", "+faststart",
        str(MP4),
    ])
    RAW_MP4.unlink(missing_ok=True)

    # 5) Pure-ASCII contact sheet header with dedicated 26px label band ABOVE each frame (zero overlap on wordmark!)
    tw, th, pad, bar_h = 640, 360, 12, 26
    canvas = Image.new("RGB", (tw * 3 + pad * 4, (th + bar_h) * 2 + pad * 3 + 52), (14, 12, 11))
    draw = ImageDraw.Draw(canvas)
    for idx, ts in enumerate(SHEET_TIMES):
        r, c = divmod(idx, 3)
        x = pad + c * (tw + pad)
        y = 44 + pad + r * (th + bar_h + pad)
        draw.rectangle([x, y, x + tw, y + bar_h - 1], fill=(24, 20, 17))
        draw.text((x + 10, y + 7), SHEET_LABELS[idx], fill=(238, 206, 148))
        canvas.paste(sheet_imgs[ts].resize((tw, th), Image.Resampling.LANCZOS), (x, y + bar_h))
    draw.text((pad, 15), "AURA NO. 04 v2.1  |  16.0s 1080p30 Flagship Master  |  3x2 Contact Sheet (Walnut Amber)", fill=(242, 232, 214))
    canvas.save(SHEET)

    # 6) Probe & verify
    probe = json.loads(run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(MP4)]).stdout)
    vs = next(s for s in probe["streams"] if s["codec_type"] == "video")
    as_ = next(s for s in probe["streams"] if s["codec_type"] == "audio")
    ebur = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(MP4), "-af", "ebur128=peak=true", "-f", "null", "-"], text=True, capture_output=True).stderr
    lufs = float(re.findall(r"I:\s*([-\d.]+)\s*LUFS", ebur)[-1])
    tp   = float(re.findall(r"Peak:\s*([-\d.]+)\s*dBFS", ebur)[-1])
    lra  = float(re.findall(r"LRA:\s*([-\d.]+)\s*LU", ebur)[-1])
    blk = len(re.findall(r"black_start:", subprocess.run(["ffmpeg", "-hide_banner", "-i", str(MP4), "-vf", "blackdetect=d=0.1:pix_th=0.05", "-f", "null", "-"], text=True, capture_output=True).stderr))
    sil = len(re.findall(r"silence_start:", subprocess.run(["ffmpeg", "-hide_banner", "-i", str(MP4), "-af", "silencedetect=noise=-45dB:d=0.5", "-f", "null", "-"], text=True, capture_output=True).stderr))
    diffs = [mean_abs_diff(sheet_imgs[SHEET_TIMES[i]], sheet_imgs[SHEET_TIMES[i+1]]) for i in range(len(SHEET_TIMES)-1)]

    report = {
        "file": MP4.name,
        "size_mb": round(MP4.stat().st_size / (1024 * 1024), 2),
        "duration_s": round(float(probe["format"]["duration"]), 3),
        "width": vs["width"],
        "height": vs["height"],
        "video_codec": vs["codec_name"],
        "pix_fmt": vs["pix_fmt"],
        "fps": vs["r_frame_rate"],
        "audio_codec": as_["codec_name"],
        "sample_rate": int(as_["sample_rate"]),
        "channels": as_["channels"],
        "integrated_lufs": lufs,
        "true_peak_dbtp": tp,
        "lra_lu": lra,
        "black_segments": blk,
        "silence_segments_gt_0_5s": sil,
        "determinism_hashes": det_hashes,
        "determinism_exact": det_exact,
        "obsidian_subtitle": obs_sub,
        "inter_act_mean_diffs": diffs,
        "console_errors": len(errs),
        "render_elapsed_s": round(time.time() - t0, 1),
        "checks_passed": (
            len(errs) == 0 and det_exact and blk == 0 and sil == 0
            and abs(float(probe["format"]["duration"]) - 16.0) < 0.1
            and vs["width"] == 1920 and vs["height"] == 1080
            and int(as_["sample_rate"]) == 48000 and tp <= -2.5
            and "Ebonized Ash" in obs_sub
            and all(d > 3.0 for d in diffs)
        ),
    }
    REPORT.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
