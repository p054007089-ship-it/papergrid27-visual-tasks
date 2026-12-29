#!/usr/bin/env python3
"""Composite KEPLER K1 v2.1: seamlessly merges newly rendered animated-OLED Shot 1-2 (film_frames_v21/0000..0149)
with original Shot 3-6 (film_frames/0150..0431), masters 48kHz stereo foley to -14.5 LUFS, and builds
both a 3x2 contact sheet and a Shot 2 OLED progression proof strip (18:30 -> 18:35 -> 18:40)."""
import json
import pathlib
import re
import subprocess
import sys
from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import compose_kepler_film as ckf

FRAMES_NEW = ROOT / "film_frames_v21"
FRAMES_OLD = ROOT / "film_frames"
COMP_DIR = ROOT / "film_comp_v21"
COMP_DIR.mkdir(exist_ok=True)
WAV_PATH = ROOT / "kepler_k1_3d_foley.wav"
RAW_MP4 = ROOT / "kepler_k1_v21_raw.mp4"
FINAL_MP4 = ROOT / "kepler_k1_3d_commercial_720p24_v21.mp4"
SHEET_PNG = ROOT / "contact_sheet_3d_v21_3x2.png"
DIAL_STRIP = ROOT / "shot2_oled_sync_strip.png"


def main():
    print("1/4 Compositing Swiss overlays over 432 frames (v2.1 animated OLED Shot 1-2 + Shot 3-6)...")
    for f in range(ckf.TOTAL_FRAMES):
        src = (FRAMES_NEW if f < 150 else FRAMES_OLD) / f"f_{f:04d}.png"
        if not src.exists():
            raise FileNotFoundError(f"Missing frame: {src}")
        im = ckf.overlay_frame(Image.open(src), f / ckf.FPS)
        im.save(COMP_DIR / f"c_{f:04d}.png")

    print("2/4 Ensuring 48kHz stereo mechanical foley WAV exists...")
    if not WAV_PATH.exists():
        ckf.synthesize_foley(WAV_PATH)

    print("3/4 Encoding H.264/AAC & two-pass loudnorm...")
    subprocess.run([
        "ffmpeg", "-y", "-loglevel", "error",
        "-framerate", str(ckf.FPS), "-i", str(COMP_DIR / "c_%04d.png"),
        "-i", str(WAV_PATH),
        "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(RAW_MP4)
    ], check=True)
    p1 = subprocess.run(["ffmpeg", "-i", str(RAW_MP4), "-af", "loudnorm=I=-14:TP=-2.8:LRA=7:print_format=json", "-f", "null", "-"], capture_output=True, text=True, check=True)
    st = json.loads(re.search(r"\{[^{}]*input_i[^{}]*\}", p1.stderr, re.S).group(0))
    af = f"loudnorm=I=-14:TP=-2.8:LRA=7:measured_I={st['input_i']}:measured_TP={st['input_tp']}:measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}:offset={st['target_offset']}:linear=true,alimiter=limit=0.71:level=false"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(RAW_MP4), "-c:v", "copy", "-af", af, "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(FINAL_MP4)], check=True)
    RAW_MP4.unlink(missing_ok=True)

    print("4/4 Building 3x2 contact sheet + Shot 2 OLED sync proof strip...")
    subprocess.run([
        "ffmpeg", "-y", "-loglevel", "error", "-i", str(FINAL_MP4),
        "-vf", "select='eq(n\\,28)+eq(n\\,112)+eq(n\\,214)+eq(n\\,296)+eq(n\\,356)+eq(n\\,414)',scale=640:360,tile=3x2:margin=8:padding=6:color=0x161412",
        "-frames:v", "1", str(SHEET_PNG)
    ], check=True)
    # 3-up crop strip proving 18:30 -> 18:35 -> 18:40 under sapphire dome
    strip = Image.new("RGB", (640 * 3 + 24, 360 + 40), (16, 14, 12))
    draw = ImageDraw.Draw(strip)
    for i, (fn, lbl) in enumerate([(28, "f=0028  1.17s  18:30 (35 ticks)"), (112, "f=0112  4.67s  18:35 (40 ticks)"), (148, "f=0148  6.17s  18:40 (45 ticks)")]):
        im = Image.open(COMP_DIR / f"c_{fn:04d}.png").resize((640, 360), Image.Resampling.LANCZOS)
        x = 6 + i * 646
        draw.text((x + 8, 10), lbl, fill=(242, 200, 130))
        strip.paste(im, (x, 34))
    strip.save(DIAL_STRIP)

    # Probe key metrics
    ebur = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(FINAL_MP4), "-af", "ebur128=peak=true", "-f", "null", "-"], text=True, capture_output=True).stderr
    lufs = float(re.findall(r"I:\s*([-\d.]+)\s*LUFS", ebur)[-1])
    tp = float(re.findall(r"Peak:\s*([-\d.]+)\s*dBFS", ebur)[-1])
    blk = len(re.findall(r"black_start:", subprocess.run(["ffmpeg", "-hide_banner", "-i", str(FINAL_MP4), "-vf", "blackdetect=d=0.1:pix_th=0.05", "-f", "null", "-"], text=True, capture_output=True).stderr))
    sil = len(re.findall(r"silence_start:", subprocess.run(["ffmpeg", "-hide_banner", "-i", str(FINAL_MP4), "-af", "silencedetect=noise=-45dB:d=0.5", "-f", "null", "-"], text=True, capture_output=True).stderr))
    print(json.dumps({
        "file": FINAL_MP4.name,
        "size_mb": round(FINAL_MP4.stat().st_size / (1024 * 1024), 2),
        "integrated_lufs": lufs,
        "true_peak_dbtp": tp,
        "black_segments": blk,
        "silence_segments_gt_0_5s": sil,
    }, indent=2))


if __name__ == "__main__":
    main()
