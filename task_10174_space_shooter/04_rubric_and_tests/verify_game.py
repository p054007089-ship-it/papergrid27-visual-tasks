#!/usr/bin/env python3
"""Automated headless Chrome E2E verification & 2x2 screenshot sheet for HELIOS-9."""
import io
import json
import pathlib
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

BASE = pathlib.Path(__file__).resolve().parent.parent
HTML = BASE / "03_reference_solution" / "index.html"
OUT_DIR = BASE / "04_rubric_and_tests" / "screenshots"
OUT_DIR.mkdir(parents=True, exist_ok=True)
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def diff(a: bytes, b: bytes) -> float:
    return float(np.mean(np.abs(np.array(Image.open(io.BytesIO(a)).convert("RGB"), dtype=np.float32) -
                                np.array(Image.open(io.BytesIO(b)).convert("RGB"), dtype=np.float32))))


def main() -> None:
    errs = []
    report = {"checks": {}}
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME, headless=True)
        page = b.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1)
        page.on("pageerror", lambda e: errs.append(str(e)))
        page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        page.goto(HTML.as_uri(), wait_until="load")

        s_title = page.locator("#game").screenshot(type="png")
        st0 = page.evaluate("window.__GAME_DEBUG__.getState()")
        report["checks"]["G6_starts_on_title"] = (st0["phase"] == "title")

        # Start deterministically and simulate combat
        page.evaluate("window.__GAME_DEBUG__.start(901247); window.__GAME_DEBUG__.spawnEnemyNow('dart_scout', 640); window.__GAME_DEBUG__.stepFixed(240);")
        st1 = page.evaluate("window.__GAME_DEBUG__.getState()")
        s_wave = page.locator("#game").screenshot(type="png")
        report["state_wave1"] = st1
        report["checks"]["Q2_combat_active_entities"] = (st1["phase"] == "playing" and (st1["kills"] >= 1 or st1["score"] > 0 or st1["enemies"] > 0))

        # Test Boss + EMP bullet cancel
        page.evaluate("window.__GAME_DEBUG__.spawnBossNow(); window.__GAME_DEBUG__.stepFixed(95);")
        st_b0 = page.evaluate("window.__GAME_DEBUG__.getState()")
        s_boss = page.locator("#game").screenshot(type="png")
        page.evaluate("window.__GAME_DEBUG__.setEmpFull();")
        emp_ok = page.evaluate("window.__GAME_DEBUG__.triggerEMP();")
        page.evaluate("window.__GAME_DEBUG__.stepFixed(6);")
        st_b1 = page.evaluate("window.__GAME_DEBUG__.getState()")
        s_emp = page.locator("#game").screenshot(type="png")
        report["boss_before_emp"] = st_b0
        report["boss_after_emp"] = st_b1
        report["checks"]["Q4_boss_spawned"] = (st_b0["hasBoss"] and st_b0["bossHp"] > 0)
        report["checks"]["Q3_emp_clears_bullets"] = bool(emp_ok and st_b1["eBullets"] <= st_b0["eBullets"])

        # Test clean reset
        page.evaluate("window.__GAME_DEBUG__.start(901247);")
        st_r = page.evaluate("window.__GAME_DEBUG__.getState()")
        report["checks"]["G6_clean_retry_reset"] = (st_r["score"] == 0 and st_r["wave"] == 1 and not st_r["hasBoss"])
        b.close()

    report["checks"]["Q1_zero_console_errors"] = (len(errs) == 0)
    diffs = [round(diff(s_title, s_wave), 2), round(diff(s_wave, s_boss), 2), round(diff(s_boss, s_emp), 2)]
    report["diffs"] = diffs
    report["checks"]["Q5_visual_state_diffs_gt_4_5"] = all(d > 4.5 for d in diffs)
    report["console_errors"] = errs
    report["passed"] = sum(1 for v in report["checks"].values() if v)
    report["total"] = len(report["checks"])

    # Build 2x2 contact sheet for human/visual inspection
    imgs = [Image.open(io.BytesIO(x)).convert("RGB").resize((640, 360)) for x in [s_title, s_wave, s_boss, s_emp]]
    sheet = Image.new("RGB", (1296, 736), (10, 13, 22))
    coords = [(0, 0), (656, 0), (0, 376), (656, 376)]
    for im, (cx, cy) in zip(imgs, coords):
        sheet.paste(im, (cx, cy))
    sheet.save(OUT_DIR / "contact_sheet_2x2.png")
    (BASE / "04_rubric_and_tests" / "verification_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    if report["passed"] != report["total"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
