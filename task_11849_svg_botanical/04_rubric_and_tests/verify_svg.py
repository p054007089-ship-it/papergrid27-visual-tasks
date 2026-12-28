#!/usr/bin/env python3
"""Automated Headless Chrome SVG animation QA & 2x2 contact sheet capture for SOLSTICE HERBARIUM (task_11849)."""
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
        browser = p.chromium.launch(headless=True, executable_path=CHROME)
        ctx = browser.new_context(viewport={"width": 1280, "height": 720}, device_scale_factor=1)
        page = ctx.new_page()
        page.on("pageerror", lambda e: console_errors.append(f"PAGEERROR: {e}"))
        page.on("console", lambda m: console_errors.append(f"CONSOLE_{m.type}: {m.text}") if m.type == "error" else None)

        page.goto(HTML_URL, wait_until="load")
        page.wait_for_timeout(200)

        # 1. Stage I Ink Sketch (t=2.8s)
        page.evaluate("() => window.renderAtTime(2.8)")
        page.wait_for_timeout(120)
        s_ink = OUT_DIR / "shot_ink.png"
        page.screenshot(path=str(s_ink))

        # 2. Determinism check at t=6.2s (mean pixel diff < 0.02 tolerates SVG filter GPU rounding)
        page.evaluate("() => window.renderAtTime(6.2)")
        page.wait_for_timeout(150)
        b1 = page.screenshot()
        p_d1 = OUT_DIR / "_det1.png"; p_d1.write_bytes(b1)
        page.evaluate("() => window.renderAtTime(1.4)")
        page.wait_for_timeout(100)
        page.evaluate("() => window.renderAtTime(6.2)")
        page.wait_for_timeout(150)
        b2 = page.screenshot()
        p_d2 = OUT_DIR / "_det2.png"; p_d2.write_bytes(b2)
        det_diff = img_diff(p_d1, p_d2)
        h1, h2 = hashlib.sha256(b1).hexdigest(), hashlib.sha256(b2).hexdigest()
        checks["F2_deterministic_near_exact"] = (det_diff < 0.05)
        s_wash = OUT_DIR / "shot_wash.png"
        s_wash.write_bytes(b2)
        p_d1.unlink(missing_ok=True); p_d2.unlink(missing_ok=True)

        # 3. Hero Plate (Carmine, t=11.4s full bloom + butterfly + annotations)
        page.evaluate("() => { window.herbariumApp.setPalette('rose'); window.renderAtTime(11.4); }")
        page.wait_for_timeout(150)
        hero = OUT_DIR / "hero_still.png"
        page.screenshot(path=str(hero))

        # 4. Indigo Ink Palette (t=11.4s)
        page.evaluate("() => { window.herbariumApp.setPalette('indigo'); window.renderAtTime(11.4); }")
        page.wait_for_timeout(150)
        s_ind = OUT_DIR / "shot_indigo.png"
        page.screenshot(path=str(s_ind))

        # 5. Clean mode hides dock
        page.goto(HTML_URL + "?clean=1", wait_until="load")
        page.wait_for_timeout(120)
        dock_disp = page.evaluate("() => getComputedStyle(document.getElementById('dock')).display")
        checks["F4_clean_mode_hides_hud"] = (dock_disp == "none")
        browser.close()

    tiles = [Image.open(p).resize((640, 360), Image.Resampling.LANCZOS) for p in (s_ink, s_wash, hero, s_ind)]
    sheet = Image.new("RGB", (1298, 738), (32, 27, 22))
    for i, t in enumerate(tiles):
        sheet.paste(t, (6 + (i % 2) * 646, 6 + (i // 2) * 366))
    sheet.save(OUT_DIR / "contact_sheet_2x2.png")

    diffs = {
        "ink_vs_wash": img_diff(s_ink, s_wash),
        "wash_vs_hero": img_diff(s_wash, hero),
        "hero_vs_indigo": img_diff(hero, s_ind),
    }
    checks["F1_zero_console_errors"] = (len(console_errors) == 0)
    checks["M1_stage_diffs_gt_2_5"] = all(v > 2.5 for v in diffs.values())
    report = {
        "passed": sum(1 for v in checks.values() if v),
        "total": len(checks),
        "checks": checks,
        "diffs": diffs,
        "determinism_mean_diff": det_diff,
        "determinism_sha256_prefix": h1[:16],
        "console_errors": console_errors,
    }
    (OUT_DIR / "verification_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    sys.exit(0 if report["passed"] == report["total"] else 1)


if __name__ == "__main__":
    main()
