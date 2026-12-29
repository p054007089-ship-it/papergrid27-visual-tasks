# Commission Brief — NOIR VAULT (`task_16620_playcanvas_stealth`)

- **Benchmark Family**: B2 Complete Game Development (`PlayCanvas 2.25.0`, MIT License)
- **Genre / Difficulty**: 3D Stealth Infiltration (`潜行潜入`) · Hard
- **Target Experience**: Top-down angled architectural heist inside a moonlit brutalist museum atrium. Slip behind concrete pillars, lure patrolling sentinels with metallic decoy coins, hack the security relay terminal to power down the laser barrier, snatch the gold cipher relic, and extract through the north skylight shaft.

## Core Requirements
1. **Real PlayCanvas Engine (`02_input_assets/playcanvas.min.js`)**: Runs 100% locally/offline in any WebGL2 browser with zero external CDN calls.
2. **Authentic Stealth Mechanics**:
   - Wall-occluded sentinel vision cones (raycasted against arena walls/pillars — zero sight through solid concrete).
   - 3-state AI FSM (`PATROL` → `SUSPICIOUS` → `ALERT`) with diegetic floor cone color shift & rising alert meter.
   - Player crouch/sneak (`Shift`), metallic decoy coin throw (`Q`/`Space`) creating audible noise ripples that genuinely divert nearby guards, terminal interaction (`E`) disabling the vault laser gate, relic snatch (`E`), and extraction victory.
   - Clean capture/fail state and instant zero-latency restart (`R` or button).
3. **Cohesive Visual Craft**: Moonlit slate & board-formed concrete atrium with real dynamic directional shadows, brushed brass pedestals, warm tungsten accents, volumetric-style floor cones, wet-floor specular sheen, and uncluttered Swiss typography.
4. **Reproducible Automated Verification + Agent Playtest Rubric**:
   - Automated Headless Chrome Playwright test executing real keyboard/input sequences to verify spawn, wall-occluded sight, coin lure, terminal hack, laser deactivation, relic theft, extraction win, capture loss, and restart.
   - Binary YES/NO Agent playtest rubric in `04_rubric_and_tests/rubric.md`.
   - Zero-error console guarantee and `MANIFEST.sha256` integrity tracking.

## Rights & Compliance
- All level geometry, SVG blueprints, procedural textures, synthesized Web Audio foley, and game logic are original works by **PaperGrid27** under the **MIT License**, explicitly granting AI model training, fine-tuning, evaluation, and modification.
- Bundled `playcanvas.min.js` is the unmodified official **PlayCanvas Engine v2.25.0** under the **MIT License** (`05_provenance/PLAYCANVAS_LICENSE.txt`).
