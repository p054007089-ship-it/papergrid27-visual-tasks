# AETHER LOTUS — PlayCanvas 2.25.0 3D Bullet-Hell Arena (`task_16605_playcanvas_bullethell`)

Complete, offline-runnable **moonlit porcelain & kintsugi 3D bullet-hell boss arena** built directly on the unmodified **MIT PlayCanvas Engine v2.25.0** (`02_input_assets/playcanvas.min.js`). Pilot the swept origami porcelain crane craft across a dark slate mandala sanctuary inlaid with brushed gold kintsugi seams, weaving **3-phase sacred-lotus boss patterns** (`CHRYSANTHEMUM-IX`), grazing vermilion lotus spirals & amber diamond spears, and triggering dual concentric **Kintsugi Shockwave Bombs** that shatter enemy curtains into golden sparks.

- **Live Interactive Demo (GitHub Pages)**: [Play AETHER LOTUS ↗](https://p054007089-ship-it.github.io/papergrid27-visual-tasks/task_16605_playcanvas_bullethell/03_reference_solution/index.html)
- **Zero External CDN / Zero Build Step**: Open `03_reference_solution/index.html` directly in any WebGL2 browser.

![AETHER LOTUS 2x2 Verification Contact Sheet](./04_rubric_and_tests/contact_sheet_2x2.png)

## Controls & Danmaku Features
- **`WASD` / Arrows**: 360° weaving clamped smoothly inside the `35m` circular brass-curbed courtyard.
- **`Shift` (Focus Mode)**: Halves speed for surgical micro-dodging, displays glowing cyan hitbox (`r=0.38m`) & graze ring (`r=2.1m`), and converges twin jade beams for `+35%` DPS.
- **`Space` / `Z` (Auto-Fire toggle)**: High-contrast twin jade-cyan plasma shots strictly separated from vermilion/amber enemy bullets.
- **`X` / `E` (Kintsugi Pulse Bomb)**: Expanding dual-layer brushed-gold shockwave ring that cancels bullets into golden spark bursts and damages the boss.
- **`R`**: Clean instant restart resetting Boss HP (`2200`), `3` Shields, `3` Bombs, and bullet pools.

## Verification & Honest Scope
- **Automated Playwright E2E Suite (`04_rubric_and_tests/verify_bullethell.py`)**: **`10 / 10` checks passed**, `0` console errors (`playcanvas_loaded_title`, `movement_and_arena_clamp`, `focus_mode_hitbox`, `hit_shield_and_iframes`, `player_fire_damages_boss`, `enemy_curtains_spawn`, `graze_registers_bonus`, `bomb_cancels_bullets`, `three_phase_boss_victory`, `restart_resets_cleanly`). Real continuous 3-phase battle finishes in **`12.56s`** (`victory`, `58,650` score, `13` grazes, `151` bullets canceled, `1.5×` peak multiplier).
- **Visual Blind Review**: **`91 / 100 PASS`** (`23/23/24/21`, `0` blockers — climbed `78 REJECT → 91 PASS`, recorded in `05_provenance/REVISION_LOG.md`).
- **Honest Disclosed Limitations**: Outer arc of the expanding bomb ring briefly clips behind the bottom keybar mid-blast; boss petals use crisp stylized geometric blades rather than sculpted NURBS curves; extended human playtesting & external speaker listening remain `NOT_VERIFIED`.

## Directory Layout
```text
task_16605_playcanvas_bullethell/
├── 01_brief/commission_brief.md
├── 02_input_assets/ (playcanvas.min.js v2.25.0 MIT, boss_patterns.json, boss_patterns.js, arena_blueprint.svg)
├── 03_reference_solution/index.html
├── 04_rubric_and_tests/ (rubric.md, verify_bullethell.py, verification_report.json, contact_sheet_2x2.png, hero_still.png, shot_*.png)
├── 05_provenance/ (LICENSE_AND_SOURCES.md, PLAYCANVAS_LICENSE.txt, REVISION_LOG.md)
└── MANIFEST.sha256
```

## License
Original code, procedural slate/kintsugi mandala floor texture, sacred-lotus 3D boss geometry, bullet & spark pools, synthesized Web Audio SFX, boss pattern config, SVG blueprint, and verification suite by **PaperGrid27** under the **MIT License** (explicitly permitting AI model training, fine-tuning, evaluation, and modification). Bundled `playcanvas.min.js` is © PlayCanvas Ltd under the **MIT License** (`05_provenance/PLAYCANVAS_LICENSE.txt`).
