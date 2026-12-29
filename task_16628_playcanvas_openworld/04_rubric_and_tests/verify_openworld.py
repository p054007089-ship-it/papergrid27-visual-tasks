#!/usr/bin/env python3
"""Deterministic Headless Chrome PlayCanvas 2.25 E2E verifier + REAL CONTINUOUS 4-biome exploration for CINDER & TIDE."""
import json
import math
import pathlib
import time
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
HTML = ROOT / "03_reference_solution" / "index.html"
OUT_DIR = ROOT / "04_rubric_and_tests"
OUT_DIR.mkdir(exist_ok=True)
HERO = OUT_DIR / "hero_still.png"
SHOT_LH = OUT_DIR / "shot_lighthouse.png"
SHOT_PIER = OUT_DIR / "shot_archway_pier.png"
SHOT_DUSK = OUT_DIR / "shot_dusk_complete.png"
SHEET = OUT_DIR / "contact_sheet_2x2.png"
REPORT = OUT_DIR / "verification_report.json"

def main():
    t0 = time.time()
    errs = []
    checks = {}
    for stale in (HERO, SHOT_LH, SHOT_PIER, SHOT_DUSK, SHEET):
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
        page.wait_for_timeout(800)

        # 1) Title hero vista
        page.screenshot(path=str(HERO), type="png")
        s0 = page.evaluate("window.__CINDER__.getState()")
        checks["playcanvas_loaded_title"] = (s0["mode"] == "title" and s0["relics"] == 0 and s0["shards"] == 0)

        # 2) Unit test: Free WASD movement
        page.evaluate("window.__CINDER__.start()")
        p0 = page.evaluate("window.__CINDER__.getState()")
        page.keyboard.down("KeyW")
        page.keyboard.down("KeyD")
        page.evaluate("window.__CINDER__.step(0.6)")
        page.keyboard.up("KeyW")
        page.keyboard.up("KeyD")
        p1 = page.evaluate("window.__CINDER__.getState()")
        checks["free_movement_wasd"] = (math.hypot(p1["x"] - p0["x"], p1["z"] - p0["z"]) >= 2.0)

        # 3) Unit test: Camera orbit Q/E
        y0 = p1["camYaw"]
        page.keyboard.down("KeyQ")
        page.evaluate("window.__CINDER__.step(0.35)")
        page.keyboard.up("KeyQ")
        y1 = page.evaluate("window.__CINDER__.getState().camYaw")
        checks["camera_orbit_qe"] = (abs(y1 - y0) >= 0.25)

        # 4) Unit test: Vertical jump on terrain
        page.evaluate("window.__CINDER__.restart(); window.__CINDER__.jump(); window.__CINDER__.step(0.22);")
        pj = page.evaluate("window.__CINDER__.getState()")
        checks["jump_on_terrain"] = (pj["y"] > 1.9)

        # 5) Unit test: Water boundary & gentle shore recovery
        page.evaluate("window.__CINDER__.restart(); window.__CINDER__.setPos(58.0, 58.0); window.__CINDER__.step(0.15);")
        pw = page.evaluate("window.__CINDER__.getState()")
        checks["water_boundary_recovery"] = (pw["recoveries"] >= 1 and math.hypot(pw["x"], pw["z"]) <= 30.0)

        # 6) REAL CONTINUOUS OPEN-WORLD EXPLORATION (pure WASD+Shift+F keys, ZERO teleports!)
        page.evaluate("window.__CINDER__.restart();")
        page.wait_for_timeout(150)
        # Visit North (via Hub->s0->LH), back to Hub, East (s2->Pier), back, South (s4->Mesa), back, West (s6->Ruins)
        waypoints = [
            (0.0, -16.0, None),        # shard s0
            (0.0, -31.2, "north_lighthouse"),
            (0.0,   0.0, None),
            (18.0,  1.5, None),        # shard s2
            (39.2,  2.0, "east_pier"),
            (0.0,   0.0, None),
            (1.5,  17.5, None),        # shard s4
            (2.0,  30.5, "south_mesa"),
            (0.0,   0.0, None),
            (-18.0,-0.5, None),        # shard s6
            (-31.8,-2.0, "west_ruins"),
        ]
        wp_idx = 0
        captured_lh = False
        captured_pier = False
        tod_changed = False
        keys = {"KeyW": False, "KeyS": False, "KeyA": False, "KeyD": False, "ShiftLeft": False}

        def set_k(k, down):
            if keys[k] != down:
                keys[k] = down
                if down: page.keyboard.down(k)
                else: page.keyboard.up(k)

        set_k("ShiftLeft", True)
        for tick in range(2800):
            s = page.evaluate("window.__CINDER__.getState()")
            if s["mode"] == "complete":
                break
            if wp_idx >= len(waypoints):
                break
            tx, tz, relic_id = waypoints[wp_idx]
            dx, dz = tx - s["x"], tz - s["z"]
            dist = math.hypot(dx, dz)
            set_k("KeyD", dx > 0.35)
            set_k("KeyA", dx < -0.35)
            set_k("KeyS", dz > 0.35)
            set_k("KeyW", dz < -0.35)
            page.evaluate("window.__CINDER__.step(0.025)")
            s = page.evaluate("window.__CINDER__.getState()")

            if dist < 2.2:
                if relic_id:
                    page.keyboard.press("KeyF")
                    page.wait_for_timeout(60)
                    s = page.evaluate("window.__CINDER__.getState()")
                    if relic_id == "north_lighthouse" and not captured_lh:
                        captured_lh = True
                        # Dramatic golden-hour shot showing ENTIRE Lighthouse dome + finial + Ignited Relic Beam & Explorer!
                        page.evaluate("window.__CINDER__.setCamera(19.5, 9.8, -14.0, 0.0, 9.6, -37.5, 50);")
                        page.screenshot(path=str(SHOT_LH), type="png")
                        page.evaluate("window.__CINDER__.clearCamera();")
                    if relic_id == "east_pier" and not captured_pier:
                        captured_pier = True
                        # Sweeping coastal cove shot framing Sunken Triumphal Arch, Timber Pier & Rigged Sailboat!
                        page.evaluate("window.__CINDER__.setCamera(26.5, 8.2, 19.5, 39.5, 2.0, 3.0, 50);")
                        page.screenshot(path=str(SHOT_PIER), type="png")
                        page.evaluate("window.__CINDER__.clearCamera();")
                wp_idx += 1

        for k in keys: set_k(k, False)
        final_s = page.evaluate("window.__CINDER__.getState()")
        checks["shard_collection"] = (final_s["shards"] >= 3)
        checks["landmark_discovery"] = (len(final_s["discovered"]) >= 5)
        checks["relic_activation"] = (final_s["relics"] >= 1)

        # Toggle Time-of-Day to Dusk (golden -> dusk in 1 press!)
        page.keyboard.press("KeyT")
        page.wait_for_timeout(140)
        sd = page.evaluate("window.__CINDER__.getState()")
        tod_changed = (sd["tod"] == "dusk")
        checks["complete_all_relics_and_tod"] = (final_s["mode"] == "complete" and final_s["elapsed"] > 8.0 and tod_changed)

        # Wide elevated twilight vista showcasing ALL 4 lit golden sky-beams + Lighthouse beam + campfire!
        page.evaluate("window.__CINDER__.setCamera(36.0, 29.0, 62.0, 0.0, 4.0, -4.0, 54);")
        page.screenshot(path=str(SHOT_DUSK), type="png")
        page.evaluate("window.__CINDER__.clearCamera();")

        # 10) Restart cleanly with R
        page.keyboard.press("KeyR")
        page.wait_for_timeout(150)
        sr = page.evaluate("window.__CINDER__.getState()")
        checks["restart_resets_cleanly"] = (sr["mode"] == "playing" and sr["relics"] == 0 and sr["shards"] == 0 and sr["elapsed"] < 1.0)
        b.close()

    # Build 2x2 contact sheet
    tw, th, pad, bar = 640, 360, 10, 24
    sheet = Image.new("RGB", (tw * 2 + pad * 3, (th + bar) * 2 + pad * 3 + 42), (18, 24, 32))
    d = ImageDraw.Draw(sheet)
    panels = [
        (HERO, "01  Golden-Hour Archipelago Title Vista  (Hub + Lighthouse)"),
        (SHOT_LH, "02  North Ridge — Sun-Dial Lighthouse & Ignited Relic Beam"),
        (SHOT_PIER, "03  East Cove — Sunken Archway Pier, Jetty & Moored Skiff"),
        (SHOT_DUSK, "04  Twilight Dusk — All 4/4 Relics Lit & Voyage Complete"),
    ]
    for i, (pth, lbl) in enumerate(panels):
        if not pth.exists():
            continue
        r, c = divmod(i, 2)
        x = pad + c * (tw + pad)
        y = 36 + pad + r * (th + bar + pad)
        d.rectangle([x, y, x + tw, y + bar - 1], fill=(28, 36, 46))
        d.text((x + 8, y + 6), lbl, fill=(242, 196, 118))
        sheet.paste(Image.open(pth).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS), (x, y + bar))
    d.text((pad, 12), "CINDER & TIDE  |  PlayCanvas 2.25.0 Open-World Explorer  |  Real 4-Biome Voyage 2x2 Sheet", fill=(248, 243, 232))
    sheet.save(SHEET)

    report = {
        "engine": "PlayCanvas 2.25.0 (MIT, offline bundled)",
        "console_errors": len(errs),
        "error_samples": errs[:5],
        "real_ai_elapsed_sec": round(final_s["elapsed"], 2),
        "real_ai_relics": final_s["relics"],
        "real_ai_shards": final_s["shards"],
        "real_ai_discovered": final_s["discovered"],
        "real_ai_recoveries": final_s["recoveries"],
        "tod_after_toggle": sd["tod"],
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
