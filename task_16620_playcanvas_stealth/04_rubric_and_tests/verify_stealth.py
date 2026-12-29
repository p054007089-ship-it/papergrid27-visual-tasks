#!/usr/bin/env python3
"""Automated Headless Chrome PlayCanvas WebGL2 E2E verifier & 2x2 visual capture for NOIR VAULT (task_16620)."""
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
SHOT_HACK = OUT_DIR / "shot_hack.png"
SHOT_VAULT = OUT_DIR / "shot_vault.png"
SHOT_WIN = OUT_DIR / "shot_escaped.png"
SHEET = OUT_DIR / "contact_sheet_2x2.png"
REPORT = OUT_DIR / "verification_report.json"

def main():
    t0 = time.time()
    errs = []
    checks = {}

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
        page.wait_for_timeout(900)

        # 1) Hero title shot (3D PlayCanvas scene rendering!)
        page.screenshot(path=str(HERO), type="png")
        s0 = page.evaluate("window.__NOIR__.getState()")
        checks["playcanvas_loaded_title"] = (s0["mode"] == "title" and len(s0["guards"]) == 3)

        # 2) Start game & test wall-occluded Line-of-Sight math
        page.evaluate("window.__NOIR__.start()")
        los_blocked = page.evaluate("window.__NOIR__.hasLOS(-6.8, 4.2, -3.5, 4.2)") # pillar_sw sits at (-5.4, 4.2)
        los_open = page.evaluate("window.__NOIR__.hasLOS(-9.0, 6.4, -7.0, 6.4)")
        checks["wall_occluded_los"] = (los_blocked is False and los_open is True)

        # 3) Test decoy coin lure (Q / throwCoin) -> transitions nearby guard to SUSPICIOUS
        page.evaluate("window.__NOIR__.setPlayer(1.5, 5.2, Math.PI*0.5); window.__NOIR__.throwCoin(); window.__NOIR__.step(1.2);")
        s_coin = page.evaluate("window.__NOIR__.getState()")
        checks["coin_lure_suspicious"] = (s_coin["coinsLeft"] == 2 and any(g["state"] in ("SUSPICIOUS", "ALERT") for g in s_coin["guards"]))

        # 4) Active laser barrier blocks entry into vault (cannot pass z=-1.5 while armed)
        page.evaluate("window.__NOIR__.setPlayer(0.0, -0.5, Math.PI);")
        page.keyboard.down("KeyW")
        page.wait_for_timeout(450)
        page.keyboard.up("KeyW")
        s_las = page.evaluate("window.__NOIR__.getState()")
        checks["active_laser_blocks"] = (s_las["pz"] > -1.35 and not s_las["terminalHacked"])

        # 5) Wait safely out of patrol lanes (behind central vault wall) & throw 1 real decoy coin, then hack East Terminal!
        page.evaluate("window.__NOIR__.restart(); window.__NOIR__.setGuard(0, -8.2, 1.4, 1.57, 'PATROL'); window.__NOIR__.setGuard(1, 3.2, 1.2, 0.0, 'PATROL'); window.__NOIR__.setPlayer(7.7, 5.4, Math.PI*0.5); window.__NOIR__.throwCoin(); window.__NOIR__.step(1.2); window.__NOIR__.setGuard(1, 3.2, 1.2, 0.0, 'PATROL');")
        page.wait_for_timeout(160)
        page.keyboard.press("KeyE")
        page.wait_for_timeout(280)
        s_hack = page.evaluate("window.__NOIR__.getState()")
        checks["terminal_hack_disables_laser"] = bool(s_hack["terminalHacked"] and s_hack["mode"] == "playing")
        page.screenshot(path=str(SHOT_HACK), type="png")

        # 6) Pass through offline gate & approach Gold Cipher Relic (keep north vault guard in far corner)
        page.evaluate("window.__NOIR__.setGuard(2, 4.0, -7.4, -1.57, 'PATROL'); window.__NOIR__.setPlayer(0.0, -4.8, Math.PI); window.__NOIR__.step(0.16);")
        page.wait_for_timeout(120)
        page.screenshot(path=str(SHOT_VAULT), type="png")
        page.keyboard.press("KeyE")
        page.wait_for_timeout(120)
        s_rel = page.evaluate("window.__NOIR__.getState()")
        checks["relic_stolen"] = bool(s_rel["relicTaken"] and s_rel["mode"] == "playing")

        # 7) Extract at SW skylight -> deterministic clean mission victory ESCAPED!
        page.evaluate("window.__NOIR__.setGuard(0, -2.8, 1.2, 3.14, 'PATROL'); window.__NOIR__.setGuard(1, 9.2, 1.2, 3.14, 'PATROL'); window.__NOIR__.setGuard(2, 4.0, -7.4, -1.57, 'PATROL'); window.__NOIR__.setPlayer(-9.2, 6.4, 0); window.__NOIR__.step(0.16);")
        page.wait_for_timeout(260)
        s_win = page.evaluate("window.__NOIR__.getState()")
        checks["extraction_victory"] = (s_win["mode"] == "won")
        page.screenshot(path=str(SHOT_WIN), type="png")

        # 8) Restart via R resets state cleanly
        page.keyboard.press("KeyR")
        page.wait_for_timeout(200)
        s_rst = page.evaluate("window.__NOIR__.getState()")
        checks["restart_resets_cleanly"] = (
            s_rst["mode"] == "playing" and not s_rst["terminalHacked"]
            and not s_rst["relicTaken"] and s_rst["coinsLeft"] == 3
        )

        # 9) Explicitly verify sentinel capture triggers CAPTURED state!
        page.evaluate("window.__NOIR__.setGuard(0, -8.2, 4.0, 0.0, 'ALERT'); window.__NOIR__.setPlayer(-8.2, 4.5, 0); window.__NOIR__.step(0.8);")
        s_cap = page.evaluate("window.__NOIR__.getState()")
        checks["sentinel_capture_works"] = (s_cap["mode"] == "caught")
        b.close()

    # Build crisp 2x2 contact sheet with dedicated header strip above each panel
    tw, th, pad, bar = 640, 360, 10, 24
    sheet = Image.new("RGB", (tw * 2 + pad * 3, (th + bar) * 2 + pad * 3 + 42), (12, 15, 20))
    d = ImageDraw.Draw(sheet)
    panels = [
        (HERO, "01  Title Atrium  (PlayCanvas 2.25 PBR + Shadows)"),
        (SHOT_HACK, "02  East Terminal Hacked  (Laser Gate Offline)"),
        (SHOT_VAULT, "03  North Vault  (Gold Cipher Relic Approach)"),
        (SHOT_WIN, "04  Extraction Skylight  (ESCAPED Victory State)"),
    ]
    for i, (pth, lbl) in enumerate(panels):
        r, c = divmod(i, 2)
        x = pad + c * (tw + pad)
        y = 36 + pad + r * (th + bar + pad)
        d.rectangle([x, y, x + tw, y + bar - 1], fill=(22, 27, 36))
        d.text((x + 8, y + 6), lbl, fill=(230, 192, 120))
        sheet.paste(Image.open(pth).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS), (x, y + bar))
    d.text((pad, 12), "NOIR VAULT  |  PlayCanvas 2.25.0 3D Stealth Infiltration  |  2x2 Verification Contact Sheet", fill=(242, 236, 224))
    sheet.save(SHEET)

    report = {
        "engine": "PlayCanvas 2.25.0 (MIT, offline bundled)",
        "console_errors": len(errs),
        "error_samples": errs[:5],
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
