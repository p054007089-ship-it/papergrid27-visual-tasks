# Binary Rubric & Agent Playtest Protocol — NOIR VAULT (`task_16620_playcanvas_stealth`)

## Agent Playtest Protocol
1. Open `03_reference_solution/index.html` in a WebGL2 browser (Chrome/Safari/Firefox). No server or internet required.
2. Observe title screen framing: atrium, pillars, sweeping guard vision cones, glowing relay terminal (east), crimson vault laser gate (center north), gold cipher relic (north vault), and emerald extraction skylight (southwest).
3. Click **Enter Vault** (or press `Enter`/`Space`).
4. Move with `WASD`/Arrow keys (`Shift` to crouch-sneak silently). Toss a decoy coin with `Q` toward an open lane to lure a guard away.
5. Stay behind concrete pillars to break sentinel line-of-sight and reach the eastern Relay Terminal. Press `E` to disable the crimson laser gate.
6. Enter the north vault behind the disabled gate, avoid the vault sentinel, and press `E` near the gold Cipher Relic to steal it.
7. Return to the glowing southwest Extraction Skylight to complete the mission (or trigger capture by standing inside a guard cone until caught, then press `R` to restart cleanly).

## Binary YES/NO Acceptance Rubric (12/12 Target)
1. Loads cleanly via official offline `playcanvas.min.js` v2.25.0 with `0` console/page errors?
2. Zero external network/CDN requests required?
3. Directional moonlight shadows, architectural walls/pillars, brass pedestals, and procedural wet-slate textures render cleanly?
4. Player movement respects solid wall & pillar AABB collisions (cannot clip through concrete)?
5. Sentinel vision cones are genuinely **occluded by solid walls/pillars** (no false detection through concrete)?
6. Tossing a decoy coin (`Q`) emits an expanding ripple and transitions nearby guards into `SUSPICIOUS` / investigation?
7. Interacting with the Relay Terminal (`E`) disables the crimson laser barrier and updates HUD objective?
8. Attempting to cross the **active** laser barrier blocks passage / triggers security alert?
9. Stealing the gold Cipher Relic (`E`) switches objective to extraction and marks relic carried?
10. Reaching the Extraction Skylight while carrying the relic triggers mission victory (`ESCAPED`)?
11. Being caught by an `ALERT` sentinel triggers capture state (`CAPTURED`), and pressing `R` resets player, guards, laser, relic, and coins cleanly?
12. Isolated visual blind review passes `>= 80 / 100` (zero text collisions, clean architectural atmosphere, unmistakable affordances)?
