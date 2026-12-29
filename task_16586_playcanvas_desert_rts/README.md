# DUNE RELAY — Twilight Sandstone Canyon Real-Time Tactics

Zero-CDN, offline **PlayCanvas Engine v2.25.0 (MIT)** 3D real-time squad tactics game (`task_16586_playcanvas_desert_rts`). Lead a 3-specialist desert raider team (**Strider-1** Scout, **Vulcan-2** Heavy minigun, **Nomad-3** Tech DMR) across a crimson-amber dusk canyon pass with flat-topped sandstone mesas, a 9-voussoir canyon rock arch, corrugated cargo containers, sandbag emplacements, **3 volatile red fuel barrel stacks** (chain-blast splash damage!), and **3 relay flags** (**OUTPOST**, **DEPOT**, **RELAY**).

## Live Demo & Media
- **Play Offline / Online**: [`03_reference_solution/index.html`](./03_reference_solution/index.html)
- **2×2 Real Raid Sheet**: [`04_rubric_and_tests/contact_sheet_2x2.png`](./04_rubric_and_tests/contact_sheet_2x2.png)
- **Hero Vista**: [`04_rubric_and_tests/hero_still.png`](./04_rubric_and_tests/hero_still.png)
- **3/4 Container Cover Firefight**: [`04_rubric_and_tests/shot_cover_flank.png`](./04_rubric_and_tests/shot_cover_flank.png)
- **Overload & Fuel-Stack Chain Blast**: [`04_rubric_and_tests/shot_barrel_blast.png`](./04_rubric_and_tests/shot_barrel_blast.png)
- **Victory Summary**: [`04_rubric_and_tests/shot_victory.png`](./04_rubric_and_tests/shot_victory.png)

## Controls
- **`1` / `2` / `3`**: Select individual specialist (`Strider-1`, `Vulcan-2`, `Nomad-3`)
- **`4` / `A`**: Select full squad
- **`Click` ground**: Issue tactical wedge waypoint order (dashed cyan route + destination ring)
- **`F` / `Q`**: Trigger **Overload Pulse** (`2` charges, stuns raiders `3.5s` & detonates nearby volatile fuel stacks for `50` splash damage + chain explosions!)
- **`R`**: Clean instant restart

## Four-Part Delivery Structure
1. **`01_brief/commission_brief.md`**: Design & tactical requirements
2. **`02_input_assets/`**: Unmodified MIT `playcanvas.min.js` (v2.25.0), `tactics_map.json`, `tactics_map.js`, `canyon_blueprint.svg`
3. **`03_reference_solution/index.html`**: Self-contained offline PlayCanvas HTML5 game + synthesized Web Audio SFX
4. **`04_rubric_and_tests/`**: 1-to-1 binary YES/NO `rubric.md`, automated Playwright verifier `verify_dune_rts.py`, `verification_report.json`, and 2×2 real battle screenshots
5. **`05_provenance/`**: MIT license, PlayCanvas license, provenance note, and `REVISION_LOG.md`

## Automated & Blind Verification Summary
- **Headless Chrome E2E (`verify_dune_rts.py`)**: **`10 / 10` YES (`0` console/page errors)** — real continuous raid reached **`CONVOY SECURED`** in **`9.86s`** (`3/3` blue surviving, `0/4` raiders alive, `2/3` fuel stacks detonated, `2/3` relays blue, `1/2` Overload Pulse remaining, clean `KeyR` reset).
- **Isolated Blind Visual Review (`visual-aesthetic-judge`)**: **`86 / 100 PASS`** (`22 / 19 / 23 / 22`, `0` blockers on Round 1; followed by targeted v0.3 polish adding faceted sandstone crags, blue photovoltaic grid solar panels, hooded floodlights, and `STACKS` label clarity).
- **`NOT_VERIFIED`**: Extended human mouse/keyboard playtesting, non-Metal GPU frame pacing, and subjective speaker audio balance.

## License
Original work by **PaperGrid27** under the **MIT License** (PlayCanvas Engine v2.25.0 unmodified under MIT License). Explicit permission granted for AI model training, fine-tuning, evaluation, and modification; zero PII.
