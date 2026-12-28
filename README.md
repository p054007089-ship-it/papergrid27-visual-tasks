# PaperGrid27 — Visual Coding & Interactive Engineering Portfolio

Original, zero-dependency, MIT-licensed creative coding benchmarks and interactive prototypes produced by **PaperGrid27** (complete with multi-round commission briefs, design assets, runnable reference implementations, binary YES/NO rubrics, and automated headless-Chrome verification suites).

## Featured Tasks

| Task | Category | Highlights | Verification |
| :--- | :--- | :--- | :--- |
| **[KEPLER K1 — Product Launch Film (v2.0 3D)](./task_12292_code_video/)** | Code-Generated 3D Video (`Blender 5.3 Cycles`, `1280×720 @ 24fps`, `18s`) + HTML Preview | Ray-traced micro-cement studio sweep, 144-flute CNC anodized bezel, 6-layer exploded engineering cutaway (sapphire dome, OLED wafer, bezel, 60-tooth brass ratchet, copper haptic coil, titanium base), Swiss callouts, 48 kHz synthesized stereo foley (`-14.50 LUFS`, `-2.82 dBTP`), plus companion zero-dependency `index.html` deterministic scrubber | Independent blind lookdev (`89/100` hero, `86/100` 6-shot composite) + `ffprobe` / `loudnorm` / `blackdetect` / pixel diff (`32.15–67.45`) |
| **[HELIOS-9: Solar Rift](./task_10174_space_shooter/)** | Browser Game · Space Shooter (Expert) | Multi-layer solar corona parallax, graze-to-EMP bullet conversion, weapon heat gauge, 3-phase `HELIOS-CORE` boss with gun pods & laser lane warnings, Web Audio SFX | Headless Chrome E2E (`7/7` checks passed, `0` console errors) |
| **[ATELIER CLOTH](./task_13697_cloth_sim/)** | Physics Simulation · Cloth (Expert) | `24×18` Verlet solver (Structural + Shear + Bending constraints), marble sphere collision, drag & real link-tearing, Weave / Strain Heatmap / Mesh views, Silk / Linen / Canvas presets | Headless Chrome stability & tear test (`6/6` checks passed, max stretch `7.79%`) |
| **[HELIX-B: Molecular Atelier](./task_13029_molecular_3d/)** | 3D Scene · Molecular Structure (Expert) | Zero-dependency `109.2 KB` WebGL2 GGX PBR studio (`Gallery` + `Obsidian`), `B-DNA 12 bp` (`492` heavy atoms, 24 deoxyribose rings, `32` H-bonds `2.82–2.96 Å`, `140°/220°` grooves), `Caffeine` (side-by-side double bonds), `ATP⁴⁻` (`135°` zigzag chain), Ribbon / Ball&Stick / CPK / H-Bonds, live `Å` caliper | Independent blind review **`92/100 PASS`** + Headless Chrome WebGL2 (`5/5` passed, byte-exact determinism, `0` errors) |
| **[VECTRA-50 f/1.4](./task_12827_lens_3d/)** | 3D Scene · Product Showcase (Hard) | Zero-dependency WebGL2 GGX PBR cinema prime lens showcase: active 96-flute focus & 72-flute aperture CNC knurling, upright polar engraved front ring, live 9-blade iris diaphragm (`f/1.4–f/16`), live axial exploded cutaway (`3` coated glass groups + `6` mechanical assemblies), `Silver / Black / Titanium` finishes, `Gallery / Dark` stages | Independent blind review **`83/100 PASS`** + Headless Chrome WebGL2 (`4/4` passed, byte-exact determinism, `0` errors) |

## License & AI Training Grant
All code, vector blueprints, synthesized audio, documentation, and verification suites in this repository are original works by **PaperGrid27** under the **MIT License**, with explicit permission granted for AI model training, fine-tuning, evaluation, and derivative modification.
