# NOIR VAULT — PlayCanvas 2.25.0 3D Stealth Infiltration (`task_16620_playcanvas_stealth`)

Complete, offline-runnable **3D architectural stealth infiltration game** built directly on the unmodified **MIT PlayCanvas Engine v2.25.0** (`02_input_assets/playcanvas.min.js`), featuring **real raycast wall-occluded sentinel vision cones**, decoy coin acoustic lures, a hackable security relay terminal, laser barrier deactivation, relic theft, extraction victory, capture lockdown, and instant restart.

- **Live Interactive Demo (GitHub Pages)**: [Play NOIR VAULT ↗](https://p054007089-ship-it.github.io/papergrid27-visual-tasks/task_16620_playcanvas_stealth/03_reference_solution/index.html)
- **Zero External CDN / Zero Build Step**: Open `03_reference_solution/index.html` directly in any WebGL2 browser.

![NOIR VAULT 2x2 Verification Contact Sheet](./04_rubric_and_tests/contact_sheet_2x2.png)

## Controls & Stealth Loop
- **`WASD` / Arrows**: Move through the moonlit brutalist museum atrium (respects solid concrete wall & pillar collisions).
- **`Shift`**: Crouch-sneak (lower silhouette, quieter approach, slower alert buildup).
- **`Q` / `Space`**: Toss brass decoy coin (parabolic flight + expanding acoustic ripple lures the nearest sentinel within `9.0 m` to investigate).
- **`E`**: Hack East Relay Terminal (drops the triple crimson laser barrier and shifts terminal screen + halo to emerald) / Steal Gold Cipher Relic inside the north vault.
- **`R`**: Instant clean restart (resets player, 3 guards, laser gate, relic, coins, and FX rings).

## Engineering Highlights
- **Real Wall-Occluded 3D Vision Cones**: Dynamic PlayCanvas `pc.Mesh` triangle fans updated every frame via 28 polar raycasts against all solid concrete wall/pillar AABBs — sentinels never see through concrete.
- **3-State Sentinel AI FSM**: `PATROL` (amber cone) → `SUSPICIOUS` (gold investigation of sight/sound) → `ALERT` (crimson pursuit & capture).
- **Procedural Architectural Art & Web Audio**: Canvas-generated wet slate tile albedo/gloss maps, board-formed concrete walls with brass baseboard trims, glass museum vitrines (alabaster & brass sculptures), warm brass wall sconces, dynamic `2048×2048 PCF3` moonlight shadows, ACES tone mapping, and synthesized Web Audio foley.

## Verification & Honest Scope
- **Automated Playwright E2E Suite (`04_rubric_and_tests/verify_stealth.py`)**: **`9 / 9` checks passed**, `0` console/page errors (`5.2 s`):
  - `playcanvas_loaded_title`, `wall_occluded_los`, `coin_lure_suspicious`, `active_laser_blocks`, `terminal_hack_disables_laser`, `relic_stolen`, `extraction_victory`, `restart_resets_cleanly`, `sentinel_capture_works`.
- **Visual Blind Review**: First pass `72 / 100 REJECT` → full v0.4 overhaul → **`89 / 100 PASS`** (`23 / 22 / 22 / 22`, `0` hard defects; see `05_provenance/REVISION_LOG.md`).
- **Honest Disclosed Limitations**: Character rigs use stylized architectural silhouettes (not rigged humanoid skeletons); acoustic decoy wave ring uses a flat translucent disc; terminal screen faces east/angled so hacked green feedback is subtler than the `OFFLINE` HUD badge; automated tests verify deterministic hooks & keyboard inputs (long human free-roam playtesting and external speaker listening remain `NOT_VERIFIED`).

## Directory Layout
```text
task_16620_playcanvas_stealth/
├── 01_brief/commission_brief.md
├── 02_input_assets/ (playcanvas.min.js v2.25.0 MIT, level_layout.json, level_layout.js, level_blueprint.svg)
├── 03_reference_solution/index.html
├── 04_rubric_and_tests/ (rubric.md, verify_stealth.py, verification_report.json, contact_sheet_2x2.png, hero_still.png, shot_*.png)
├── 05_provenance/ (LICENSE_AND_SOURCES.md, PLAYCANVAS_LICENSE.txt, REVISION_LOG.md)
└── MANIFEST.sha256
```

## License
Original game code, level layout, SVG blueprint, procedural textures, synthesized audio, and test suite by **PaperGrid27** under the **MIT License** (explicitly permitting AI model training, fine-tuning, evaluation, and modification). Bundled `playcanvas.min.js` is © PlayCanvas Ltd under the **MIT License** (`05_provenance/PLAYCANVAS_LICENSE.txt`).
