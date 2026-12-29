# IRON BASTION — Sunlit Alpine-Concrete Real-Time Squad Tactics

Zero-CDN, offline **PlayCanvas Engine v2.25.0 (MIT)** 3D real-time tactical game (`task_16587_playcanvas_rts`). Command a 3-specialist squad (**Vanguard-1** Rifleman, **Bastion-2** Shield Bearer, **Lance-3** Marksman) across an alpine concrete crossing with dry cobble riverbed, curving glacial stream, dual steel girder bridges, 6 multi-course sandbag cover embankments, and 3 relay objectives (**ALPHA**, **BRAVO**, **CHARLIE**).

## Live Demo & Media
- **Play Offline / Online**: [`03_reference_solution/index.html`](./03_reference_solution/index.html)
- **2×2 Real Squad Battle Sheet**: [`04_rubric_and_tests/contact_sheet_2x2.png`](./04_rubric_and_tests/contact_sheet_2x2.png)
- **Hero Vista**: [`04_rubric_and_tests/hero_still.png`](./04_rubric_and_tests/hero_still.png)
- **3/4 Flanking Cover Close-Up**: [`04_rubric_and_tests/shot_flank_cover.png`](./04_rubric_and_tests/shot_flank_cover.png)
- **EMP Disruption Assault**: [`04_rubric_and_tests/shot_emp_capture.png`](./04_rubric_and_tests/shot_emp_capture.png)
- **Victory Summary**: [`04_rubric_and_tests/shot_victory.png`](./04_rubric_and_tests/shot_victory.png)

## Controls
- **`1` / `2` / `3`**: Select individual specialist (`Vanguard-1`, `Bastion-2`, `Lance-3`)
- **`4` / `A`**: Select full squad
- **`Click` ground**: Issue tactical waypoint move order (dashed cyan route + destination ring, triangular wedge formation, railing push-out)
- **`F`**: Drop **EMP Disruption Flare** (`2` charges, `3.5s` stun + soft radial halo & spark burst)
- **`R`**: Clean instant restart

## Four-Part Delivery Structure
1. **`01_brief/commission_brief.md`**: Original design & tactical requirements
2. **`02_input_assets/`**: Bundled unmodified MIT `playcanvas.min.js` (v2.25.0), `tactics_map.json`, `tactics_map.js`, `sector_blueprint.svg`
3. **`03_reference_solution/index.html`**: Self-contained offline PlayCanvas HTML5 game + synthesized Web Audio SFX
4. **`04_rubric_and_tests/`**: 1-to-1 binary YES/NO `rubric.md`, automated Playwright verifier `verify_rts.py`, `verification_report.json`, and real battle screenshots
5. **`05_provenance/`**: MIT license, PlayCanvas license, source provenance, and `REVISION_LOG.md`

## Automated & Blind Verification Summary
- **Headless Chrome E2E (`verify_rts.py`)**: **`10 / 10` YES (`0` console/page errors)** — real continuous tactical battle reached **`SECTOR SECURED`** in **`8.65s`** (`3/3` blue surviving, `0/4` hostiles alive, `2/3` relays blue with `CHARLIE` flipping neutral, `1/2` EMP remaining, clean `KeyR` reset).
- **Isolated Blind Visual Review (`visual-aesthetic-judge`)**: **`90 / 100 PASS`** (`23 / 21 / 23 / 23`, `0` blockers; climbed from `75/100 REJECT` after v0.5 overhaul).
- **`NOT_VERIFIED`**: Extended human mouse/keyboard playtesting, frame pacing across non-Metal GPUs, and subjective Web Audio speaker balance.

## License
Original work by **PaperGrid27** under the **MIT License** (PlayCanvas Engine v2.25.0 unmodified under MIT License). Explicit permission granted for AI model training, fine-tuning, evaluation, and modification; zero PII.
