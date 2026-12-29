# Verification Rubric — AETHER LOTUS (`task_16605_playcanvas_bullethell`)

Each brief requirement maps 1-to-1 to a binary **YES / NO** condition and automated E2E assertion in `verify_bullethell.py`. Overall **PASS** requires **`10 / 10` YES** and **`0` console/page errors**.

| # | Brief Requirement | Binary Pass Condition | Automated Check |
| :-: | :--- | :--- | :--- |
| 1 | Bundled offline PlayCanvas loads cleanly | `mode === "title"` with live boss spiral preview and `0` console/page errors | `playcanvas_loaded_title` |
| 2 | 360° arena movement & boundary clamp | Holding `WASD` moves craft cleanly and clamps radius `<= 17.5m` | `movement_and_arena_clamp` |
| 3 | Focus mode slows speed & reveals hitbox | Holding `Shift` lowers speed vs normal and enables cyan focus hitbox ring | `focus_mode_hitbox` |
| 4 | Twin jade fire damages Boss HP | Firing reduces `bossHp` below `maxHp` and spawns player projectiles | `player_fire_damages_boss` |
| 5 | Enemy bullet curtains spawn continuously | Boss emits vermilion lotus & amber spear bullets (`enemyBullets >= 12`) | `enemy_curtains_spawn` |
| 6 | Graze risk-reward registers score & multiplier | Skimming enemy bullet zone increments `grazes >= 1` and raises `multiplier > 1.0` | `graze_registers_bonus` |
| 7 | Kintsugi Bomb cancels bullets into score | Pressing `X` expands brass shockwave, decrements bombs, clears bullets, damages boss | `bomb_cancels_bullets` |
| 8 | Player hit triggers shield loss & invulnerability | Direct bullet collision decrements `shields` and grants temporary invulnerability | `hit_shield_and_iframes` |
| 9 | Multi-phase Boss progression & victory | Real continuous combat traverses Phase I→II→III and defeats boss (`mode === "victory"`, `elapsed > 8s`) | `three_phase_boss_victory` |
| 10 | Clean restart reset | Pressing `R` resets `bossHp = 2200`, `shields = 3`, `bombs = 3`, `bullets = 0`, `mode = "playing"` | `restart_resets_cleanly` |
