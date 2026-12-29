# Verification Rubric — CINDER & TIDE (`task_16628_playcanvas_openworld`)

Each brief requirement maps 1-to-1 to a binary **YES / NO** condition and automated E2E assertion in `verify_openworld.py`. Overall **PASS** requires **`10 / 10` YES** and **`0` console/page errors**.

| # | Brief Requirement | Binary Pass Condition | Automated Check |
| :-: | :--- | :--- | :--- |
| 1 | Bundled offline PlayCanvas loads cleanly | `window.__CINDER__.getState().mode === "title"` and `0` console/page errors with zero CDN | `playcanvas_loaded_title` |
| 2 | Free 360° open-world movement | Holding `W`/`D` displaces explorer `>= 2.0m` across terrain with updated heading | `free_movement_wasd` |
| 3 | Camera orbit control | Holding `Q` / `E` rotates camera yaw cleanly (`>= 0.25 rad`) | `camera_orbit_qe` |
| 4 | Vertical jump on terrain | Pressing `Space` raises `y` above ground heightfield and lands cleanly | `jump_on_terrain` |
| 5 | Collectible Wind-Chime Shards | Navigating through shard increments `shards >= 1` and updates HUD | `shard_collection` |
| 6 | Non-linear landmark discovery | Visiting biomes marks distinct landmarks discovered (`>= 2`) in any order | `landmark_discovery` |
| 7 | Relic activation ignites golden beacon | Pressing `E` near Relic sets `relics >= 1`, enables sky-beam, records lore toast | `relic_activation` |
| 8 | Water boundary & recovery safety | Wading into deep water gently recovers explorer onto shore (`r <= 58m`, no infinite fall) | `water_boundary_recovery` |
| 9 | Full 4/4 open-world completion & time cycle | Real continuous exploration lights all `4/4` Relics (`mode === "complete"`, real elapsed `> 8s`) and `T` cycles lighting preset | `complete_all_relics_and_tod` |
| 10 | Clean restart reset | Pressing `R` resets `relics = 0`, `shards = 0`, `mode = "playing"`, `elapsed < 1.0s` | `restart_resets_cleanly` |
