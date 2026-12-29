# Commission Brief — DUNE RELAY (`task_16586_playcanvas_desert_rts`)

- **Target Category**: Complete 3D Real-Time Tactics Game (`PlayCanvas Engine v2.25.0`, Expert)
- **Deliverable Title**: **DUNE RELAY** — Twilight Sandstone Canyon Convoy Raid & Volatile Barrel Tactics
- **Runtime Environment**: Zero-CDN, zero-build-step offline HTML5 (`03_reference_solution/index.html`) loading unmodified bundled MIT `02_input_assets/playcanvas.min.js`.

## Original Requirements
1. **Desert Canyon Tactical Battlefield**: Continuous crimson-amber dusk sandstone canyon with layered mesa bluffs, central weathered rock arch, solar relay pylons, shipping-container & sandbag cover emplacements, and **3 Relay Objectives (`OUTPOST`, `DEPOT`, `RELAY`)**.
2. **Real-Time Squad Tactics Core Verbs**:
   - **Unit Selection**: Select individual specialists (`1` Strider, `2` Vulcan, `3` Nomad), full squad (`4`/`A`), or click squad cards.
   - **Wedge Move Orders**: Click ground to issue tactical waypoint orders with dashed cyan routes and destination beacon rings.
   - **3 Distinct Desert Roles**: Fast recon `Strider` (SMG), armored `Vulcan` (rotary minigun), cloaked `Nomad` (long-range DMR) vs **4 Syndicate Raiders** defending `DEPOT` and `RELAY`.
   - **Cover Mechanic**: Positioning near cargo containers / sandstone barricades grants **Half Cover (`-45%` incoming dmg)**.
   - **Explosive Fuel Barrels (Chain Reaction!)**: `3` clusters of red hazard fuel barrels around enemy positions explode (`55` splash damage + expanding fireball dust wave) when shot or triggered by `Q`/`F`.
   - **Tactical Ability (`F` / `Q` — Overload Pulse)**: Consumes 1 of `2` charges to unleash a `3.5s` disruption & ignition pulse detonating nearby fuel barrels and stunning raiders inside radius.
   - **Capture & Win/Loss States**: Holding `OUTPOST/DEPOT/RELAY` flips beacons Crimson → Amber → Cobalt; securing `3/3` relays OR eliminating `4/4` raiders triggers **`CONVOY SECURED`**. Clean `R` restart resets everything.
   - **Synthesized Web Audio**: Order chirp, rotary fire bursts, barrel detonation boom, capture chord, victory fanfare.
3. **Dual Verification & Provenance**:
   - Starter data (`tactics_map.json/.js`, `canyon_blueprint.svg`, bundled `playcanvas.min.js`).
   - `04_rubric_and_tests/verify_dune_rts.py` (`10/10` real continuous battle checks + `2×2` contact sheet) + `rubric.md` (1-to-1 binary YES/NO table).
   - Full MIT provenance & explicit AI training/evaluation/modification grant (`05_provenance/`).
