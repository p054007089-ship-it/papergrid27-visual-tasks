#!/usr/bin/env python3
"""Deterministic Headless Chrome PlayCanvas 2.25 E2E verifier + REAL CONTINUOUS tactical battle for IRON BASTION."""
import json
import math
import pathlib
import time
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
HTML = ROOT / "03_reference_solution" / "index.html"
OUT_DIR = ROOT / "04_rubric_and_tests"
OUT_DIR.mkdir(exist_ok=True)
HERO = OUT_DIR / "hero_still.png"
SHOT_FLANK = OUT_DIR / "shot_flank_cover.png"
SHOT_EMP = OUT_DIR / "shot_emp_capture.png"
SHOT_WIN = OUT_DIR / "shot_victory.png"
SHEET = OUT_DIR / "contact_sheet_2x2.png"
REPORT = OUT_DIR / "verification_report.json"

def main():
    t0 = time.time()
    errs = []
    checks = {}
    for stale in (HERO, SHOT_FLANK, SHOT_EMP, SHOT_WIN, SHEET):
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

        # 1) Title diorama vista
        page.screenshot(path=str(HERO), type="png")
        s0 = page.evaluate("window.__IRON__.getState()")
        checks["playcanvas_loaded_title"] = (s0["mode"] == "title" and s0["blueAlive"] == 3 and s0["redAlive"] == 4)

        # 2) Selection & move order
        page.evaluate("window.__IRON__.start()")
        page.keyboard.press("Digit1")
        s_sel1 = page.evaluate("window.__IRON__.getState()")
        page.keyboard.press("Digit4")
        s_selA = page.evaluate("window.__IRON__.getState()")
        checks["squad_selection"] = (s_sel1["selected"] == ["vanguard"] and len(s_selA["selected"]) == 3)

        # 3) Move squad up behind flank sandbag cover c0 (-9.6, -3.8) — wide clean wedge, zero bridge-rail clip!
        # Shoot Panel 02 from unobstructed 3/4 tactical close-up clear of the ALPHA flagpole!
        page.evaluate("window.__IRON__.move(-9.2, -6.1); window.__IRON__.step(2.0); window.__IRON__.setCam([-8.8, 7.6, 8.2], [-3.8, 0.9, -6.2], 42);")
        sf = page.evaluate("window.__IRON__.getState()")
        u0_moved = math.hypot(sf["units"][0]["x"] - (-15.5), sf["units"][0]["z"] - (-3.2))
        checks["move_order_executes"] = (u0_moved >= 3.0)
        checks["cover_bonus_activates"] = any(u["inCover"] for u in sf["units"])
        page.screenshot(path=str(SHOT_FLANK), type="png")

        # 4) Advance cleanly onto BRAVO plaza (clear of bridge railing!) + drop EMP Disruption Flare!
        page.evaluate("window.__IRON__.move(0.6, -7.4); window.__IRON__.step(1.05); window.__IRON__.emp(0.8, -7.2); window.__IRON__.step(0.28); window.__IRON__.setCam([10.5, 9.8, 9.5], [-0.2, 1.0, -7.2], 42);")
        se = page.evaluate("window.__IRON__.getState()")
        checks["emp_disruption_stuns"] = (se["empCharges"] == 1 and se["empActive"] is True and se["redStunned"] >= 1)
        checks["combat_damages_hostiles"] = (se["redHpSum"] < 325)
        page.screenshot(path=str(SHOT_EMP), type="png")

        # Clear camera override for victory summary establishing vista
        page.evaluate("window.__IRON__.setCam(null);")

        # 5) Finish capturing BRAVO, then advance to CHARLIE for real Sector Secured victory!
        for _ in range(28):
            st = page.evaluate("window.__IRON__.getState()")
            if st["flagsBlue"] >= 2 and st["redAlive"] <= 2:
                break
            page.evaluate("window.__IRON__.step(0.45)")
        sf2 = page.evaluate("window.__IRON__.getState()")
        checks["flag_capture_flips"] = (sf2["flagsBlue"] >= 2 or any(f["id"] == "BRAVO" and f["owner"] == "blue" for f in sf2["flags"]))
        checks["enemy_elimination"] = (sf2["redAlive"] <= 2)

        # Advance to CHARLIE to finish off garrison & capture 3/3!
        page.evaluate("window.__IRON__.move(13.0, 4.0);")
        for _ in range(55):
            st = page.evaluate("window.__IRON__.getState()")
            if st["mode"] != "playing":
                break
            page.evaluate("window.__IRON__.step(0.4)")
        final_s = page.evaluate("window.__IRON__.getState()")
        checks["sector_secured_victory"] = (final_s["mode"] == "victory" and final_s["elapsed"] > 5.0)
        page.wait_for_timeout(120)
        page.screenshot(path=str(SHOT_WIN), type="png")

        # 10) Clean R restart
        sr = page.evaluate("""() => {
            window.dispatchEvent(new KeyboardEvent('keydown', { code: 'KeyR' }));
            return window.__IRON__.getState();
        }""")
        checks["restart_resets_cleanly"] = (sr["mode"] == "playing" and sr["blueAlive"] == 3 and sr["redAlive"] == 4 and sr["empCharges"] == 2 and sr["flagsBlue"] == 1)
        b.close()

    # Build 2x2 contact sheet with crisp system TrueType font (zero kerning squash!)
    try:
        font_hdr = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 16)
        font_lbl = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 13)
    except Exception:
        font_hdr = font_lbl = ImageFont.load_default()
    tw, th, pad, bar = 640, 360, 10, 26
    sheet = Image.new("RGB", (tw * 2 + pad * 3, (th + bar) * 2 + pad * 3 + 44), (16, 20, 26))
    d = ImageDraw.Draw(sheet)
    panels = [
        (HERO, "01  Alpine Concrete Crossing  (Establishing Diorama Vista)"),
        (SHOT_FLANK, "02  3/4 Tactical Close-Up  (Flanking Cover & Firefight)"),
        (SHOT_EMP, "03  EMP Disruption Flare Drop on BRAVO Defenders"),
        (SHOT_WIN, "04  Sector Secured  (Real Continuous Battle Victory)"),
    ]
    for i, (pth, lbl) in enumerate(panels):
        if not pth.exists(): continue
        r, c = divmod(i, 2)
        x = pad + c * (tw + pad)
        y = 38 + pad + r * (th + bar + pad)
        d.rectangle([x, y, x + tw, y + bar - 1], fill=(26, 32, 40))
        d.text((x + 10, y + 6), lbl, font=font_lbl, fill=(212, 174, 92))
        sheet.paste(Image.open(pth).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS), (x, y + bar))
    d.text((pad, 11), "IRON BASTION  |  PlayCanvas 2.25.0 3D Tactical RTS  |  Real Squad Battle 2x2 Sheet", font=font_hdr, fill=(244, 241, 234))
    sheet.save(SHEET)

    report = {
        "engine": "PlayCanvas 2.25.0 (MIT, offline bundled)",
        "console_errors": len(errs),
        "error_samples": errs[:5],
        "real_ai_mode": final_s["mode"],
        "real_ai_elapsed_sec": round(final_s["elapsed"], 2),
        "real_ai_blue_alive": final_s["blueAlive"],
        "real_ai_red_alive": final_s["redAlive"],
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
