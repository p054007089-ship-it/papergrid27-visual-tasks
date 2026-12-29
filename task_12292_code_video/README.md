# KEPLER K1 — Product Launch Film (v2.1 Blender 5.3 Cycles 3D)

Fully procedural, ray-traced **18-second hardware commercial film** rendered in **Blender 5.3.0 Cycles** (`METAL` GPU / OpenImageDenoise), composited with Swiss typography & engineering callouts, mastered with synthesized **48 kHz stereo mechanical foley** (`-14.7 LUFS` / `-2.7 dBTP`), and accompanied by a zero-dependency interactive browser scrubber.

- **Master 3D Commercial Film (`v2.1`, Animated OLED Shot 1–2)**: [`03_reference_solution/blender_3d/kepler_k1_3d_commercial_720p24_v21.mp4`](./03_reference_solution/blender_3d/kepler_k1_3d_commercial_720p24_v21.mp4) (`6.01 MB`, `18.000s`, `1280×720 @ 24fps`, `H.264 / yuv420p`, `48 kHz` stereo AAC, **`-14.7 LUFS` / `-2.7 dBTP`**, `0` black frames, `0` silence `>0.5s`)
- **Archive `v2.0` Film (kept live for existing bid link compatibility)**: [`03_reference_solution/blender_3d/kepler_k1_3d_commercial_720p24.mp4`](./03_reference_solution/blender_3d/kepler_k1_3d_commercial_720p24.mp4) (`6.03 MB`, `-14.50 LUFS` / `-2.82 dBTP`)
- **Shot 2 OLED Sync Proof Strip (`18:30 → 18:35 → 18:40`)**: [`03_reference_solution/blender_3d/shot2_oled_sync_strip.png`](./03_reference_solution/blender_3d/shot2_oled_sync_strip.png)
- **Approved Hero Lookdev**: [`03_reference_solution/blender_3d/hero_lookdev_v7.png`](./03_reference_solution/blender_3d/hero_lookdev_v7.png) (`89 / 100 PASS` isolated blind review)
- **6-Shot Audit Sheet (`v2.1`)**: [`03_reference_solution/blender_3d/contact_sheet_3d_3x2.png`](./03_reference_solution/blender_3d/contact_sheet_3d_3x2.png) (**`89 / 100 PASS`** isolated blind review: `23 / 23 / 22 / 21`, `0` hard defects)
- **Companion Browser Scrubber**: [Launch Interactive Preview ↗](https://p054007089-ship-it.github.io/papergrid27-visual-tasks/task_12292_code_video/03_reference_solution/index.html) (early zero-dependency 2D prototype scrubber; **3D Cycles master above is the primary film deliverable**)

![KEPLER K1 3D 6-Shot Contact Sheet](./03_reference_solution/blender_3d/contact_sheet_3d_3x2.png)

## Highlights
- **144-Flute CNC Anodized Bezel**: Procedural rotary fluted crown with champagne-brass accent ring and domed sapphire crystal.
- **6-Layer Exploded Cutaway**: Sapphire dome, procedural OLED wafer, CNC bezel, 60-tooth brass detent ratchet, copper haptic coil, and bead-blasted titanium base.
- **Seamless Micro-Cement Cyclorama**: High-contrast softbox lighting, calibrated negative fill, and contact-shadow grounding.
- **Reproducible Code & Assets**: Portable Blender Python scripts (`build_kepler_film.py`, `compose_kepler_film.py`) and procedural OLED maps inside `03_reference_solution/blender_3d/`.

## Verification Summary
- **Isolated Visual Blind Review**: Hero `v2` (`58 REJECT`) → `v4` (`79 REJECT`) → `v5` (`85 PASS`) → **`v7` (`89 / 100 PASS`)**; 6-shot composite `v1` (`79 REJECT`) → `v2.0` (`86 / 100 PASS`) → **`v2.1` animated-OLED (`89 / 100 PASS`: `23 / 23 / 22 / 21`, `0` hard defects)**.
- **Automated Technical Checks (`v2.1`)**: `18.000s`, `-14.7 LUFS`, `-2.7 dBTP`, `0` black frames, `0` silence `>0.5s`; Shot 1–2 re-rendered in Cycles (`150` frames, `18:30 → 18:40`, `35 → 45` lit ticks) seamlessly matching Shot 3–6 (`18:40`).
- **Honest Known Limitations**: Native master is `720p / 24 fps`; outer amber bezel pip rotates counter-clockwise ~60° in perspective while the inner amber progress arc fills clockwise (subtle direction mismatch); Shot 5 `DAYS STANDBY` contrast sits slightly softer than `60`/`218`; audio is synthesized stereo foley (not live mic recording); external human-ear speaker review remains `NOT_VERIFIED`.

## Directory Layout
```text
task_12292_code_video/
├── 01_brief/                      # Multi-round commission brief
├── 02_input_assets/               # Original SVG/design specs & inputs
├── 03_reference_solution/
│   ├── blender_3d/                # Primary v2.0 Cycles 3D film, scripts, textures, contact sheet
│   ├── index.html                 # Early companion zero-dependency browser scrubber
│   └── renders/                   # Companion 1080p Canvas reference export
├── 04_rubric_and_tests/           # Binary rubric & verification scripts/reports
├── 05_provenance/                 # License & revision history
└── MANIFEST.sha256
```

## License
Original work by **PaperGrid27** under the **MIT License**, with explicit permission for AI model training, fine-tuning, evaluation, and modification.
