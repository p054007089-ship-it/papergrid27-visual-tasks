# Commission Brief — CINDER & TIDE (`task_16628_playcanvas_openworld`)

- **Target Category**: Complete 3D Open-World Exploration Game (`PlayCanvas Engine v2.25.0`, Expert)
- **Deliverable Title**: **CINDER & TIDE** — Golden-Hour Mediterranean Archipelago Explorer
- **Runtime Environment**: Zero-CDN, zero-build-step offline HTML5 (`03_reference_solution/index.html`) loading unmodified bundled MIT `02_input_assets/playcanvas.min.js` in any WebGL2 desktop browser.

## Original Requirements
1. **Seamless Open World (Non-Linear Exploration)**: Build a continuous `140m × 140m` sunlit volcanic coastal archipelago featuring **4 visually distinct landmark biomes** linked by coastal paths, stone causeways, and a timber jetty so players can explore freely in any order:
   - **Central Camp (Hub)**: Wayfarer's Compass Camp with stone cairn, fluttering pennant, and warm brazier.
   - **North Ridge — Sun-Dial Lighthouse**: Whitewashed limestone tower, terracotta cap, rotating brass beacon beam.
   - **East Cove — Sunken Archway Pier**: Weathered timber jetty over turquoise shallows, mossy triumphal arch, moored skiff.
   - **South Mesa — Basalt Standing Stones**: Stepped ochre plateau with tilted dark basalt monolith ring and inlaid sundial.
   - **West Grove — Terraced Olive Ruins**: Ruined colonnade, cypress grove, amphitheater steps.
2. **Core Exploration Verbs & Feedback**:
   - Free 360° movement (`WASD` / Arrow keys), sprint (`Shift`), jump (`Space`), camera orbit (`Q/E` or mouse drag), and Relic interaction (`E` or close click).
   - **4 Ancient Wayfinder Relics** (one per landmark biome): activating a Relic ignites a tall golden sky-beam, logs its lore note, and increments `Relics 0/4 → 4/4`.
   - **8 Collectible Wind-Chime Shards**: placed along paths, arches, cliff ridges, and piers to reward curiosity.
   - **Diegetic Navigation**: Live top compass bearing strip (`N/E/S/W` + unlit Relic markers) plus toggleable (`M`) circular vector minimap showing terrain contour, player heading, Relics, and Shards.
   - **Time-of-Day Cycle (`T`)**: Switch smoothly between `Morning`, `Golden Hour` (default), and `Dusk` (lighthouse beam glows prominently!).
   - **Boundary Safety & Audio**: Smooth heightfield terrain collision + gentle coastal splash recovery if wading past deep water (no infinite falling). Procedural Web Audio coastal surf, chimes, and Relic bell chords.
3. **Completion & Replay**: Reaching `4/4` Relics triggers a crisp Exploration Complete summary showing real elapsed time, shards found, landmarks visited, and `Explore Again` / `Restart` (`R`).

## Required Deliverables & Acceptance Proof
- **Starter Assets**: `02_input_assets/playcanvas.min.js`, `world_manifest.json`, `world_manifest.js`, `archipelago_map.svg`.
- **Reference Solution**: `03_reference_solution/index.html`.
- **Dual Verification**: Executable Playwright E2E verifier (`04_rubric_and_tests/verify_openworld.py`, 10 binary checks with genuine continuous exploration + `2×2` contact sheet) + `rubric.md` (1-to-1 binary pass/fail conditions).
- **Provenance & Rights**: `05_provenance/LICENSE_AND_SOURCES.md`, `PLAYCANVAS_LICENSE.txt`, `REVISION_LOG.md`, `MANIFEST.sha256`.
