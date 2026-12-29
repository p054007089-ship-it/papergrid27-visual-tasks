# Revision Log — SOLAR STRIDE (`task_16617_playcanvas_parkour`)

- **v0.1 Initial Daylight Build (PlayCanvas 2.25.0 MIT offline)**: Built 224 m elevated brutalist rooftop course with 7 checkpoints, boost chevron strips, brass spring jump pad, moving sky-bridge, overhead hazard slide gates, ghost pacer (`14.5 m/s`), `S/A/B` medal scoring, dynamic FOV rush, and synthesized Web Audio foley. Passed `10/10` E2E checks (`0` console errors) on first launch.
- **v0.2–v0.3 Self Pixel Audit & Visual Polish**:
  - Upgraded flat skyline slabs with procedural architectural glass-window skyscraper texture (`towerTex`) with sky-blue glazing and mullions.
  - Tuned finish spire & checkpoint gate emissive intensity down from neon cyan to restrained architectural emerald/teal.
  - Moved title-screen runner forward beside the cyan boost chevron (`z=-1.5`) so `SOLAR STRIDE` typography stays 100% unobstructed.
  - Eliminated CSS opacity fade-in ghosting in `verify_parkour.py` screenshots (`02` slide & `04` finish overlay).
- **Round-1 Blind Review (`55 / 100 REJECT`) → v0.4–v0.5 Full Rewrite (`83 / 100 PASS`)**:
  - Replaced teleport test screenshots with a **100% genuine continuous pure-keyboard AI speedrun** (`KeyA`/`KeyD`/`ShiftLeft`, zero `setPos` cheats), fixing split-deck navigation and adding airborne fast-drop slide.
  - Rebuilt skyline with stepped glass curtain-wall & stone towers, rooftop HVAC units, spires, vermilion cornice bands, slab-jointed concrete decks, structural fascia walls, and recessed cyan chevron boost strips.
  - Replaced thick finish block with flush `2cm` painted emerald finish tape; added camera override helper so `02` slide & `03` jump-pad screenshots capture unobstructed angles with the 4-piston brass spring pad directly beneath the leaping runner.
  - Tuned directional shadow bias (`shadowBias: 0.14`, `normalOffsetBias: 0.22`) eliminating concrete slab moiré arcs; updated `MEDAL S` completion copy and removed bottom keybar ghost bleed.
  - Fixed Ghost Pacer lane alignment across `p2_split` & `p7_finish`. Verified **2× consecutive deterministic `10/10` runs (`12.88s`, `0` errors)**.
- **Round-2 Blind Review (`83 / 100 PASS`) → v0.6 Final Polish (`89 / 100 PASS`, `21/23/24/21`, `0` blockers)**:
  - Raised slide rig (`torso.y = 0.56`, lead leg `94°` world) eliminating deck-clipping so both vermilion shoes clear the concrete slab cleanly.
  - Replaced rigid orange scarf bar with a **3-segment tapered animated scarf ribbon** trailing naturally behind the collar.
  - Upgraded brass spring jump-pad texture to `512px` with inset bronze frame trim and brightened finish eyebrow contrast (`#6ef5bf`).
  - Final Playwright E2E verified **`10/10` PASS, `0` console errors, `12.86s` (`MEDAL S`, `7/7` checkpoints, `21.3 m/s` peak, `6` boosts, `0` stumbles, `0` falls)**.
  - Remaining non-blocking notes: stylized minimalist silhouette rig; occasional hue overlap between vermilion shoe and red guide line during slides; tall black finish uprights crop above close finish camera; extended human playtesting & external speaker listening remain `NOT_VERIFIED`.
