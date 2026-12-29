# Commission Brief — IRON BASTION (`task_16587_playcanvas_rts`)

- **Target Category**: Complete 3D Real-Time Tactics Game (`PlayCanvas Engine v2.25.0`, Expert)
- **Deliverable Title**: **IRON BASTION** — Sunlit Alpine-Concrete Real-Time Squad Tactics
- **Runtime Environment**: Zero-CDN, zero-build-step offline HTML5 (`03_reference_solution/index.html`) loading unmodified bundled MIT `02_input_assets/playcanvas.min.js` in any WebGL2 desktop browser.

## Original Requirements
1. **3-Objective Tactical Diorama Battlefield**: Continuous `46m × 34m` sunlit alpine-concrete crossing with dry riverbed, 2 steel girder bridges, **6 low-cover sandbag/concrete barricades**, and **3 Relay Flags (`ALPHA`, `BRAVO`, `CHARLIE`)**.
2. **Real-Time Squad Tactics Core Verbs**:
   - **Unit Selection**: Select individual specialists (`1` Vanguard, `2` Bastion, `3` Lance, `4`/click-all for full squad, or direct mouse click on unit).
   - **Move & Target Orders**: Click ground or Right-Click to dispatch tactical waypoint orders (visible dashed teal move lines + destination beacon rings) with real speed & bridge routing.
   - **3 Distinct Squad Roles**: Balanced `Vanguard` (rifleman), high-HP `Bastion` (shield bearer), long-range high-DPS `Lance` (marksman) facing **4 Crimson enemy defenders** guarding `BRAVO` and `CHARLIE`.
   - **Cover Mechanic**: Positioning near sandbag/concrete barricades activates **Half Cover (`-45%` incoming damage)** shown cleanly via squad card & shield badge.
   - **Tactical Ability (`F` — EMP Disruption Flare)**: Launches a `3.5s` disruption field (`2` charges) halting enemy fire within radius for aggressive flanks.
   - **Capture & Win/Loss States**: Holding `ALPHA/BRAVO/CHARLIE` flips poles from Crimson → Neutral → Cobalt; securing **`3/3` flags** OR eliminating **`4/4` hostiles** triggers **`SECTOR SECURED`**. Clean `R` restart resets everything.
   - **Synthesized Web Audio**: Radio-chirp orders, tracer pops, EMP pulse drop, capture chime, victory fanfare.
3. **Dual Verification & Rights**:
   - Starter data (`tactics_map.json/.js`, `sector_blueprint.svg`, bundled `playcanvas.min.js`).
   - `04_rubric_and_tests/verify_rts.py` (`10/10` real continuous tactical battle checks + `2×2` contact sheet) + `rubric.md` (1-to-1 binary YES/NO table).
   - Full MIT provenance & explicit AI training/evaluation/modification grant (`05_provenance/`).
