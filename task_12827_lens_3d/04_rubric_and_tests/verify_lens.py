#!/usr/bin/env python3
"""Automated Headless Chrome WebGL2 QA & 2x2 visual audit capture for VECTRA-50 f/1.4 (task_12827)."""
import hashlib
import json
import pathlib
import sys
from PIL import Image, ImageChops, ImageStat
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
HTML_URL = (ROOT / "03_reference_solution" / "index.html").as_uri()
OUT_DIR = pathlib.Path(__file__).resolve().parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def img_diff(p1, p2):
    a = Image.open(p1).convert("RGB")
    b = Image.open(p2).convert("RGB")
    return round(sum(ImageStat.Stat(ImageChops.difference(a, b)).mean) / 3.0, 2)


def main():
    console_errors = []
    checks = {}
    with sync_playwright() as p:
        args = ["--use-gl=angle", "--use-angle=metal", "--enable-webgl", "--ignore-gpu-blocklist"]
        try:
            browser = p.chromium.launch(headless=True, executable_path=CHROME, args=args)
        except Exception:
            browser = p.chromium.launch(
                headless=True, executable_path=CHROME,
                args=["--use-gl=angle", "--use-angle=swiftshader-webgl", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]
            )
        ctx = browser.new_context(viewport={"width": 1280, "height": 720}, device_scale_factor=1)
        page = ctx.new_page()
        page.on("pageerror", lambda e: console_errors.append(f"PAGEERROR: {e}"))
        page.on("console", lambda m: console_errors.append(f"CONSOLE_{m.type}: {m.text}") if m.type == "error" else None)

        page.goto(HTML_URL, wait_until="load")
        page.wait_for_timeout(350)

        # 1. Hero still (Silver Assembled Gallery)
        hero = OUT_DIR / "hero_still.png"
        page.screenshot(path=str(hero))

        # 2. Determinism check
        page.evaluate("() => window.renderAtTime(1.5)")
        b1 = page.screenshot()
        page.evaluate("() => window.renderAtTime(0.4)")
        page.evaluate("() => window.renderAtTime(1.5)")
        b2 = page.screenshot()
        h1, h2 = hashlib.sha256(b1).hexdigest(), hashlib.sha256(b2).hexdigest()
        checks["F2_deterministic_exact"] = (h1 == h2)

        # 3. Front Optics + 9-blade iris stopped down (f/8) on Black finish
        page.evaluate("() => window.lensApp.setState({view:'optics', finish:'obsidian', stage:'gallery', yaw:0.24, pitch:0.12, dist:11.2, explode:0, aperture:0.78})")
        page.wait_for_timeout(150)
        shot_iris = OUT_DIR / "shot_optics_iris.png"
        page.screenshot(path=str(shot_iris))

        # 4. Exploded Optical Cutaway (Titanium finish, Gallery)
        page.evaluate("() => window.lensApp.setState({view:'exploded', finish:'champagne', stage:'gallery', yaw:1.10, pitch:0.18, dist:16.4, explode:0.92, aperture:0.42})")
        page.wait_for_timeout(150)
        shot_exp = OUT_DIR / "shot_exploded.png"
        page.screenshot(path=str(shot_exp))

        # 5. Obsidian Studio (Black finish, Assembled)
        page.evaluate("() => window.lensApp.setState({view:'assembled', finish:'obsidian', stage:'obsidian', yaw:0.96, pitch:0.20, dist:12.2, explode:0.0, aperture:0.15})")
        page.wait_for_timeout(150)
        shot_dark = OUT_DIR / "shot_obsidian.png"
        page.screenshot(path=str(shot_dark))

        # 6. Clean mode check
        page.goto(HTML_URL + "?clean=1", wait_until="load")
        page.wait_for_timeout(150)
        hud_vis = page.evaluate("() => getComputedStyle(document.getElementById('dock')).display")
        checks["F4_clean_mode_hides_hud"] = (hud_vis == "none")
        browser.close()

    tiles = [Image.open(p).resize((640, 360), Image.Resampling.LANCZOS) for p in (hero, shot_iris, shot_exp, shot_dark)]
    sheet = Image.new("RGB", (1298, 738), (22, 21, 19))
    for i, t in enumerate(tiles):
        sheet.paste(t, (6 + (i % 2) * 646, 6 + (i // 2) * 366))
    sheet.save(OUT_DIR / "contact_sheet_2x2.png")

    diffs = {
        "hero_vs_optics_iris": img_diff(hero, shot_iris),
        "hero_vs_exploded": img_diff(hero, shot_exp),
        "hero_vs_obsidian": img_diff(hero, shot_dark),
    }
    checks["F1_zero_console_errors"] = (len(console_errors) == 0)
    checks["M1_state_diffs_gt_8"] = all(v > 8.0 for v in diffs.values())
    report = {
        "passed": sum(1 for v in checks.values() if v),
        "total": len(checks),
        "checks": checks,
        "diffs": diffs,
        "determinism_sha256_prefix": h1[:16],
        "console_errors": console_errors,
    }
    (OUT_DIR / "verification_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    sys.exit(0 if report["passed"] == report["total"] else 1)


if __name__ == "__main__":
    main()
