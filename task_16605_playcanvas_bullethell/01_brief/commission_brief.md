# Commission Brief — AETHER LOTUS (`task_16605_playcanvas_bullethell`)

- **Target Category**: Complete 3D Bullet-Hell Shooter Game (`PlayCanvas Engine v2.25.0`, Expert)
- **Deliverable Title**: **AETHER LOTUS** — Sacred-Geometry Porcelain & Kintsugi 3D Bullet-Hell Arena
- **Runtime Environment**: Zero-CDN, zero-build-step offline HTML5 (`03_reference_solution/index.html`) loading unmodified bundled MIT `02_input_assets/playcanvas.min.js` in any WebGL2 desktop browser.

## Original Requirements
1. **3-Phase Boss Bullet-Hell Encounter (`CHRYSANTHEMUM-IX`)**: Circular carved slate-and-gold courtyard arena (`38m` diameter) framed by 8 glowing shrine lanterns floating above an indigo pond, hosting an articulated rotating porcelain-and-brass lotus boss with 2 orbiting wing turrets:
   - **Phase I (100%–66% HP)**: Dual counter-rotating 8-arm vermilion lotus spirals + aimed amber diamond spears.
   - **Phase II (66%–33% HP)**: Expanding concentric radial ring curtains with weaveable gaps + wing-turret cross-fans.
   - **Phase III (33%–0% HP)**: High-tempo chrysanthemum burst blooms + golden spiral weaves.
2. **Core Bullet-Hell Verbs & Visual Readability**:
   - **360° Movement (`WASD` / Arrows)** clamped smoothly inside the circular arena boundary.
   - **Focus Mode (`Shift`)**: Halves speed for surgical micro-dodging, displays a glowing cyan hitbox ring around the player core (`r=0.36m`), and converges twin jade beams for `+35%` DPS.
   - **Twin Jade Fire (`Space` or Auto-Fire toggle `Z`)**: Continuous high-visibility cyan-jade plasma shots strictly distinct from vermilion/amber enemy curtains.
   - **Kintsugi Pulse Bomb (`E` / `X`)**: Consumes 1 bomb charge (`3` starting) to emit an expanding brass shockwave that **cancels enemy bullets into golden score sparks** and deals burst damage to the boss.
   - **Graze Risk-Reward**: Skimming within `r=2.1m` of enemy bullets sparks graze points, ramps score multiplier (`1.0× → 4.0×`), and tracks `Grazes` cleanly.
   - **3 Shrine Shields (Lives) + Invulnerability Frames + Victory & Defeat States + Web Audio SFX**.
3. **Verification & Rights**:
   - Starter data (`boss_patterns.json/.js`, `arena_blueprint.svg`, bundled `playcanvas.min.js`).
   - Dual QA: `04_rubric_and_tests/verify_bullethell.py` (`10/10` checks + `2×2` contact sheet with real continuous timestamps) + `rubric.md` (1-to-1 binary YES/NO criteria).
   - Full MIT provenance & explicit AI training/evaluation/modification grant (`05_provenance/`).
