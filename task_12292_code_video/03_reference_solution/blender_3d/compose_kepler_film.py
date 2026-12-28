#!/usr/bin/env python3
"""Composite razor-sharp Swiss typography & exploded engineering callouts over the 432 Cycles frames,
synthesize frame-accurate 48kHz stereo mechanical ratchet foley + warm ambient bed,
master to -14 LUFS via two-pass loudnorm, and build a 3x2 audit contact sheet."""
import json
import math
import pathlib
import random
import re
import struct
import subprocess
import wave
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent
FRAMES_DIR = ROOT / "film_frames"
COMP_DIR = ROOT / "film_comp"
COMP_DIR.mkdir(exist_ok=True)
WAV_PATH = ROOT / "kepler_k1_3d_foley.wav"
RAW_MP4 = ROOT / "kepler_k1_3d_raw.mp4"
FINAL_MP4 = ROOT / "kepler_k1_3d_commercial_720p24.mp4"
SHEET_PNG = ROOT / "contact_sheet_3d_3x2.png"

W, H, FPS, DURATION = 1280, 720, 24, 18.0
TOTAL_FRAMES = int(FPS * DURATION) # 432
SR = 48000


def clamp(v, a=0.0, b=1.0):
    return max(a, min(b, v))


def inv_lerp(a, b, v):
    return clamp((v - a) / (b - a))


def ease_out_cubic(t):
    return 1.0 - (1.0 - t) ** 3


def load_font(paths, sz):
    for p in paths:
        try:
            return ImageFont.truetype(p, sz)
        except Exception:
            pass
    return ImageFont.load_default()


F_EYEBROW = load_font(["/System/Library/Fonts/Menlo.ttc", "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"], 15)
F_HERO = load_font(["/System/Library/Fonts/HelveticaNeue.ttc", "/System/Library/Fonts/Supplemental/Arial.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"], 56)
F_SUB = load_font(["/System/Library/Fonts/HelveticaNeue.ttc", "/System/Library/Fonts/Supplemental/Arial.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"], 21)
F_SPEC_NUM = load_font(["/System/Library/Fonts/HelveticaNeue.ttc", "/System/Library/Fonts/Supplemental/Arial.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"], 66)
F_SPEC_UNIT = load_font(["/System/Library/Fonts/Menlo.ttc", "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"], 16)
F_SPEC_DESC = load_font(["/System/Library/Fonts/HelveticaNeue.ttc", "/System/Library/Fonts/Supplemental/Arial.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"], 18)
F_CALL_TITLE = load_font(["/System/Library/Fonts/HelveticaNeue.ttc", "/System/Library/Fonts/Supplemental/Arial.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"], 18)
F_CALL_SUB = load_font(["/System/Library/Fonts/HelveticaNeue.ttc", "/System/Library/Fonts/Supplemental/Arial.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"], 14)


def draw_text_alpha(base_img, draw_fn):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    draw_fn(d)
    return Image.alpha_composite(base_img, ov)


def add_right_scrim(im: Image.Image, strength: float, start_x: int = 510) -> Image.Image:
    """Seamless borderless right-side editorial gradient scrim (zero hard box, >= 9:1 text contrast!)."""
    if strength <= 0.01:
        return im
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for x in range(start_x, W):
        u = (x - start_x) / (W - start_x)
        al = int((u ** 0.85) * 238 * strength)
        d.line((x, 0, x, H), fill=(12, 11, 10, al))
    return Image.alpha_composite(im, ov)


def add_top_bottom_scrim(im: Image.Image, strength: float) -> Image.Image:
    if strength <= 0.01:
        return im
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for y in range(0, 210):
        u = 1.0 - (y / 210.0)
        d.line((0, y, W, y), fill=(12, 11, 10, int((u ** 1.35) * 168 * strength)))
    for y in range(565, H):
        u = (y - 565) / (H - 565)
        d.line((0, y, W, y), fill=(12, 11, 10, int((u ** 1.15) * 195 * strength)))
    return Image.alpha_composite(im, ov)


def add_top_left_scrim(im: Image.Image, strength: float) -> Image.Image:
    if strength <= 0.01:
        return im
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for y in range(0, 230):
        u = 1.0 - (y / 230.0)
        d.line((0, y, W, y), fill=(12, 11, 10, int((u ** 1.4) * 135 * strength)))
    return Image.alpha_composite(im, ov)


