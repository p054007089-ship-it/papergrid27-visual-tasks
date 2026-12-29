#!/usr/bin/env python3
"""Deterministic Headless Chrome PlayCanvas 2.25 E2E verifier + REAL CONTINUOUS 0->16s AI playthrough capture for SOLAR STRIDE."""
import json
import pathlib
import time
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
HTML = ROOT / "03_reference_solution" / "index.html"
OUT_DIR = ROOT / "04_rubric_and_tests"
OUT_DIR.mkdir(exist_ok=True)
HERO = OUT_DIR / "hero_still.png"
SHOT_SLIDE = OUT_DIR / "shot_boost_slide.png"
SHOT_JUMP = OUT_DIR / "shot_jumppad.png"
SHOT_WIN = OUT_DIR / "shot_finished.png"
SHEET = OUT_DIR / "contact_sheet_2x2.png"
REPORT = OUT_DIR / "verification_report.json"

def main():
    t0 = time.time()
    errs = []
    checks = {}
    for stale in (HERO, SHOT_SLIDE, SHOT_JUMP, SHOT_WIN, SHEET):
        if stale.exists():
            stale.unlink()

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
        page.wait_for_timeout(700)

        # 1) Title hero shot (shows glass skyscrapers, runner, boost chevron & cyan Ghost Pacer!)
        page.screenshot(path=str(HERO), type="png")
        s0 = page.evaluate("window.__SOLAR__.getState()")
        checks["playcanvas_loaded_title"] = (s0["mode"] == "title" and s0["cpIndex"] == 0)

        # 2) Unit test: Steering
        page.evaluate("window.__SOLAR__.start()")
        x0 = page.evaluate("window.__SOLAR__.getState().x")
        page.keyboard.down("KeyD")
        page.evaluate("window.__SOLAR__.step(0.25)")
        page.keyboard.up("KeyD")
        checks["steering_moves_runner"] = (page.evaluate("window.__SOLAR__.getState().x") > x0 + 0.5)

        # 3) Unit test: Jump & Double-jump
        page.evaluate("window.__SOLAR__.restart(); window.__SOLAR__.setPos(0, 0, 8, 13.4, 0); window.__SOLAR__.jump(); window.__SOLAR__.step(0.20);")
        y1 = page.evaluate("window.__SOLAR__.getState().y")
        page.evaluate("window.__SOLAR__.jump(); window.__SOLAR__.step(0.20);")
        checks["jump_and_double_jump"] = (y1 > 0.8 and page.evaluate("window.__SOLAR__.getState().y") > y1)

        # 4) Unit test: Boost chevron accelerates speed
        page.evaluate("window.__SOLAR__.restart(); window.__SOLAR__.setPos(0, 0, -3.0, 12.0, 0); window.__SOLAR__.step(0.32);")
        sb = page.evaluate("window.__SOLAR__.getState()")
        checks["boost_accelerates_speed"] = (sb["vz"] > 17.5 and sb["boostHits"] >= 1)

        # 5) Unit test: Upright hits overhead barrier
        page.evaluate("window.__SOLAR__.restart(); window.__SOLAR__.setPos(0, 0, -24.5, 14.0, 0); window.__SOLAR__.setSlide(false); window.__SOLAR__.step(0.25);")
        checks["upright_hits_barrier"] = (page.evaluate("window.__SOLAR__.getState().stumbles") >= 1)

        # 6) Unit test: Jump pad launches
        page.evaluate("window.__SOLAR__.restart(); window.__SOLAR__.setPos(0, 1.2, -100.0, 15.0, 0); window.__SOLAR__.step(0.32);")
        sp = page.evaluate("window.__SOLAR__.getState()")
        checks["jump_pad_launches"] = (sp["y"] > 2.5 and sp["vy"] > 6.0)

        # 7) Unit test: Checkpoint saves & Fall respawns
        page.evaluate("window.__SOLAR__.restart(); window.__SOLAR__.setPos(0, 0, -19.0, 14.0, 0); window.__SOLAR__.step(0.30);")
        cp_after = page.evaluate("window.__SOLAR__.getState().cpIndex")
        page.evaluate("window.__SOLAR__.setPos(18.0, -13.0, -22.0, 0, -10.0); window.__SOLAR__.step(0.10);")
        sr = page.evaluate("window.__SOLAR__.getState()")
        checks["checkpoint_and_fall_respawn"] = (cp_after >= 1 and sr["falls"] == 1 and sr["y"] >= -1.0 and abs(sr["x"]) < 1.0)

        # 8) REAL CONTINUOUS AI SPEEDRUN (0.00s -> Finish Spire!) using REAL keyboard steering (zero teleport/setPos!)
        page.evaluate("window.__SOLAR__.restart();")
        page.wait_for_timeout(200)
        captured_slide = False
        captured_pad = False
        real_finish = None
        slide_ok = False
        keys_held = {"KeyA": False, "KeyD": False, "ShiftLeft": False}

        def set_key(k, down):
            if keys_held[k] != down:
                keys_held[k] = down
                if down:
                    page.keyboard.down(k)
                else:
                    page.keyboard.up(k)

        for tick in range(1600):  # up to ~25.6s real game simulation
            s = page.evaluate("""() => {
                const st = window.__SOLAR__.getState();
                return { x: st.x, y: st.y, z: st.z, vy: st.vy, vz: st.vz, grounded: st.grounded, sliding: st.sliding, stumbles: st.stumbles, falls: st.falls, cpIndex: st.cpIndex, mode: st.mode, elapsed: st.elapsed, bridgeX: window.__SOLAR__.getBridgeX() };
            }""")
            z = s["z"]
            # Target lane X: take fast left split deck (-3.2), track moving sky-bridge p5, else center 0.0
            if -37.0 >= z >= -69.5:
                tx = -3.2
            elif -136.0 >= z >= -160.5:
                tx = s["bridgeX"]
            else:
                tx = 0.0
            dx = tx - s["x"]
            set_key("KeyA", dx < -0.22)
            set_key("KeyD", dx > 0.22)

            # Real Shift slide (starts at -19.8 so fast-drop lands cleanly on p1 BEFORE bar0 at -26.0!)
            in_slide = any(a >= z >= b for a, b in [(-19.8, -28.0), (-85.0, -91.5), (-117.0, -123.5), (-182.0, -188.5)])
            set_key("ShiftLeft", in_slide)

            # Jump at platform gaps (NOT before jp0 jump pad at -102!)
            jump_at = [-13.0, -44.6, -72.8, -137.8, -159.0, -203.2]
            if any(jz >= z >= jz - 1.5 for jz in jump_at) and s["grounded"]:
                page.evaluate("window.__SOLAR__.jump()")

            st = page.evaluate("() => { window.__SOLAR__.step(0.016); return window.__SOLAR__.getState(); }")

            if not captured_slide and st["z"] <= -25.4 and st["grounded"] and st["sliding"]:
                captured_slide = True
                # Unobstructed low side-3/4 shot INSIDE CP1 frame (zero green wireframe blocking shot!)
                page.evaluate("window.__SOLAR__.setCamera(3.6, 1.32, -23.6, -0.1, 0.65, -26.3, 50);")
                page.screenshot(path=str(SHOT_SLIDE), type="png")
                page.evaluate("window.__SOLAR__.clearCamera();")
            if captured_slide and not slide_ok and st["z"] < -27.4:
                slide_ok = (st["stumbles"] == 0)
            if not captured_pad and st["z"] <= -103.3 and st["y"] > 2.0:
                captured_pad = True
                # Dramatic low-side shot keeping 4-piston BRASS SPRING JUMP PAD visible beneath soaring runner!
                page.evaluate("window.__SOLAR__.setCamera(5.8, 3.0, -98.8, 0.0, 2.3, -104.2, 54);")
                page.screenshot(path=str(SHOT_JUMP), type="png")
                page.evaluate("window.__SOLAR__.clearCamera();")
            if st["mode"] == "finished":
                real_finish = st
                set_key("KeyA", False)
                set_key("KeyD", False)
                set_key("ShiftLeft", False)
                page.wait_for_timeout(120)
                page.screenshot(path=str(SHOT_WIN), type="png")
                break

        set_key("KeyA", False)
        set_key("KeyD", False)
        set_key("ShiftLeft", False)
        checks["slide_clears_barrier"] = bool(slide_ok)
        checks["finish_victory_medal"] = bool(real_finish and real_finish["elapsed"] > 8.0 and real_finish["cpIndex"] >= 5)

        # 9) Restart via R resets state cleanly
        page.keyboard.press("KeyR")
        page.wait_for_timeout(150)
        s_rst = page.evaluate("window.__SOLAR__.getState()")
        checks["restart_resets_cleanly"] = (s_rst["mode"] == "playing" and s_rst["cpIndex"] == 0 and s_rst["falls"] == 0 and s_rst["stumbles"] == 0)
        b.close()

    # Build 2x2 contact sheet
    tw, th, pad, bar = 640, 360, 10, 24
    sheet = Image.new("RGB", (tw * 2 + pad * 3, (th + bar) * 2 + pad * 3 + 42), (16, 22, 32))
    d = ImageDraw.Draw(sheet)
    panels = [
        (HERO, "01  Daylight Skyway Title  (Glass Skyline + Ghost Pacer)"),
        (SHOT_SLIDE, "02  Low Power-Slide Beneath Overhead Hazard Beam"),
        (SHOT_JUMP, "03  Brass Spring Jump Pad Launch to High Deck"),
        (SHOT_WIN, "04  Finish Spire Arch  (Real Full-Run Timing + Medal)"),
    ]
    for i, (pth, lbl) in enumerate(panels):
        r, c = divmod(i, 2)
        x = pad + c * (tw + pad)
        y = 36 + pad + r * (th + bar + pad)
        d.rectangle([x, y, x + tw, y + bar - 1], fill=(24, 34, 48))
        d.text((x + 8, y + 6), lbl, fill=(255, 174, 134))
        sheet.paste(Image.open(pth).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS), (x, y + bar))
    d.text((pad, 12), "SOLAR STRIDE  |  PlayCanvas 2.25.0 3D Parkour Racer  |  Real Continuous Run 2x2 Sheet", fill=(242, 246, 252))
    sheet.save(SHEET)

    report = {
        "engine": "PlayCanvas 2.25.0 (MIT, offline bundled)",
        "console_errors": len(errs),
        "error_samples": errs[:5],
        "real_ai_finish_sec": round(real_finish["elapsed"], 2) if real_finish else None,
        "real_ai_medal": real_finish["medal"] if real_finish else None,
        "real_ai_checkpoints": real_finish["cpIndex"] if real_finish else None,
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
