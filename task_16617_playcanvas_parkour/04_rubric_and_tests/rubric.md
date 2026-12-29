# Binary Rubric & Agent Playtest Protocol — SOLAR STRIDE (`task_16617_playcanvas_parkour`)

## Agent Playtest Protocol
1. Open `03_reference_solution/index.html` in a WebGL2 browser (offline local file supported, zero server required).
2. Observe sunlit architectural skyway title view, runner silhouette on Start Deck, vermilion guide strip leading toward Gate 01, boost chevrons, overhead slide barrier, and distant skyline towers.
3. Click **Launch Run** (or press `Enter` / `Space`).
4. Steer with `A`/`D` or Arrow Left/Right (`W`/`S` throttle/brake), press `Space` to jump across rooftop gaps (tap twice for air vault boost), and hold `Shift` (or `C`) to power-slide beneath overhead vermilion gates.
5. Hit brass jump pads and cyan boost strips to sustain high velocity (`m/s`) and combo multiplier through all **7 checkpoint gates** to the **Emerald Finish Spire Arch**.
6. Press `R` at any time to restart cleanly from `00:00.00`.

## Binary YES/NO Acceptance Rubric (12/12 Target)
1. Loads cleanly via bundled offline `playcanvas.min.js v2.25.0` with `0` console/page errors?
2. Zero external CDN/network requests required?
3. Sunlit architectural rooftops, vermilion guide strips, skyline backdrop, and dynamic directional shadows render cleanly?
4. Steering (`A`/`D`) moves runner smoothly across deck width while gravity drops runner into open gaps?
5. Jump (`Space`) raises runner height cleanly and supports mid-air double-jump / vault boost?
6. Slide (`Shift`/`C`) lowers runner collider height beneath overhead slide beams without crashing?
7. Standing upright while hitting an overhead beam triggers speed penalty / stumble knockback?
8. Running over a boost strip measurably increases runner forward velocity (`m/s`)?
9. Reaching a spring jump pad launches runner onto elevated rooftop decks?
10. Passing checkpoint gates (`1..7`) increments checkpoint counter & updates respawn anchor?
11. Crossing the Finish Spire Arch triggers `FINISHED` state with exact time, medal (`S/A/B`), splits, and ghost delta, and pressing `R` resets cleanly?
12. Isolated visual blind review passes `>= 80 / 100` (clean horizon/composition, crisp contrast, zero HUD overlaps)?