def overlay_frame(img: Image.Image, t: float) -> Image.Image:
    im = img.convert("RGBA")

    # Shot 1 (0.4 - 2.9s)
    if 0.35 <= t < 3.05:
        a = ease_out_cubic(inv_lerp(0.35, 1.05, t)) * (1.0 - inv_lerp(2.45, 3.05, t))
        if a > 0.01:
            im = add_top_left_scrim(im, a)
            al = int(a * 255)
            def fn(d):
                d.text((64, 54), "INTRODUCING · SERIES 01", font=F_EYEBROW, fill=(255, 162, 76, al))
                d.text((64, 80), "KEPLER K1", font=F_HERO, fill=(252, 249, 244, al))
                d.text((66, 146), "Machined tactile desk timer", font=F_SUB, fill=(236, 230, 220, int(al * 0.94)))
            im = draw_text_alpha(im, fn)

    # Shot 2 (3.3 - 6.1s)
    if 3.3 <= t < 6.15:
        a = ease_out_cubic(inv_lerp(3.3, 3.85, t)) * (1.0 - inv_lerp(5.65, 6.15, t))
        step = min(10, max(1, int(inv_lerp(3.2, 6.2, t) * 10) + 1))
        if a > 0.01:
            im = add_top_left_scrim(im, a)
            al = int(a * 255)
            def fn(d):
                d.text((64, 54), f"60-DETENT RATCHET · STEP {step:02d}/10", font=F_EYEBROW, fill=(255, 162, 76, al))
                d.text((64, 80), "Set time by feel.", font=F_HERO, fill=(252, 249, 244, al))
            im = draw_text_alpha(im, fn)

    # Shot 3 (7.2 - 10.45s): Strong seamless right scrim + crisp 01-06 engineering callouts!
    if 7.2 <= t < 10.45:
        a_all = ease_out_cubic(inv_lerp(7.2, 7.85, t)) * (1.0 - inv_lerp(9.9, 10.45, t))
        im = add_right_scrim(im, a_all, start_x=520)
        callouts = [
            (62,  "01", "SAPPHIRE GLASS",     "AR-coated dome · clear rim",      676, 70,  808),
            (142, "02", "OLED DIAL WAFER",    "Etched obsidian · amber sweep",   664, 148, 808),
            (234, "03", "ANODIZED BEZEL",     "144-flute CNC 6061-T6 collar",    714, 240, 808),
            (346, "04", "60-DETENT RATCHET",  "Machined solid brass gear ring",  704, 355, 808),
            (426, "05", "HAPTIC COIL CORE",   "Copper-wound tactile actuator",   636, 430, 808),
            (514, "06", "TITANIUM BASE",      "Weighted bead-blasted chassis",   712, 520, 808),
        ]
        if a_all > 0.01:
            def fn(d):
                ah = int(a_all * 255)
                d.text((808, 24), "EXPLODED ARCHITECTURE · 6 LAYERS", font=F_EYEBROW, fill=(255, 162, 76, ah))
                for idx, (ty, code, title, sub, sx, sy, ex) in enumerate(callouts):
                    loc = ease_out_cubic(clamp((a_all - idx * 0.04) / 0.72))
                    if loc < 0.05:
                        continue
                    al = int(loc * 255)
                    ex_cur = int(sx + (ex - 16 - sx) * loc)
                    d.line((sx, sy, ex_cur, ty + 11), fill=(246, 240, 230, int(al * 0.88)), width=1)
                    d.ellipse((sx - 3, sy - 3, sx + 3, sy + 3), fill=(255, 152, 62, al))
                    d.text((ex, ty - 1), code, font=F_EYEBROW, fill=(255, 162, 76, al))
                    d.text((ex + 32, ty - 5), title, font=F_CALL_TITLE, fill=(255, 252, 246, al))
                    d.text((ex + 32, ty + 18), sub, font=F_CALL_SUB, fill=(236, 230, 218, int(al * 0.96)))
            im = draw_text_alpha(im, fn)

    # Shot 4 (11.6 - 13.35s)
    if 11.6 <= t < 13.35:
        a = ease_out_cubic(inv_lerp(11.6, 12.15, t)) * (1.0 - inv_lerp(12.85, 13.35, t))
        if a > 0.01:
            im = add_top_left_scrim(im, a)
            al = int(a * 255)
            def fn(d):
                d.text((64, 54), "TOLERANCE · ±0.03 MM", font=F_EYEBROW, fill=(255, 162, 76, al))
                d.text((64, 80), "Magnetic snap. Zero rattle.", font=load_font(["/System/Library/Fonts/HelveticaNeue.ttc", "/System/Library/Fonts/Supplemental/Arial.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"], 44), fill=(252, 249, 244, al))
            im = draw_text_alpha(im, fn)

    # Shot 5 (13.65 - 15.75s): High-contrast seamless right scrim + unmistakable 60/90/218!
    if 13.65 <= t < 15.75:
        out_a = 1.0 - inv_lerp(15.25, 15.75, t)
        scrim_a = ease_out_cubic(inv_lerp(13.65, 14.1, t)) * out_a
        im = add_right_scrim(im, scrim_a, start_x=540)
        specs = [
            ("60",  "DETENTS / REV",  "Machined brass spring-ball ratchet"),
            ("90",  "DAYS STANDBY",   "Single USB-C charge cycle"),
            ("218", "GRAMS TOTAL",    "Aluminum, brass & titanium build"),
        ]
        def fn(d):
            for i, (num, unit, desc) in enumerate(specs):
                loc = ease_out_cubic(inv_lerp(13.65 + i * 0.14, 14.15 + i * 0.14, t)) * out_a
                if loc <= 0.01:
                    continue
                al = int(loc * 255)
                y = 140 + i * 168 + int((1.0 - loc) * 16)
                x = 795
                d.line((x - 24, y + 6, x - 24, y + 98), fill=(255, 160, 72, int(al * 0.96)), width=3)
                d.text((x, y - 6), num, font=F_SPEC_NUM, fill=(255, 252, 246, al))
                d.text((x + 3, y + 64), unit, font=F_SPEC_UNIT, fill=(255, 174, 88, al))
                d.text((x + 3, y + 88), desc, font=F_SPEC_DESC, fill=(242, 238, 228, al))
        im = draw_text_alpha(im, fn)

    # Shot 6 (16.15 - 18.0s): Iconic hero lockup + crisp top & bottom vignette scrims
    if t >= 16.15:
        a = ease_out_cubic(inv_lerp(16.15, 16.95, t))
        if a > 0.01:
            im = add_top_bottom_scrim(im, a)
            al = int(a * 255)
            y_off = int((1.0 - a) * 10)
            def fn(d):
                d.text((W // 2, 54 + y_off), "KEPLER K1", font=load_font(["/System/Library/Fonts/HelveticaNeue.ttc", "/System/Library/Fonts/Supplemental/Arial.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"], 58), fill=(255, 252, 246, al), anchor="mt")
                d.text((W // 2, 122 + y_off), "Focus, turned by hand.", font=F_SUB, fill=(255, 166, 78, al), anchor="mt")
                d.text((W // 2, H - 40), "DESIGNED FOR QUIET DESKS  ·  SERIES 01", font=F_EYEBROW, fill=(248, 244, 236, al), anchor="mm")
            im = draw_text_alpha(im, fn)

    return im.convert("RGB")


def synthesize_foley(wav_path: pathlib.Path):
    random.seed(12292)
    n = int(SR * DURATION)
    left = [0.0] * n
    right = [0.0] * n

    def add(s, d, fn, amp=0.2, pan=0.0):
        i0 = max(0, int(s * SR))
        i1 = min(n, int((s + d) * SR))
        gl = amp * math.sqrt(0.5 * (1.0 - pan))
        gr = amp * math.sqrt(0.5 * (1.0 + pan))
        for i in range(i0, i1):
            v = fn((i - i0) / SR, d)
            left[i] += v * gl
            right[i] += v * gr

    # Continuous subtle warm studio harmonic bed (-30 dB — zero dead silence!)
    add(0.0, DURATION, lambda t, d: (math.sin(math.tau * 110.0 * t) * 0.5 + math.sin(math.tau * 164.81 * t) * 0.34 + math.sin(math.tau * 220.0 * t) * 0.16) * (0.72 + 0.28 * math.sin(math.tau * 0.20 * t)) * min(1.0, t / 0.45) * min(1.0, (d - t) / 0.7), amp=0.055)

    # 10 frame-accurate brass ratchet clicks in Shot 2 (3.2 - 6.2s)
    for k in range(10):
        tk = 3.2 + (k / 10.0) * 3.0
        pan = -0.25 + 0.5 * (k / 9.0)
        def click(t, d, f0=1520 + (k % 3) * 65):
            return (math.sin(math.tau * (f0 * math.exp(-t * 16.0)) * t) + 0.55 * math.sin(math.tau * 3400 * t) * math.exp(-t * 250.0)) * math.exp(-t * 88.0)
        add(tk, 0.06, click, amp=0.40, pan=pan)

    # Airy mechanical separation sweep in Shot 3 (6.4 - 8.2s)
    add(6.4, 1.8, lambda t, d: (random.uniform(-1, 1) * 0.13 + math.sin(math.tau * (170 + 210 * t / d) * t) * 0.48) * math.sin(math.pi * t / d) ** 2, amp=0.16)

    # Callout hairline tick pings (7.2 - 7.9s)
    for i in range(6):
        add(7.22 + i * 0.11, 0.05, lambda t, d: math.sin(math.tau * 2150 * t) * math.exp(-t * 95.0), amp=0.09, pan=0.35)

    # Magnetic reassembly weighted thud (12.0s)
    add(11.98, 0.36, lambda t, d: (math.sin(math.tau * (92 * math.exp(-t * 9.0) + 46) * t) * 0.92 + math.sin(math.tau * 1160 * t) * math.exp(-t * 120.0) * 0.38) * math.exp(-t * 11.0), amp=0.46)

    # 3 subtle spec strip chimes (13.65, 13.79, 13.93s)
    for i in range(3):
        add(13.65 + i * 0.14, 0.08, lambda t, d, f=620 + i * 110: math.sin(math.tau * f * t) * math.exp(-t * 44.0), amp=0.14, pan=0.28)

    # Warm closing harmonic lockup chord (16.15 - 18.0s)
    for f, a in [(220.0, 0.11), (329.63, 0.09), (440.0, 0.08), (659.25, 0.05)]:
        add(16.15, 1.85, lambda t, d, f=f: math.sin(math.tau * f * t) * math.exp(-t * 1.8) * min(1.0, t / 0.03), amp=a)

    buf = bytearray()
    for i in range(n):
        buf.extend(struct.pack("<hh", int(max(-0.98, min(0.98, left[i])) * 32767), int(max(-0.98, min(0.98, right[i])) * 32767)))
    with wave.open(str(wav_path), "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR)
        wf.writeframes(bytes(buf))


def main():
    print("1/4 Compositing Swiss typography & callouts over 432 Cycles frames...")
    for f in range(TOTAL_FRAMES):
        src = FRAMES_DIR / f"f_{f:04d}.png"
        if not src.exists():
            raise FileNotFoundError(f"Missing rendered frame: {src}")
        im = overlay_frame(Image.open(src), f / FPS)
        im.save(COMP_DIR / f"c_{f:04d}.png")
    print("2/4 Synthesizing 48kHz stereo mechanical foley...")
    synthesize_foley(WAV_PATH)
    print("3/4 Encoding H.264/AAC & two-pass loudnorm to -14 LUFS...")
    subprocess.run([
        "ffmpeg", "-y", "-loglevel", "error",
        "-framerate", str(FPS), "-i", str(COMP_DIR / "c_%04d.png"),
        "-i", str(WAV_PATH),
        "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(RAW_MP4)
    ], check=True)
    p1 = subprocess.run(["ffmpeg", "-i", str(RAW_MP4), "-af", "loudnorm=I=-14:TP=-2.8:LRA=7:print_format=json", "-f", "null", "-"], capture_output=True, text=True, check=True)
    st = json.loads(re.search(r"\{[^{}]*input_i[^{}]*\}", p1.stderr, re.S).group(0))
    af = f"loudnorm=I=-14:TP=-2.8:LRA=7:measured_I={st['input_i']}:measured_TP={st['input_tp']}:measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}:offset={st['target_offset']}:linear=true,alimiter=limit=0.71:level=false"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(RAW_MP4), "-c:v", "copy", "-af", af, "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(FINAL_MP4)], check=True)
    RAW_MP4.unlink(missing_ok=True)
    print("4/4 Building 3x2 audit contact sheet...")
    subprocess.run([
        "ffmpeg", "-y", "-loglevel", "error", "-i", str(FINAL_MP4),
        "-vf", "select='eq(n\\,28)+eq(n\\,112)+eq(n\\,214)+eq(n\\,296)+eq(n\\,356)+eq(n\\,414)',scale=640:360,tile=3x2:margin=8:padding=6:color=0x161412",
        "-frames:v", "1", str(SHEET_PNG)
    ], check=True)
    print(f"DONE -> {FINAL_MP4} ({FINAL_MP4.stat().st_size / 1024:.1f} KB)")
    print(f"SHEET -> {SHEET_PNG}")


if __name__ == "__main__":
    main()
