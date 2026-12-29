#!/usr/bin/env python3
"""Deterministic Headless Chrome PlayCanvas 2.25 E2E verifier + REAL CONTINUOUS 3-phase boss battle for AETHER LOTUS."""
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
SHOT_P1 = OUT_DIR / "shot_phase1_focus.png"
SHOT_BOMB = OUT_DIR / "shot_bomb_cancel.png"
SHOT_WIN = OUT_DIR / "shot_victory.png"
SHEET = OUT_DIR / "contact_sheet_2x2.png"
REPORT = OUT_DIR / "verification_report.json"

def main():
    t0 = time.time()
    errs = []
    checks = {}
    for stale in (HERO, SHOT_P1, SHOT_BOMB, SHOT_WIN, SHEET):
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
        page.wait_for_timeout(700)

        # 1) Title hero shot (live glowing lotus spiral behind glass!)
        page.screenshot(path=str(HERO), type="png")
        s0 = page.evaluate("window.__AETHER__.getState()")
        checks["playcanvas_loaded_title"] = (s0["mode"] == "title" and s0["enemyBullets"] >= 20)

        # 2) Movement & circular arena clamp
        page.evaluate("window.__AETHER__.start()")
        p0 = page.evaluate("window.__AETHER__.getState()")
        page.keyboard.down("KeyD")
        page.evaluate("window.__AETHER__.step(2.0)")
        page.keyboard.up("KeyD")
        p1 = page.evaluate("window.__AETHER__.getState()")
        checks["movement_and_arena_clamp"] = (p1["px"] > p0["px"] + 4.0 and math.hypot(p1["px"], p1["pz"]) <= 17.51)

        # 3) Focus mode slows speed & reveals hitbox ring
        page.evaluate("window.__AETHER__.restart()")
        page.keyboard.down("KeyD")
        page.evaluate("window.__AETHER__.step(0.1)")
        s_norm = page.evaluate("window.__AETHER__.getState()")
        page.keyboard.down("ShiftLeft")
        page.evaluate("window.__AETHER__.step(0.1)")
        s_foc = page.evaluate("window.__AETHER__.getState()")
        page.keyboard.up("ShiftLeft")
        page.keyboard.up("KeyD")
        checks["focus_mode_hitbox"] = (s_foc["focus"] is True and s_foc["speed"] < s_norm["speed"] * 0.7)

        # 4) Unit test: Direct hit decrements shield & activates iframes
        page.evaluate("window.__AETHER__.restart()")
        page.evaluate("window.__AETHER__.spawnTestBullet(0.0, 10.5, 0, 0); window.__AETHER__.step(0.05);")
        sh = page.evaluate("window.__AETHER__.getState()")
        checks["hit_shield_and_iframes"] = (sh["shields"] == 2 and sh["iframes"] > 1.0)

        # 5) REAL CONTINUOUS 3-PHASE BOSS BATTLE (pure keyboard tracking + micro-dodge + 2 tactical bombs!)
        page.evaluate("window.__AETHER__.restart()")
        page.wait_for_timeout(120)
        captured_p1 = False
        captured_bomb = False
        used_bomb_1 = False
        used_bomb_2 = False
        keys = {"KeyA": False, "KeyD": False, "ShiftLeft": False}

        def set_k(k, down):
            if keys[k] != down:
                keys[k] = down
                if down: page.keyboard.down(k)
                else: page.keyboard.up(k)

        for tick in range(1800):
            s = page.evaluate("window.__AETHER__.getState()")
            if s["mode"] != "playing":
                break
            # Track boss X cleanly to keep twin jade beams locked onto boss!
            dx = s["bossX"] - s["px"]
            # Gentle sinusoidal micro-weave while focused
            weave = math.sin(tick * 0.08) * 1.4
            tx = max(-7.5, min(7.5, s["bossX"] + weave))
            set_k("KeyD", s["px"] < tx - 0.35)
            set_k("KeyA", s["px"] > tx + 0.35)
            set_k("ShiftLeft", s["elapsed"] > 1.5 and s["elapsed"] < 4.5)

            page.evaluate("window.__AETHER__.step(0.016)")
            s = page.evaluate("window.__AETHER__.getState()")

            # Capture Phase 1 Focus shot (active lotus spiral + cyan hitbox & graze rings!)
            if not captured_p1 and s["elapsed"] >= 2.8 and s["enemyBullets"] >= 24:
                captured_p1 = True
                page.screenshot(path=str(SHOT_P1), type="png")

            # Trigger tactical Kintsugi Bomb in Phase 2 when curtain fills arena!
            if not used_bomb_1 and s["bossPhase"] >= 2 and s["enemyBullets"] >= 28:
                used_bomb_1 = True
                page.keyboard.press("KeyX")
                page.evaluate("window.__AETHER__.step(0.16)")
                captured_bomb = True
                page.screenshot(path=str(SHOT_BOMB), type="png")
            # Second bomb in Phase 3 to finish dramatically!
            if not used_bomb_2 and s["bossPhase"] == 3 and s["bossHp"] < 150:
                used_bomb_2 = True
                page.keyboard.press("KeyX")

        for k in keys: set_k(k, False)
        final_s = page.evaluate("window.__AETHER__.getState()")
        if final_s["mode"] == "victory":
            page.wait_for_timeout(120)
            page.screenshot(path=str(SHOT_WIN), type="png")
        elif final_s["mode"] == "defeat":
            page.screenshot(path=str(SHOT_WIN), type="png")

        checks["player_fire_damages_boss"] = (final_s["bossHp"] < 1200)
        checks["enemy_curtains_spawn"] = (captured_p1 is True)
        checks["graze_registers_bonus"] = (final_s["grazes"] >= 1 and final_s["mult"] > 1.0)
        checks["bomb_cancels_bullets"] = (captured_bomb is True and final_s["cancels"] >= 5 and final_s["bombs"] <= 2)
        checks["three_phase_boss_victory"] = (final_s["mode"] == "victory" and final_s["elapsed"] > 8.0)

        # 10) Restart cleanly (read state synchronously right after KeyR)
        sr = page.evaluate("""() => {
            window.dispatchEvent(new KeyboardEvent('keydown', { code: 'KeyR' }));
            return window.__AETHER__.getState();
        }""")
        checks["restart_resets_cleanly"] = (sr["mode"] == "playing" and sr["bossHp"] == 2200 and sr["shields"] == 3 and sr["bombs"] == 3 and sr["enemyBullets"] == 0)
        b.close()

    # Build 2x2 contact sheet
    tw, th, pad, bar = 640, 360, 10, 24
    sheet = Image.new("RGB", (tw * 2 + pad * 3, (th + bar) * 2 + pad * 3 + 42), (12, 16, 26))
    d = ImageDraw.Draw(sheet)
    panels = [
        (HERO, "01  Moonlit Kintsugi Sanctuary Title  (Live Spiral Demo)"),
        (SHOT_P1, "02  Phase I Dual Lotus Spiral  (Focus Hitbox + Twin Jade)"),
        (SHOT_BOMB, "03  Phase II Curtain + Kintsugi Bomb Bullet-Cancel Ring"),
        (SHOT_WIN, "04  Stage Clear  (3-Phase Real Battle Victory Summary)"),
    ]
    for i, (pth, lbl) in enumerate(panels):
        if not pth.exists(): continue
        r, c = divmod(i, 2)
        x = pad + c * (tw + pad)
        y = 36 + pad + r * (th + bar + pad)
        d.rectangle([x, y, x + tw, y + bar - 1], fill=(22, 28, 42))
        d.text((x + 8, y + 6), lbl, fill=(228, 184, 92))
        sheet.paste(Image.open(pth).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS), (x, y + bar))
    d.text((pad, 12), "AETHER LOTUS  |  PlayCanvas 2.25.0 3D Bullet-Hell Arena  |  Real 3-Phase Boss 2x2 Sheet", fill=(244, 238, 226))
    sheet.save(SHEET)

    report = {
        "engine": "PlayCanvas 2.25.0 (MIT, offline bundled)",
        "console_errors": len(errs),
        "error_samples": errs[:5],
        "real_ai_mode": final_s["mode"],
        "real_ai_elapsed_sec": round(final_s["elapsed"], 2),
        "real_ai_boss_phase": final_s["bossPhase"],
        "real_ai_score": final_s["score"],
        "real_ai_mult": final_s["mult"],
        "real_ai_grazes": final_s["grazes"],
        "real_ai_cancels": final_s["cancels"],
        "real_ai_shields_left": final_s["shields"],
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
