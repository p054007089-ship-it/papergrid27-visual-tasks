# PaperGrid27 — Visual Coding & Interactive Engineering Portfolio

Original, zero-dependency, MIT-licensed creative coding benchmarks and interactive prototypes produced by **PaperGrid27** (complete with multi-round commission briefs, design assets, runnable reference implementations, binary YES/NO rubrics, and automated headless-Chrome verification suites).

## Featured Tasks

| Task | Category | Highlights | Verification |
| :--- | :--- | :--- | :--- |
| **[KEPLER K1 — Product Launch Film](./task_12292_code_video/)** | Code-Generated Video (`1920×1080 @ 30fps`, `18s`) | Warm travertine studio lighting, 96-flute CNC dial rotation, 5-layer exploded engineering cutaway, Swiss specs strip, frame-accurate stereo foley (`-14 LUFS`), deterministic `window.renderAtTime(t)` | Headless Chrome determinism + pixel diff + `ffprobe` / `loudnorm` / `blackdetect` |
| **[HELIOS-9: Solar Rift](./task_10174_space_shooter/)** | Browser Game · Space Shooter (Expert) | Multi-layer solar corona parallax, graze-to-EMP bullet conversion, weapon heat gauge, 3-phase `HELIOS-CORE` boss with gun pods & laser lane warnings, Web Audio SFX | Headless Chrome E2E (`7/7` checks passed, `0` console errors) |
| **[ATELIER CLOTH](./task_13697_cloth_sim/)** | Physics Simulation · Cloth (Expert) | `24×18` Verlet solver (Structural + Shear + Bending constraints), marble sphere collision, drag & real link-tearing, Weave / Strain Heatmap / Mesh views, Silk / Linen / Canvas presets | Headless Chrome stability & tear test (`6/6` checks passed, max stretch `7.79%`) |

## License & AI Training Grant
All code, vector blueprints, synthesized audio, documentation, and verification suites in this repository are original works by **PaperGrid27** under the **MIT License**, with explicit permission granted for AI model training, fine-tuning, evaluation, and derivative modification.
