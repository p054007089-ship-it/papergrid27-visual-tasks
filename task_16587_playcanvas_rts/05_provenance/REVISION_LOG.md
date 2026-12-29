# Revision Log — IRON BASTION (`task_16587_playcanvas_rts`)

- **v0.1 (Initial Prototype)**
  - Headless Chrome E2E: `9/10` (`emp_disruption_stuns: false` because `BRAVO` defenders died before EMP landed; `7.52s` victory, `0` console errors).
  - Self-inspection caught boxy slab horizon, 2-cone lollipop trees, north wall/river diagonal clipping, plywood sandbag blocks, and flat single-color stream.
- **v0.2–v0.4 (Architectural Diorama Overhaul & Combat Pacing)**
  - Tuned blue squad fire rates (`tactics_map.json/.js`, keeping red HP sum exactly `325`) so `BRAVO` holds a real bridge firefight.
  - Added wide alpine valley terrain skirt, sculpted layered mountain ridges, 4-tier ruffled spruce trees, concrete buttressed bunker walls & symmetric river sluice gate arch, watchtower masts/slit windows, orthogonal steel girder truss bridges w/ hazard bollards, 3-course plump rounded sandbag embankments w/ timber stakes, AO contact discs, role-differentiated soldier rigs (`Rifle` backpack+whip, `Shield` heavy ballistic tower shield, `Marksman` cloak+scoped rail rifle), dashed move lines, muzzle flashes, tracers, sparks, seamless parent-child waving flags, and cleared frozen tracers on Victory.
  - E2E reached **`10/10` PASS** (`8.64s`, `0` errors).
  - Blind Visual Review Round 1: **`75 / 100 REJECT`** (`16/17/21/21`). Blockers: abrupt north riverbed stub + flat paper-cutout mountain seam, sandbags blocking bridge approaches + tight squad clumping, 4 identical god-view panels, flat solid-blue stream ribbon. Minor: PIL bitmap kerning squeezed `Drop on` → `Dropon`, grammar `ALL SQUAD SELECTED`, tall empty squad card footer.
- **v0.5 (Final Release — Blind Review Approved)**
  - Replaced north riverbed stub with natural curving cobble channel & boulder banks winding eastward behind 3-tier forested foothills (`mtnFore`/`mtnNear`/`mtnMid`/`mtnSnow`) + organic spruce clusters hiding grass/ridge seam.
  - Shifted `c0/c1/c2/c3/c4/c5` sandbag barricades clear of all bridge entrances & walkways; widened triangular squad wedge formation + iron-railing push-out clamp; added ground ammo crates, tarp pallets, and scrub clusters.
  - Replaced flat stream with animated procedural alpine glacial water texture (`diffuseMapOffset` flow, dark wet cobble margins, dappled highlights).
  - Upgraded EMP Flare to radial feathered `opacityMapChannel='a'` glow halo + dual concentric rings + 16-spark cyan burst pool; added dramatic 3/4 tactical close-up (`Panel 02`, unobstructed behind `c0`) and angled assault camera (`Panel 03`).
  - Switched contact sheet labels to crisp Arial TrueType (`Drop on`), fixed `ALL UNITS SELECTED`, tightened squad cards with `HALF COVER / OPEN GROUND` state.
  - Final E2E: **`10 / 10` PASS** (`8.65s`, `3/3` blue, `0/4` red, `2/3` relays blue, `1/2` EMP left, `0` errors).
  - Blind Visual Review Round 2: **`90 / 100 PASS`** (`23/21/23/23`, `0` blockers). Disclosed minor items: bridge-rail proximity perspective overlap on `shot_emp_capture.png`, slight bright-path bleed behind `[1] VANGUARD` card corner on `shot_flank_cover.png`, rounded cobbles & voxel sparks matching low-poly diorama style, honest `2/3 RELAYS BLUE` Victory state.
