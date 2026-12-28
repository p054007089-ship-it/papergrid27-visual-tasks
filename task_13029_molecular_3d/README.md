# HELIX-B: Molecular Atelier (`task_13029_molecular_3d`)

Interactive, zero-dependency **WebGL 2 PBR** 3D molecular exhibition built for **B1 Visual Coding · 3D 场景 · 分子结构 · 专家 (`#04018`)**.

## Quick Start
Open `03_reference_solution/index.html` directly in any modern browser (Chrome, Safari, Firefox) — **zero build step, zero CDN, zero external libraries (`109.2 KB` self-contained file)**.
Append `?clean=1` to hide all HUD controls for clean video/still capture.

## Included Structure
- `01_brief/commission_brief.md` — 3-round realistic commission brief
- `02_input_assets/` — `generate_molecules.py` + generated `molecules_data.json` (idealized textbook coordinates for Drew–Dickerson `B-DNA 12 bp`, `Caffeine`, `ATP⁴⁻`)
- `03_reference_solution/` — `index.html` (standalone WebGL2 GGX PBR studio) + `build_index.py`
- `04_rubric_and_tests/` — 18 binary YES/NO `rubric.md`, Playwright WebGL2 `verify_molecular.py`, `verification_report.json`, `hero_still.png`, `shot_cpk.png`, `contact_sheet_2x2.png`
- `05_provenance/` — `LICENSE_AND_SOURCES.md` (MIT + AI training & derivative grant, transparent parametric-vs-PDB disclosure) + `REVISION_LOG.md`
- `MANIFEST.sha256` — SHA-256 checksum manifest for all deliverables
