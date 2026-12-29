# Verification Rubric — IRON BASTION (`task_16587_playcanvas_rts`)

Each brief requirement maps 1-to-1 to a binary **YES / NO** condition and automated E2E assertion in `verify_rts.py`. Overall **PASS** requires **`10 / 10` YES** and **`0` console/page errors**.

| # | Brief Requirement | Binary Pass Condition | Automated Check |
| :-: | :--- | :--- | :--- |
| 1 | Bundled offline PlayCanvas loads cleanly | `mode === "title"` with live tactical diorama and `0` console/page errors | `playcanvas_loaded_title` |
| 2 | Unit & full-squad selection works | Pressing `1`/`2`/`3` switches selected unit; `4` selects full squad | `squad_selection` |
| 3 | Move orders displace squad smoothly | Issuing order to ground coordinate moves selected unit `>= 3.0m` toward target | `move_order_executes` |
| 4 | Low cover mechanic activates cleanly | Positioning near sandbag barricade sets `inCover === true` (`-45%` dmg) | `cover_bonus_activates` |
| 5 | Autonomous ranged fire damages enemies | Blue tracers reduce total enemy HP below starting sum (`325`) | `combat_damages_hostiles` |
| 6 | Tactical EMP disruption ability works | Pressing `F` consumes 1 EMP charge, creates disruption ring, stuns nearby reds | `emp_disruption_stuns` |
| 7 | Relay flag capture shifts ownership | Holding blue squad inside `BRAVO` flips ownership from `red` to `blue` | `flag_capture_flips` |
| 8 | Enemy elimination reduces hostile count | Real combat eliminates hostiles (`enemiesAlive <= 2`) | `enemy_elimination` |
| 9 | Sector Secured victory condition | Real continuous battle secures `3/3` flags or eliminates `4/4` reds (`mode === "victory"`, `elapsed > 5s`) | `sector_secured_victory` |
| 10 | Clean restart reset | Pressing `R` resets `blueAlive = 3`, `enemiesAlive = 4`, `emp = 2`, `flagsBlue = 1`, `mode = "playing"` | `restart_resets_cleanly` |
