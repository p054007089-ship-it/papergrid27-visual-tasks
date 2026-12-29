# Original Commission Brief (Visual Coding · Code-Generated Video · Music Visualizer · Hard)

> Original concept showcase **AURA NO. 04 — 3D Analog Turntable & Real-Time FFT Console** by **PaperGrid27**, built with zero external CDN dependencies, zero third-party audio samples, and explicit MIT + AI training grant.

## Round 1: Audiovisual Direction
Deliver a **16.0-second (`1280×720`, `30 fps`, `480` frames, `16:9`) deterministic 3D code-generated music visualization video** paired with an **original 120 BPM stereo ambient-synthwave composition (`aura_track.wav`, 48 kHz 16-bit PCM)**:
- **Aesthetic Mandate**: Reject generic black-background rainbow equalizer bars. Build a tactile physical **American Walnut & Brushed Brass Hi-Fi Console** in a seamless charcoal studio sweep featuring:
  - Spinning 180g vinyl LP with radial anisotropic micro-grooves and a machined strobe-dot platter (`33⅓ RPM`).
  - S-shaped brushed aluminum tonearm, gimbal bearing, brass counterweight, angled headshell, and stylus resting on the groove.
  - Twin classic **KT88 flat-top vacuum tubes** (chrome getter dome crowns, internal mica spacers, vertical support rods, incandescent heaters driven by real-time `low` / `rms`).
  - Twin recessed glass **analog VU meters** (`CHANNEL L` / `CHANNEL R`) with cast needle drop shadows and diagonal glass sheen, deflected independently by real stereo `rms_l` / `rms_r`.
  - **32-band smoked-acrylic amber-to-crimson phosphor FFT meter bridge** mapped 1:1 from `track_fft.json` (`frame.bars[0..31]`, perceptually compressed; zero fake sine oscillation).
- **Editorial Typography**: Minimalist top-left serif wordmark (`AURA NO. 04`), subtle top-right telemetry readout (`LOW / MID / HIGH / VU L / R / TC`), zero boxy control overlays, zero text collision.

## Round 2: Interactivity, Dual Palette & Determinism
1. Expose deterministic **`window.renderAtTime(seconds)`**, **`window.setAuraCine(on)`**, **`window.setAuraView(opts)`**, **`?clean=1`** export mode, and **`?cine=1`** 4-act smooth camera choreography.
2. Provide interactive controls (hidden under `?clean=1`): audio play/pause, timeline scrubber, orbit drag/wheel zoom, 3 camera presets (`Hero`, `Platter`, `Tubes`), and 2 cohesive palettes: **Walnut Amber** and **Obsidian Chrome** (updating both lighting/materials and top-left material subtitle dynamically).
3. Export **`aura_no04_3d_16s_720p.mp4`** (`H.264 / yuv420p` + `48 kHz` stereo AAC normalized to **`-14.5 LUFS`**, True Peak **`<= -2.5 dBTP`**).

## Round 3: Verification & Provenance
- Complete 5-subdirectory package (`01_brief`, `02_input_assets`, `03_reference_solution`, `04_rubric_and_tests`, `05_provenance`), `18` binary `YES/NO` rubric items, executable Playwright/FFmpeg verification script, `3×2` cinematic contact sheet, alternate palette screenshot, `MANIFEST.sha256`, and MIT License with explicit AI training/fine-tuning/modification grant.
