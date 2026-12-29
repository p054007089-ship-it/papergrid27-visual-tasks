#!/usr/bin/env python3
"""Deterministic Headless Chrome PlayCanvas 2.25 E2E verifier + REAL battle for DUNE RELAY."""
import json, math, pathlib, time
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
HTML = ROOT / "03_reference_solution" / "index.html"
OUT_DIR = ROOT / "04_rubric_and_tests"
OUT_DIR.mkdir(exist_ok=True)
HERO = OUT_DIR / "hero_still.png"
SHOT_COVER = OUT_DIR / "shot_cover_flank.png"
SHOT_BLAST = OUT_DIR / "shot_barrel_blast.png"
SHOT_WIN = OUT_DIR / "shot_victory.png"
SHEET = OUT_DIR / "contact_sheet_2x2.png"
REPORT = OUT_DIR / "verification_report.json"

def main():
    t0 = time.time()
    errs = []
    checks = {}
    for stale in (HERO, SHOT_COVER, SHOT_BLAST, SHOT_WIN, SHEET):
        if stale.exists(): stale.unlink()

    with sync_playwright() as p:
        b = p.chromium.launch(
            executable_path="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
            headless=True,
            args=["--use-gl=angle", "--use-angle=metal", "--enable-webgl", "--ignore-gpu-blocklist"],
        )
        page = b.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1)
        page.on("pageerror", lambda e: errs.append(f"PAGEERR: {e}"))
        page.on("console", lambda m: errs.append(f"CONSOLE[{m.type}]: {m.text}") if m.type == "error" else None)
        page.goto(HTML.as_uri(), wait_until="load")
        page.wait_for_timeout(800)

        page.screenshot(path=str(HERO), type="png")
        s0 = page.evaluate("window.__DUNE__.getState()")
        checks["playcanvas_loaded_title"] = (s0["mode"] == "title" and s0["blueAlive"] == 3 and s0["redAlive"] == 4 and s0["barrelsLeft"] == 3)

        page.evaluate("window.__DUNE__.start()")
        page.keyboard.press("Digit1")
        s1 = page.evaluate("window.__DUNE__.getState()")
        page.keyboard.press("Digit4")
        sA = page.evaluate("window.__DUNE__.getState()")
        checks["squad_selection"] = (s1["selected"] == ["strider"] and len(sA["selected"]) == 3)

        # Panel 02: Flank steel container cover b0 (-7.8, -3.2) cleanly clear of OUTPOST blue flag!
        page.evaluate("window.__DUNE__.move(-7.6, -1.6); window.__DUNE__.step(1.8); window.__DUNE__.setCam([-11.0, 7.0, 9.2], [-1.0, 1.0, -5.2], 42);")
        sf = page.evaluate("window.__DUNE__.getState()")
        moved = math.hypot(sf["units"][0]["x"] - (-15.6), sf["units"][0]["z"] - (-0.8))
        checks["move_order_executes"] = (moved >= 3.0)
        checks["cover_bonus_activates"] = any(u["inCover"] for u in sf["units"])
        page.screenshot(path=str(SHOT_COVER), type="png")

        # Panel 03: Push toward DEPOT & detonate volatile fuel barrels with Overload Pulse (F)!
        page.evaluate("window.__DUNE__.move(-1.8, -5.4); window.__DUNE__.step(0.95); window.__DUNE__.overload(1.4, -6.2); window.__DUNE__.step(0.18); window.__DUNE__.setCam([10.6, 8.8, 8.4], [0.6, 1.2, -5.8], 42);")
        se = page.evaluate("window.__DUNE__.getState()")
        checks["combat_damages_hostiles"] = (se["redHpSum"] < 345)
        checks["overload_barrel_blast"] = (se["empCharges"] == 1 and se["barrelsLeft"] < 3)
        page.screenshot(path=str(SHOT_BLAST), type="png")

        page.evaluate("window.__DUNE__.setCam(null);")
        for _ in range(28):
            st = page.evaluate("window.__DUNE__.getState()")
            if st["flagsBlue"] >= 2 and st["redAlive"] <= 2:
                break
            page.evaluate("window.__DUNE__.step(0.45)")
        sf2 = page.evaluate("window.__DUNE__.getState()")
        checks["relay_capture_flips"] = (sf2["flagsBlue"] >= 2 or any(f["id"] == "DEPOT" and f["owner"] == "blue" for f in sf2["flags"]))
        checks["raider_elimination"] = (sf2["redAlive"] <= 2)

        page.evaluate("window.__DUNE__.move(13.8, 4.4);")
        for _ in range(55):
            st = page.evaluate("window.__DUNE__.getState()")
            if st["mode"] != "playing": break
            page.evaluate("window.__DUNE__.step(0.4)")
        final_s = page.evaluate("window.__DUNE__.getState()")
        checks["convoy_secured_victory"] = (final_s["mode"] == "victory" and final_s["elapsed"] > 4.5)
        page.wait_for_timeout(120)
        page.screenshot(path=str(SHOT_WIN), type="png")

        sr = page.evaluate("() => { window.dispatchEvent(new KeyboardEvent('keydown', { code: 'KeyR' })); return window.__DUNE__.getState(); }")
        checks["restart_resets_cleanly"] = (sr["mode"] == "playing" and sr["blueAlive"] == 3 and sr["redAlive"] == 4 and sr["empCharges"] == 2 and sr["barrelsLeft"] == 3 and sr["flagsBlue"] == 1)
        b.close()

    try:
        fh = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 16)
        fl = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 13)
    except Exception:
        fh = fl = ImageFont.load_default()
    tw, th, pad, bar = 640, 360, 10, 26
    sheet = Image.new("RGB", (tw * 2 + pad * 3, (th + bar) * 2 + pad * 3 + 44), (24, 17, 15))
    d = ImageDraw.Draw(sheet)
    panels = [
        (HERO, "01  Twilight Sandstone Canyon  (Establishing Diorama Vista)"),
        (SHOT_COVER, "02  3/4 Tactical Close-Up  (Container Cover & Desert Raiders)"),
        (SHOT_BLAST, "03  Overload Pulse & Chain Fuel-Barrel Blast on DEPOT"),
        (SHOT_WIN, "04  Convoy Secured  (Real Continuous Battle Victory)"),
    ]
    for i, (pth, lbl) in enumerate(panels):
        if not pth.exists(): continue
        r, c = divmod(i, 2)
        x = pad + c * (tw + pad)
        y = 38 + pad + r * (th + bar + pad)
        d.rectangle([x, y, x + tw, y + bar - 1], fill=(38, 26, 22))
        d.text((x + 10, y + 6), lbl, font=fl, fill=(242, 168, 64))
        sheet.paste(Image.open(pth).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS), (x, y + bar))
    d.text((pad, 11), "DUNE RELAY  |  PlayCanvas 2.25.0 Twilight Desert RTS  |  Real Raid 2x2 Sheet", font=fh, fill=(250, 242, 230))
    sheet.save(SHEET)

    report = {
        "engine": "PlayCanvas 2.25.0 (MIT, offline bundled)",
        "console_errors": len(errs),
        "error_samples": errs[:5],
        "real_ai_mode": final_s["mode"],
        "real_ai_elapsed_sec": round(final_s["elapsed"], 2),
        "real_ai_blue_alive": final_s["blueAlive"],
        "real_ai_red_alive": final_s["redAlive"],
        "real_ai_barrels_left": final_s["barrelsLeft"],
        "real_ai_flags_blue": final_s["flagsBlue"],
        "real_ai_emp_left": final_s["empCharges"],
        "checks": checks,
        "passed": sum(1 for v in checks.values() if v),
        "total": len(checks),
        "all_passed": all(checks.values()) and len(errs) == 0,
        "elapsed_s": round(time.time() - t0, 1),
    }
    REPORT.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
