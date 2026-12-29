# Revision Log — DUNE RELAY (`task_16586_playcanvas_desert_rts`)

- **v0.1 (Initial Build)**
  - E2E: **`10/10` PASS** (`9.89s`, `0` console errors, chain-reaction fuel stack explosion confirmed).
  - Self-inspection caught blown-out cream/white front mesa cliffs, boxy stacked outcrop cubes, bright background wash behind top HUD bars, `OUTPOST` blue flag edge peek in Panel 02, and stray sparks on Victory.
- **v0.2 (Twilight Exposure & Arch Framing)**
  - Switched mesas to deep matte terracotta (`specular = 0`, `gloss = 0`, stepped cliff profile, `sun intensity 1.38`), added dusk plum sky haze, amber cargo stripes on steel containers, talus skirt boulders flanking the 9-voussoir sandstone arch, solid dark-bronze HUD panels, pulled Panel 02 camera east past `OUTPOST`, and cleared sparks on Victory.
  - E2E: **`10/10` PASS** (`9.84s`, `0` errors).
  - Isolated Blind Visual Review: **`86 / 100 PASS`** (`22 / 19 / 23 / 22`, `0` blockers).
- **v0.3 (Optional Craft Polish — Final Release)**
  - Replaced cylinder stacks with asymmetric faceted 7-sided sandstone crags (`makeButteMesh`), added procedural photovoltaic silicon-grid texture lifted flush above steel solar frames, added dark steel hood shrouds to floodlights and shifted center tower clear of `DEPOT` flagpole, renamed HUD `Barrels` → `Stacks` (matching 3-drum clusters cleanly), aligned title copy (`F (Overload Pulse)` / `fuel stacks`), and darkened squad card backdrop (`rgba(18,13,11,0.96)`).
  - Note: Final v0.3 micro-polish re-verified by `verify_dune_rts.py` (`10/10` PASS, `0` errors) and direct visual check; not submitted for an extra third blind-review round (disclosed honestly).
