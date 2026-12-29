# AURA NO. 04 — 3D Analog Turntable & Real-Time FFT Console (`v2.1 · 1080p30`)

**Zero-dependency WebGL2 Cook-Torrance GGX PBR music visualizer** (`16.0s`, **`1920×1080 @ 30fps`**, `480` frames) driven 1:1 by an **original 120 BPM stereo synthesized composition** and **exact 480-frame FFT spectrum data** — zero external CDN calls, zero Three.js, zero copyrighted audio.

- **Live Interactive Demo (GitHub Pages)**: [Launch AURA NO. 04 ↗](https://p054007089-ship-it.github.io/papergrid27-visual-tasks/task_12456_music_viz_3d/03_reference_solution/index.html)
- **Clean Export Mode**: append `?clean=1&cine=1` (hides controls, plays 4-act smooth studio dolly + KT88/VU macro glide) or `?pal=obsidian` (`Obsidian Chrome` edition).
- **Flagship 1080p30 Master (`v2.1`)**: [`03_reference_solution/renders/aura_no04_3d_16s_1080p.mp4`](./03_reference_solution/renders/aura_no04_3d_16s_1080p.mp4) (`8.18 MB`, `16.000s`, `1920×1080`, `30 fps`, `H.264 / yuv420p`, `48 kHz` stereo AAC, **`-14.5 LUFS` / `-3.0 dBTP`**)
- **Archive 720p30 Export (`v1.0`, kept live for active bid compatibility)**: [`03_reference_solution/renders/aura_no04_3d_16s_720p.mp4`](./03_reference_solution/renders/aura_no04_3d_16s_720p.mp4) (`4.79 MB`, `1280×720`, `30 fps`, `-14.5 LUFS` / `-3.0 dBTP`)

![AURA NO. 04 v2.1 3x2 Contact Sheet](./03_reference_solution/renders/contact_sheet_3d_3x2.png)

## Highlights (`v2.1` Upgrade)
- **Cohesive Dual Editions**: `Walnut Amber` (oiled American walnut cathedral grain, brushed brass trim, warm incandescent tubes, amber-gold telemetry) & `Obsidian Chrome` (ebonized ash, brushed steel/chrome, platinum-slate VU dials with cobalt peak arcs, cool ice-blue telemetry & subtitle sync).
- **Authentic Hardware Geometry**: Hourglass-waisted flat-top **KT88 vacuum tubes** (heavier steel anode shields, mica spacers, recessed coiled tungsten heaters), machined **headsell + brushed finger-lift lever**, slim center spindle, twin recessed glass **analog VU meters** (`L`/`R` cast needle drop shadows), and **32-band smoked-acrylic FFT meter bridge**.
- **Cinematic 4-Act Macro Choreography**: Opening left reveal → Hero 3/4 lock → Safe platter sweep (zero corner clipping) → **Intimate KT88 & Dual VU Macro** → Poised resolve pullback.
- **Deterministic Automation**: Exposes `window.renderAtTime(sec)`, `window.setAuraCine(on)`, and `window.setAuraView(opts)`. Verified byte-exact determinism (`a39a31830fa041cf`).

## Verification Summary
- **Isolated Visual Blind Review Trajectory**:
  - `hero_lookdev_v3.png`: `66 / 100 REJECT` → `hero_lookdev_v5.png`: **`83 / 100 PASS`**
  - `v1.0` `720p` 6-act composite: **`84 / 100 PASS`**
  - `v2.0` `1080p` flagship composite + cohesive Obsidian: **`86 / 100 PASS`** (`23 / 21 / 20 / 22`)
  - **`v2.1` `1080p` polished master**: **`87 / 100 PASS`** (`23 / 21 / 20 / 23`, **`0` hard defects**; `Obsidian` palette telemetry color unified)
- **Automated Pipeline (`04_rubric_and_tests/verification_report_v2.json`)**: `checks_passed: true`, `0` console errors, `0` black frames, `0` silence `>0.5s`, inter-act diffs `[17.368, 16.931, 7.303, 25.544, 19.752]`.
- **Honest Disclosed Limitations**: In perspective, the vertical center spindle still closely grazes the trailing `4` edge on `AURA 04` label; KT88 filament coils appear slightly regular under close macro; dark headshell edge stays subtle against black vinyl in Obsidian mode; macro bottom caption sits across dark walnut grain; wood grain reads slightly linear at hero distance; `renderAtTime` full-speed 30 fps desktop playback & external human-ear speaker auditioning remain `NOT_VERIFIED`.

## Directory Layout
```text
task_12456_music_viz_3d/
├── 01_brief/commission_brief.md
├── 02_input_assets/ (synth_track_and_fft.py, aura_track.wav, track_fft.json, track_fft.js)
├── 03_reference_solution/ (index.html, renders/aura_no04_3d_16s_1080p.mp4, aura_no04_3d_16s_720p.mp4, contact_sheet_3d_3x2.png, obsidian_mode_check.png)
├── 04_rubric_and_tests/ (rubric.md, render_and_verify.py, render_and_verify_v2.py, hero_lookdev_v5.png, verification_report_3d.json, verification_report_v2.json)
├── 05_provenance/ (LICENSE_AND_SOURCES.md, REVISION_LOG.md)
└── MANIFEST.sha256
```

## Run Locally / Re-render
- Open `03_reference_solution/index.html` directly in Chrome/Safari/Firefox (all assets are relative local files).
- Re-render `1080p30` MP4 & verification JSON (requires `python3`, `playwright`, `pillow`, Chrome, and `ffmpeg`): `python3 04_rubric_and_tests/render_and_verify_v2.py`.
- Regenerate original audio + FFT JSON (requires `numpy`): `python3 02_input_assets/synth_track_and_fft.py`.

## License
Original work by **PaperGrid27** under the **MIT License**, with explicit permission for AI model training, fine-tuning, evaluation, and modification.
