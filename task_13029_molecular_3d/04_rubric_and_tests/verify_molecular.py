#!/usr/bin/env python3
"""Automated Headless Chrome WebGL2 verification & visual audit capture for HELIX-B (task_13029)."""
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
        # Use Metal on macOS if available; fallback automatically to SwiftShader WebGL2
        args = ["--use-gl=angle", "--use-angle=metal", "--enable-webgl", "--ignore-gpu-blocklist"]
        try:
            browser = p.chromium.launch(headless=True, executable_path=CHROME, args=args)
        except Exception:
            browser = p.chromium.launch(
                headless=True,
                executable_path=CHROME,
                args=["--use-gl=angle", "--use-angle=swiftshader-webgl", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"],
            )
        ctx = browser.new_context(viewport={"width": 1280, "height": 720}, device_scale_factor=1)
        page = ctx.new_page()
        page.on("pageerror", lambda e: console_errors.append(f"PAGEERROR: {e}"))
        page.on("console", lambda m: console_errors.append(f"CONSOLE_{m.type}: {m.text}") if m.type == "error" else None)

        page.goto(HTML_URL, wait_until="load")
        page.wait_for_timeout(450)

        # 1. Hero still (B-DNA Ribbon + Gallery)
        page.evaluate("() => { window.molecularApp.setCamera(0.42, 0.14, 88.0); }")
        page.wait_for_timeout(150)
        hero = OUT_DIR / "hero_still.png"
        page.screenshot(path=str(hero))

        # 2. Determinism check via renderAtTime(2.0)
        page.evaluate("() => window.renderAtTime(2.0)")
        page.wait_for_timeout(60)
        b1 = page.screenshot()
        page.evaluate("() => window.renderAtTime(0.5)")
        page.wait_for_timeout(60)
        page.evaluate("() => window.renderAtTime(2.0)")
        page.wait_for_timeout(60)
        b2 = page.screenshot()
        h1, h2 = hashlib.sha256(b1).hexdigest(), hashlib.sha256(b2).hexdigest()
        checks["F2_deterministic_exact"] = (h1 == h2)

        # 3. H-Bonds + Obsidian + Distance Caliper measuring real G≡C pair
        hb_pair = page.evaluate("""() => {
          const data = JSON.parse(document.getElementById('mol-data').textContent);
          const bdna = data.molecules[0];
          const mid_ats = bdna.hbonds.filter(h => h[2].includes('A-T') || h[2].includes('T-A'));
          const pair = mid_ats[Math.floor(mid_ats.length / 2)];
          window.molecularApp.setStage('obsidian');
          window.molecularApp.setMode('hbonds');
          window.molecularApp.setCamera(0.68, 0.10, 80.0);
          window.molecularApp.measurePair(pair[0], pair[1]);
          return pair;
        }""")
        page.wait_for_timeout(320)
        shot_hb = OUT_DIR / "shot_hbonds.png"
        page.screenshot(path=str(shot_hb))

        # 4. Caffeine Ball & Stick (Gallery)
        page.evaluate("""() => {
          window.molecularApp.setSpecimen('caffeine');
          window.molecularApp.setStage('gallery');
          window.molecularApp.setMode('ball');
          window.molecularApp.setCamera(0.32, 0.36, 16.5);
          window.molecularApp.selectAtom(0);
        }""")
        page.wait_for_timeout(320)
        shot_caf = OUT_DIR / "shot_caffeine.png"
        page.screenshot(path=str(shot_caf))

        # 5. ATP Ball & Stick (Obsidian)
        page.evaluate("""() => {
          window.molecularApp.setSpecimen('atp');
          window.molecularApp.setStage('obsidian');
          window.molecularApp.setMode('ball');
          window.molecularApp.setCamera(0.24, 0.30, 29.0);
        }""")
        page.wait_for_timeout(320)
        shot_atp = OUT_DIR / "shot_atp.png"
        page.screenshot(path=str(shot_atp))

        # 6. CPK Space-Filling mode diff check
        page.evaluate("""() => {
          window.molecularApp.setSpecimen('bdna');
          window.molecularApp.setStage('gallery');
          window.molecularApp.setMode('cpk');
          window.molecularApp.setCamera(0.42, 0.14, 88.0);
        }""")
        page.wait_for_timeout(320)
        shot_cpk = OUT_DIR / "shot_cpk.png"
        page.screenshot(path=str(shot_cpk))

        # 7. Clean mode hides HUD
        page.goto(HTML_URL + "?clean=1", wait_until="load")
        page.wait_for_timeout(200)
        hud_vis = page.evaluate("() => getComputedStyle(document.getElementById('dock')).display")
        checks["F4_clean_mode_hides_hud"] = (hud_vis == "none")

        browser.close()

    # Build 2x2 audit contact sheet
    tiles = [Image.open(p).resize((640, 360), Image.Resampling.LANCZOS) for p in (hero, shot_hb, shot_caf, shot_atp)]
    sheet = Image.new("RGB", (1298, 738), (22, 21, 19))
    for i, t in enumerate(tiles):
        sheet.paste(t, (6 + (i % 2) * 646, 6 + (i // 2) * 366))
    sheet_path = OUT_DIR / "contact_sheet_2x2.png"
    sheet.save(sheet_path)

    diffs = {
        "hero_vs_hbonds": img_diff(hero, shot_hb),
        "hero_vs_cpk": img_diff(hero, shot_cpk),
        "hero_vs_caffeine": img_diff(hero, shot_caf),
        "caffeine_vs_atp": img_diff(shot_caf, shot_atp),
    }
    checks["F1_zero_console_errors"] = (len(console_errors) == 0)
    checks["M1_mode_diff_gt_6"] = (diffs["hero_vs_cpk"] > 6.0 and diffs["hero_vs_hbonds"] > 6.0)
    checks["M2_specimen_diff_gt_10"] = (diffs["hero_vs_caffeine"] > 10.0 and diffs["caffeine_vs_atp"] > 10.0)

    report = {
        "passed": sum(1 for v in checks.values() if v),
        "total": len(checks),
        "checks": checks,
        "diffs": diffs,
        "determinism_sha256_prefix": h1[:16],
        "hbond_measured_pair": hb_pair,
        "console_errors": console_errors,
    }
    (OUT_DIR / "verification_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    sys.exit(0 if report["passed"] == report["total"] else 1)


if __name__ == "__main__":
    main()
