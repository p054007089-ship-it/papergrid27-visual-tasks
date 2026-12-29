#!/usr/bin/env python3
"""Deterministic 480-frame WebGL2 -> 720p30 H.264/AAC renderer & verifier for AURA NO. 04."""
import hashlib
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
OUT_DIR = ROOT / "03_reference_solution" / "renders"
OUT_DIR.mkdir(parents=True, exist_ok=True)
MP4  = OUT_DIR / "aura_no04_3d_16s_720p.mp4"
RAW_MP4 = OUT_DIR / "_tmp_video_only.mp4"
SHEET = OUT_DIR / "contact_sheet_3d_3x2.png"
OBS_PNG = OUT_DIR / "obsidian_mode_check.png"
REPORT = ROOT / "04_rubric_and_tests" / "verification_report_3d.json"

W, H, FPS, DUR = 1280, 720, 30, 16.0
TOTAL_FRAMES = int(FPS * DUR)  # 480
SHEET_TIMES = [0.8, 3.6, 6.53, 8.8, 11.8, 15.2]
SHEET_LABELS = [
    "01  0.8s  Opening Drift",
    "02  3.6s  Hero Reveal",
    "03  6.53s Approved Lookdev",
    "04  8.8s  Platter & Tonearm",
    "05  11.8s Tubes & VU Bridge",
    "06  15.2s Resolve Lockoff",
]

def run(cmd, capture=True):
    return subprocess.run(cmd, check=True, text=True, capture_output=capture)

def mean_abs_diff(img_a, img_b):
    diff = ImageChops.difference(img_a.convert("RGB"), img_b.convert("RGB"))
    stat = ImageStat.Stat(diff)
    return round(sum(stat.mean) / 3.0, 3)

