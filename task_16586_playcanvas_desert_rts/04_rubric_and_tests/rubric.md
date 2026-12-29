# Verification Rubric — DUNE RELAY (`task_16586_playcanvas_desert_rts`)

Each requirement maps 1-to-1 to a binary **YES / NO** assertion executed by `verify_dune_rts.py`. Overall **PASS** requires **`10 / 10` YES** and **`0` console/page errors**.

| # | Brief Requirement | Binary Pass Condition | Automated Check |
| :-: | :--- | :--- | :--- |
| 1 | Bundled offline PlayCanvas loads cleanly | `mode === "title"` with twilight desert canyon & `0` console/page errors | `playcanvas_loaded_title` |
| 2 | Unit & full-squad selection works | Keys `1`/`2`/`3` switch active specialist; `4` selects full squad | `squad_selection` |
| 3 | Wedge move orders displace squad smoothly | Issuing order to ground coordinate moves `strider` `>= 3.0m` | `move_order_executes` |
| 4 | Cover mechanic activates near containers/sandbags | Positioning beside `b0`/`b2` sets `inCover === true` (`-45%` dmg) | `cover_bonus_activates` |
| 5 | Autonomous ranged fire reduces hostile HP | Blue tracers reduce total raider HP below starting sum (`345`) | `combat_damages_hostiles` |
| 6 | Overload pulse & explosive fuel barrels trigger | Pressing `F` consumes 1 charge, explodes fuel barrel (`barrelsLeft < 3`), and stuns/blasts raiders | `overload_barrel_blast` |
| 7 | Relay capture shifts ownership | Securing `DEPOT` flips ownership from `red` to `blue` | `relay_capture_flips` |
| 8 | Enemy elimination reduces raider count | Real combat + blast eliminates raiders (`redAlive <= 2`) | `raider_elimination` |
| 9 | Convoy Secured victory condition | Continuous real battle secures `3/3` relays or eliminates `4/4` raiders (`mode === "victory"`, `elapsed > 4.5s`) | `convoy_secured_victory` |
| 10 | Clean restart reset | Pressing `R` resets `blueAlive=3`, `redAlive=4`, `emp=2`, `barrelsLeft=3`, `flagsBlue=1`, `mode="playing"` | `restart_resets_cleanly` |
