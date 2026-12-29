# AURA NO. 04 — 3D Analog Turntable & Real-Time FFT Console

**Zero-dependency WebGL2 Cook-Torrance GGX PBR music visualizer** (`16.0s`, `1280×720 @ 30fps`, `480` frames) driven 1:1 by an **original 120 BPM stereo synthesized composition** and **exact 480-frame FFT spectrum data** — zero external CDN calls, zero Three.js, zero copyrighted audio.

- **Live Interactive Demo (GitHub Pages)**: [Launch AURA NO. 04 ↗](https://p054007089-ship-it.github.io/papergrid27-visual-tasks/task_12456_music_viz_3d/03_reference_solution/index.html)
- **Clean Export Mode**: append `?clean=1&cine=1` (hides controls, plays 4-act smooth studio dolly choreography) or `?pal=obsidian` (`Obsidian Chrome` edition).
- **Rendered Video Master**: [`03_reference_solution/renders/aura_no04_3d_16s_720p.mp4`](./03_reference_solution/renders/aura_no04_3d_16s_720p.mp4) (`4.79 MB`, `16.000s`, `1280×720`, `30 fps`, `H.264 / yuv420p`, `48 kHz` stereo AAC, **`-14.5 LUFS` / `-3.0 dBTP`**)

![AURA NO. 04 3x2 Contact Sheet](./03_reference_solution/renders/contact_sheet_3d_3x2.png)

## Highlights
- **Real Procedural PBR Materials**: Quarter-sawn oiled American walnut plinth, dark brushed anodized deck, chamfered brass trim, machined strobe-dot platter, and radial **anisotropic vinyl micro-grooves** with twin-fan satin sheen.
- **Tactile Analog Instrumentation**: Twin flat-top **KT88 vacuum tubes** (chrome getter dome crowns, mica spacers, support rods, incandescent heaters pulsing with real `low`/`rms`), twin recessed glass **analog VU meters** (`L`/`R` stereo deflection, cast needle drop shadows, diagonal glass sheen), and a **32-band smoked-acrylic amber-to-crimson FFT meter bridge** mapped strictly from `frame.bars[0..31]`.
- **Dual Cohesive Palettes**: `Walnut Amber` (warm studio bronze/walnut) & `Obsidian Chrome` (ebonized ash/silver/ice-blue filaments) — dynamic subtitle updates with palette state.
- **Deterministic Automation**: Exposes `window.renderAtTime(sec)`, `window.setAuraCine(on)`, and `window.setAuraView(opts)`. Verified byte-exact determinism (`20e696edceb0ad33`).

## Verification Summary
- **Isolated Visual Blind Review**:
  - Lookdev hero (`hero_lookdev_v3.png`): `66 / 100 REJECT` → fixed all defects → `hero_lookdev_v5.png`: **`83 / 100 PASS`** (`22 / 21 / 18 / 22`)
  - Final 6-act composite + `Obsidian` palette: **`84 / 100 PASS`** (`20 / 22 / 21 / 21`)
- **Automated Pipeline (`04_rubric_and_tests/verification_report_3d.json`)**: `checks_passed: true`, `0` console errors, `0` black frames, `0` silence `>0.5s`, inter-act diffs `[10.53, 17.05, 12.93, 22.25, 9.97]`, `18/18` binary rubric items `YES`.
- **Honest Disclosed Limitations**: Act 4 overhead shot grazes the front-left foot pad edge; the other 5 acts use conservative dolly framing; contact sheet header contains 1 missing glyph box (MP4 frames unaffected); `obsidian_mode_check.png` predates the `.hud-sub` string fix (live web app DOM switch verified cleanly). Full-speed 30 fps desktop playback & external human-ear speaker auditioning remain `NOT_VERIFIED`.

## Directory Layout
```text
task_12456_music_viz_3d/
├── 01_brief/commission_brief.md
├── 02_input_assets/ (synth_track_and_fft.py, aura_track.wav, track_fft.json, track_fft.js)
├── 03_reference_solution/ (index.html, renders/aura_no04_3d_16s_720p.mp4, contact_sheet_3d_3x2.png, obsidian_mode_check.png)
├── 04_rubric_and_tests/ (rubric.md, render_and_verify.py, hero_lookdev_v5.png, verification_report_3d.json)
├── 05_provenance/ (LICENSE_AND_SOURCES.md, REVISION_LOG.md)
└── MANIFEST.sha256
```

## Run Locally / Re-render
- Open `03_reference_solution/index.html` directly in Chrome/Safari/Firefox (all assets are relative local files).
- Re-render MP4 & verification JSON (requires `python3`, `playwright`, `pillow`, Chrome, and `ffmpeg`): `python3 04_rubric_and_tests/render_and_verify.py`.
- Regenerate original audio + FFT JSON (requires `numpy`): `python3 02_input_assets/synth_track_and_fft.py`.

## License
Original work by **PaperGrid27** under the **MIT License**, with explicit permission for AI model training, fine-tuning, evaluation, and modification.