def main():
    t0 = time.time()
    errs = []
    sheet_imgs = {}

    ffmpeg_pipe = subprocess.Popen(
        [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-f", "image2pipe", "-vcodec", "png", "-framerate", str(FPS), "-i", "-",
            "-c:v", "libx264", "-preset", "medium", "-crf", "17",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart",
            str(RAW_MP4),
        ],
        stdin=subprocess.PIPE,
    )

    det_hashes = []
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

        # 2) Obsidian palette visual check
        page.evaluate("window.setAuraView({palette: 1, yaw: 0.24, pitch: 0.41, dist: 8.85, target: [0.04, 0.86, -0.04]}); window.renderAtTime(6.53);")
        page.screenshot(path=str(OBS_PNG), type="png")
        page.evaluate("window.setAuraView({palette: 0}); window.setAuraCine(true);")

        # 3) Stream all 480 frames directly into ffmpeg H.264 encoder
        sheet_idx = {round(ts * FPS): ts for ts in SHEET_TIMES}
        for i in range(TOTAL_FRAMES):
            sec = i / FPS
            page.evaluate(f"window.renderAtTime({sec:.6f})")
            png_bytes = page.screenshot(type="png")
            ffmpeg_pipe.stdin.write(png_bytes)
            if i in sheet_idx:
                import io
                sheet_imgs[sheet_idx[i]] = Image.open(io.BytesIO(png_bytes)).copy()
            if (i + 1) % 60 == 0:
                print(f"Rendered {i+1}/{TOTAL_FRAMES} frames ({time.time()-t0:.1f}s)", flush=True)

        b.close()

    ffmpeg_pipe.stdin.close()
    rc = ffmpeg_pipe.wait()
    if rc != 0:
        raise RuntimeError(f"ffmpeg video encode failed with rc={rc}")

    # 4) Mux original stereo 48kHz audio normalized to -14.5 LUFS, True Peak <= -2.5 dBTP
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

    # 5) Build 3x2 contact sheet with crisp minimal labels
    tw, th, pad = 640, 360, 12
    canvas = Image.new("RGB", (tw * 3 + pad * 4, th * 2 + pad * 3 + 56), (14, 12, 11))
    draw = ImageDraw.Draw(canvas)
    for idx, ts in enumerate(SHEET_TIMES):
        r, c = divmod(idx, 3)
        x = pad + c * (tw + pad)
        y = 44 + pad + r * (th + pad)
        im = sheet_imgs[ts].resize((tw, th), Image.Resampling.LANCZOS)
        canvas.paste(im, (x, y))
        draw.rectangle([x, y, x + 230, y + 24], fill=(16, 13, 11))
        draw.text((x + 8, y + 6), SHEET_LABELS[idx], fill=(238, 206, 148))
    draw.text((pad, 14), "AURA NO. 04  —  16.0s 720p30 WebGL2 PBR  ·  3x2 Cinematic Contact Sheet (Walnut Amber)", fill=(242, 232, 214))
    canvas.save(SHEET)

    # 6) Probe & verify output metrics
    probe_json = json.loads(run([
        "ffprobe", "-v", "error", "-print_format", "json",
        "-show_format", "-show_streams", str(MP4)
    ]).stdout)
    vstream = next(s for s in probe_json["streams"] if s["codec_type"] == "video")
    astream = next(s for s in probe_json["streams"] if s["codec_type"] == "audio")

    ebur = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(MP4), "-af", "ebur128=peak=true", "-f", "null", "-"],
        text=True, capture_output=True
    ).stderr
    m_i = re.findall(r"I:\s*([-\d.]+)\s*LUFS", ebur)
    m_tp = re.findall(r"Peak:\s*([-\d.]+)\s*dBFS", ebur)
    m_lra = re.findall(r"LRA:\s*([-\d.]+)\s*LU", ebur)
    lufs = float(m_i[-1]) if m_i else None
    tp   = float(m_tp[-1]) if m_tp else None
    lra  = float(m_lra[-1]) if m_lra else None

    blk = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(MP4), "-vf", "blackdetect=d=0.1:pix_th=0.05", "-f", "null", "-"],
        text=True, capture_output=True
    ).stderr
    black_hits = len(re.findall(r"black_start:", blk))

    sil = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(MP4), "-af", "silencedetect=noise=-45dB:d=0.5", "-f", "null", "-"],
        text=True, capture_output=True
    ).stderr
    silence_hits = len(re.findall(r"silence_start:", sil))

    diffs = [
        mean_abs_diff(sheet_imgs[SHEET_TIMES[i]], sheet_imgs[SHEET_TIMES[i + 1]])
        for i in range(len(SHEET_TIMES) - 1)
    ]

    report = {
        "file": MP4.name,
        "size_mb": round(MP4.stat().st_size / (1024 * 1024), 2),
        "duration_s": round(float(probe_json["format"]["duration"]), 3),
        "width": vstream["width"],
        "height": vstream["height"],
        "video_codec": vstream["codec_name"],
        "pix_fmt": vstream["pix_fmt"],
        "fps": vstream["r_frame_rate"],
        "audio_codec": astream["codec_name"],
        "sample_rate": int(astream["sample_rate"]),
        "channels": astream["channels"],
        "integrated_lufs": lufs,
        "true_peak_dbtp": tp,
        "lra_lu": lra,
        "black_segments": black_hits,
        "silence_segments_gt_0_5s": silence_hits,
        "determinism_hashes": det_hashes,
        "determinism_exact": det_exact,
        "inter_act_mean_diffs": diffs,
        "console_errors": len(errs),
        "error_samples": errs[:5],
        "render_elapsed_s": round(time.time() - t0, 1),
        "checks_passed": (
            len(errs) == 0
            and det_exact
            and black_hits == 0
            and silence_hits == 0
            and abs(float(probe_json["format"]["duration"]) - 16.0) < 0.1
            and int(astream["sample_rate"]) == 48000
            and (tp is not None and tp <= -2.5)
            and all(d > 2.0 for d in diffs)
        ),
    }
    REPORT.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
