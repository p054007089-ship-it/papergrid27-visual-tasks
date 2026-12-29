# SOLAR STRIDE — PlayCanvas 2.25.0 3D Parkour Racer (`task_16617_playcanvas_parkour`)

Complete, offline-runnable **daylight brutalist rooftop 3D parkour speedrun game** built directly on the unmodified **MIT PlayCanvas Engine v2.25.0** (`02_input_assets/playcanvas.min.js`), featuring coyote-time + buffered jumping, air double-jump vault boost, low power-sliding beneath hazard beams, cyan chevron boost strips, brass spring jump pads, lateral moving sky-bridge, 7 checkpoint gates with fall respawn, ghost pacer (`14.5 m/s`), and `S/A/B` medal timing.

- **Live Interactive Demo (GitHub Pages)**: [Play SOLAR STRIDE ↗](https://p054007089-ship-it.github.io/papergrid27-visual-tasks/task_16617_playcanvas_parkour/03_reference_solution/index.html)
- **Zero External CDN / Zero Build Step**: Open `03_reference_solution/index.html` directly in any WebGL2 browser.

![SOLAR STRIDE 2x2 Verification Contact Sheet](./04_rubric_and_tests/contact_sheet_2x2.png)

## Controls & Parkour Flow
- **`A` / `D` (or Left / Right)**: Lane steering across elevated rooftops & moving sky-bridges.
- **`W` / `S` (or Up / Down)**: Pace boost / brake control.
- **`Space`**: Jump (with `0.13s` coyote time & `0.14s` jump buffer) — tap again mid-air for a **vault double-jump boost**.
- **`Shift` / `C`**: Low power-slide beneath red-white hazard beams without losing Flow combo speed.
- **`R`**: Instant clean restart from `00.00s`.

## Verification & Honest Scope
- **Automated Playwright E2E Suite (`04_rubric_and_tests/verify_parkour.py`)**: **`10 / 10` checks passed**, `0` console errors (`playcanvas_loaded_title`, `steering_moves_runner`, `jump_and_double_jump`, `boost_accelerates_speed`, `upright_hits_barrier`, `slide_clears_barrier`, `jump_pad_launches`, `checkpoint_and_fall_respawn`, `finish_victory_medal`, `restart_resets_cleanly`). Real continuous pure-keyboard AI playthrough completes all `7/7` checkpoints in **`12.86s` (`MEDAL S`, `3.31s` ahead of ghost, peak `21.3 m/s`, `6` boosts, `0` stumbles, `0` falls)**.
- **Visual Blind Review**: **`89 / 100 PASS`** (`21/23/24/21`, `0` blockers — climbed `55 REJECT → 83 PASS → 89 PASS`, recorded in `05_provenance/REVISION_LOG.md`).
- **Honest Disclosed Limitations**: Character rig uses stylized minimalist geometry (not skeletal skinning); extended vermilion shoe briefly aligns hue-wise over the red guide line during slides; finish arch uprights crop above frame at close finish angle; extended human playtesting & external speaker listening remain `NOT_VERIFIED`.

## Directory Layout
```text
task_16617_playcanvas_parkour/
├── 01_brief/commission_brief.md
├── 02_input_assets/ (playcanvas.min.js v2.25.0 MIT, course_layout.json, course_layout.js, course_blueprint.svg)
├── 03_reference_solution/index.html
├── 04_rubric_and_tests/ (rubric.md, verify_parkour.py, verification_report.json, contact_sheet_2x2.png, hero_still.png, shot_*.png)
├── 05_provenance/ (LICENSE_AND_SOURCES.md, PLAYCANVAS_LICENSE.txt, REVISION_LOG.md)
└── MANIFEST.sha256
```

## License
Original code, course layout, SVG blueprint, procedural textures, synthesized audio, and test suite by **PaperGrid27** under the **MIT License** (explicitly permitting AI model training, fine-tuning, evaluation, and modification). Bundled `playcanvas.min.js` is © PlayCanvas Ltd under the **MIT License** (`05_provenance/PLAYCANVAS_LICENSE.txt`).
