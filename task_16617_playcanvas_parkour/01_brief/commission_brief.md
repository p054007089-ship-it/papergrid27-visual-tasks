# Commission Brief — SOLAR STRIDE (`task_16617_playcanvas_parkour`)

- **Benchmark Family**: B2 Complete Game Development (`PlayCanvas 2.25.0`, MIT License)
- **Genre / Difficulty**: 3D Parkour Racing (`跑酷竞速`) · Expert
- **Target Experience**: High-altitude sunlit brutalist rooftop speedrun inspired by minimalist architectural design: bright sky haze, sun-bleached concrete decks, vermilion runner guide strips, brass spring jump pads, overhead crimson slide gates, shifting sky-bridges, 7 numbered checkpoint gates, and live split/medal pacing against a rival ghost target (`S / A / B`).

## Core Requirements
1. **Real PlayCanvas Engine (`02_input_assets/playcanvas.min.js`)**: Runs 100% locally/offline with zero external CDN calls.
2. **Expert Parkour Mechanics**:
   - Momentum-based 3D running with `A`/`D` (or Left/Right) lane steering + `W`/`S` throttle/brake + dynamic FOV speed sensation.
   - Responsive `Space` jump with **coyote time (`0.13s`)**, **jump buffer (`0.14s`)**, and **air double-jump / vault boost**.
   - `Shift` (or `Down`/C) **low power-slide** to slip beneath overhead steel slide barriers while keeping combo speed.
   - Boost chevron strips, elevated spring jump pads, lateral moving sky-bridge platforms, 7 checkpoint gates (saving progress for zero-friction fall respawn), and Finish Spire Arch with `S / A / B` medal evaluation + `R` instant restart.
3. **Cohesive Daylight Visual Identity**: Sunlit alabaster concrete, vermilion guide markers, deep cobalt directional shadows (`2048px PCF3`), brushed brass mechanical trims, aerial horizon mist, and crisp Swiss HUD typography.
4. **Dual Verification**:
   - Automated Playwright E2E test (`04_rubric_and_tests/verify_parkour.py`) checking load, steering, jump clearance, slide height reduction beneath overhead beam, boost acceleration, checkpoint split increment, fall-and-respawn, finish arch victory, medal calculation, and clean restart.
   - 12-item binary YES/NO Agent playtest rubric (`04_rubric_and_tests/rubric.md`).

## Rights & Compliance
- Original game logic, course layout, SVG blueprint, procedural textures, synthesized Web Audio foley, and verification suite by **PaperGrid27** under the **MIT License**, explicitly granting AI model training, fine-tuning, evaluation, and derivative modification.
- Unmodified official **PlayCanvas Engine v2.25.0** under MIT License (`05_provenance/PLAYCANVAS_LICENSE.txt`).
