# CINDER & TIDE — PlayCanvas 2.25.0 3D Open-World Explorer (`task_16628_playcanvas_openworld`)

Complete, offline-runnable **golden-hour Mediterranean archipelago 3D open-world exploration game** built directly on the unmodified **MIT PlayCanvas Engine v2.25.0** (`02_input_assets/playcanvas.min.js`). Roam a continuous `140m × 140m` heightfield world featuring **4 visually distinct landmark biomes** linked by coastal stone causeways: **Sun-Dial Lighthouse (N)**, **Sunken Archway Pier & Sailboat (E)**, **Basalt Standing Stones (S)**, and **Terraced Olive Ruins (W)** radiating from **Wayfarer's Camp (Hub)**.

- **Live Interactive Demo (GitHub Pages)**: [Play CINDER & TIDE ↗](https://p054007089-ship-it.github.io/papergrid27-visual-tasks/task_16628_playcanvas_openworld/03_reference_solution/index.html)
- **Zero External CDN / Zero Build Step**: Open `03_reference_solution/index.html` directly in any WebGL2 browser.

![CINDER & TIDE 2x2 Verification Contact Sheet](./04_rubric_and_tests/contact_sheet_2x2.png)

## Controls & Exploration Features
- **`WASD` / Arrows**: Free 360° open-world movement across heightfield terrain & timber pier.
- **`Shift`**: Sprint · **`Space`**: Jump · **`Q` / `E` or mouse drag**: Orbit camera.
- **`F`**: Ignite nearby Wayfinder Relic beacon (`0/4 → 4/4`, soft amber sky-beam + lore card).
- **`T`**: Cycle dynamic lighting presets (`Golden Hour` / `Crisp Morning` / `Twilight Dusk`).
- **`M`**: Toggle circular vector minimap · **`R`**: Clean instant restart.

## Verification & Honest Scope
- **Automated Playwright E2E Suite (`04_rubric_and_tests/verify_openworld.py`)**: **`10 / 10` checks passed**, `0` console errors (`playcanvas_loaded_title`, `free_movement_wasd`, `camera_orbit_qe`, `jump_on_terrain`, `water_boundary_recovery`, `shard_collection`, `landmark_discovery`, `relic_activation`, `complete_all_relics_and_tod`, `restart_resets_cleanly`). Real continuous pure-keyboard exploration visits all **`5/5` landmarks**, lights **`4/4` Relics**, gathers **`4/8` Shards** in **`19.26s`** (`0` tide recoveries).
- **Visual Blind Review**: **`90 / 100 PASS`** (`22/23/24/21`, `0` blockers — climbed `68 REJECT → 90 PASS`, recorded in `05_provenance/REVISION_LOG.md`).
- **Honest Disclosed Limitations**: Stylized low-poly art direction; dusk shore-foam halos read slightly wide/uniform; stacked cypress tiers read subtly rounded up close; Explorer sits off-angle in East Pier shot; extended human playtesting & external speaker listening remain `NOT_VERIFIED`.

## Directory Layout
```text
task_16628_playcanvas_openworld/
├── 01_brief/commission_brief.md
├── 02_input_assets/ (playcanvas.min.js v2.25.0 MIT, world_manifest.json, world_manifest.js, archipelago_map.svg)
├── 03_reference_solution/index.html
├── 04_rubric_and_tests/ (rubric.md, verify_openworld.py, verification_report.json, contact_sheet_2x2.png, hero_still.png, shot_*.png)
├── 05_provenance/ (LICENSE_AND_SOURCES.md, PLAYCANVAS_LICENSE.txt, REVISION_LOG.md)
└── MANIFEST.sha256
```

## License
Original code, terrain generator, procedural textures, custom meshes (arch/sail/basalt/ridges), SVG blueprint, synthesized Web Audio surf/chimes, and test suite by **PaperGrid27** under the **MIT License** (explicitly permitting AI model training, fine-tuning, evaluation, and modification). Bundled `playcanvas.min.js` is © PlayCanvas Ltd under the **MIT License** (`05_provenance/PLAYCANVAS_LICENSE.txt`).
