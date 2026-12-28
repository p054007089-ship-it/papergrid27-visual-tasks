#!/usr/bin/env python3
"""Automated headless Chrome verification & 2x2 mode sheet for ATELIER CLOTH."""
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

        # 1. Stability over 240 steps including gusty wind
        page.evaluate("window.__CLOTH_DEBUG__.setWind(1.6); window.__CLOTH_DEBUG__.stepFixed(240);")
        m_weave = page.evaluate("window.__CLOTH_DEBUG__.getMetrics()")
        s_weave = page.locator("#c").screenshot(type="png")

        # 2. Strain heatmap view
        page.evaluate("window.__CLOTH_DEBUG__.setMode('strain');")
        s_strain = page.locator("#c").screenshot(type="png")

        # 3. Structural mesh wire view
        page.evaluate("window.__CLOTH_DEBUG__.setMode('wire');")
        s_wire = page.locator("#c").screenshot(type="png")

        # 4. Tear test back in weave view
        page.evaluate("window.__CLOTH_DEBUG__.setMode('weave');")
        cut = page.evaluate("window.__CLOTH_DEBUG__.tearAt(460, 260, 46);")
        page.evaluate("window.__CLOTH_DEBUG__.stepFixed(90);")
        m_torn = page.evaluate("window.__CLOTH_DEBUG__.getMetrics()")
        s_torn = page.locator("#c").screenshot(type="png")

        # 5. Reset check
        page.evaluate("window.__CLOTH_DEBUG__.reset();")
        m_rst = page.evaluate("window.__CLOTH_DEBUG__.getMetrics()")
        b.close()

    report["metrics_weave"] = m_weave
    report["metrics_torn"] = m_torn
    report["metrics_reset"] = m_rst
    report["checks"]["Q1_zero_console_errors"] = (len(errs) == 0)
    report["checks"]["Q2_all_nodes_finite"] = bool(m_weave["allFinite"] and m_torn["allFinite"])
    report["checks"]["Q3_bounded_stretch_and_coords"] = (m_weave["maxStretchPct"] < 80.0 and m_weave["maxCoord"] < 1400)
    report["checks"]["Q4_tear_removes_links"] = (cut > 0 and m_torn["tornCount"] > 0 and m_torn["activeLinks"] < m_weave["activeLinks"])
    report["checks"]["P6_reset_restores_all"] = (m_rst["tornCount"] == 0 and m_rst["activeLinks"] > m_torn["activeLinks"])
    diffs = [round(diff(s_weave, s_strain), 2), round(diff(s_strain, s_wire), 2), round(diff(s_weave, s_torn), 2)]
    report["diffs"] = diffs
    report["checks"]["Q5_mode_visual_diffs_gt_4"] = all(d > 4.0 for d in diffs)
    report["console_errors"] = errs
    report["passed"] = sum(1 for v in report["checks"].values() if v)
    report["total"] = len(report["checks"])

    imgs = [Image.open(io.BytesIO(x)).convert("RGB").resize((640, 360)) for x in [s_weave, s_strain, s_wire, s_torn]]
    sheet = Image.new("RGB", (1296, 736), (30, 26, 22))
    for im, (cx, cy) in zip(imgs, [(0, 0), (656, 0), (0, 376), (656, 376)]):
        sheet.paste(im, (cx, cy))
    sheet.save(OUT_DIR / "contact_sheet_2x2.png")
    (BASE / "04_rubric_and_tests" / "verification_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    if report["passed"] != report["total"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
