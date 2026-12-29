# Binary Acceptance Rubric (18 × YES/NO) — AURA NO. 04 (3D Music Visualizer)

| # | Criterion | Target | Status | Evidence |
| ---: | :--- | :--- | :---: | :--- |
| 1 | Zero external CDN / Three.js / webfont dependencies | `0` external URLs | YES | `03_reference_solution/index.html` |
| 2 | Exact duration `16.0s` (±0.1s) | `16.000s` | YES | `verification_report_3d.json` |
| 3 | Exact video format (`1280×720`, `30fps`, `h264`, `yuv420p`) | All match | YES | `verification_report_3d.json` |
| 4 | Exact audio format (`48 kHz`, `2 ch` stereo, `AAC`) | All match | YES | `verification_report_3d.json` |
| 5 | Loudness & True Peak safe (`-14.5 ± 0.5 LUFS`, `<= -2.5 dBTP`) | `-14.5 LUFS / -3.0 dBTP` | YES | `verification_report_3d.json` |
| 6 | Zero black segments (`blackdetect d=0.1`) | `0` | YES | `verification_report_3d.json` |
| 7 | Zero unintended silence (`silencedetect -45dB d=0.5s`) | `0` | YES | `verification_report_3d.json` |
| 8 | Zero JS runtime / WebGL2 console errors | `0` | YES | `verification_report_3d.json` |
| 9 | Byte-exact deterministic `window.renderAtTime(6.53)` | Identical SHA-256 | YES | `20e696edceb0ad33` |
| 10 | Real 480-frame FFT-driven spectrum, VU needles & tube glow | Verified from `aura_track.wav` | YES | `02_input_assets/synth_track_and_fft.py` |
| 11 | Independent stereo VU deflection (`L` vs `R` match telemetry) | Verified (`05`: `L -8 / R -13`) | YES | `contact_sheet_3d_3x2.png` |
| 12 | Continuous authentic `33⅓ RPM` vinyl label rotation across acts | Verified `01 -> 06` | YES | `contact_sheet_3d_3x2.png` |
| 13 | Inter-act camera motion diffs all meaningful (`> 2.0`) | `[10.53–22.25]` | YES | `verification_report_3d.json` |
| 14 | Isolated visual blind review hero lookdev gate (`>= 80`) | `83 / 100 PASS` | YES | `hero_lookdev_v5.png` |
| 15 | Isolated visual blind review 6-panel composite gate (`>= 80`) | `84 / 100 PASS` | YES | `contact_sheet_3d_3x2.png` |
| 16 | Second palette (`Obsidian Chrome`) renders cleanly w/ synced subtitle | Verified DOM + PNG | YES | `obsidian_mode_check.png` |
| 17 | Clean 5-folder benchmark layout + `MANIFEST.sha256` | Complete | YES | `MANIFEST.sha256` |
| 18 | Original copyright & MIT + explicit AI training grant | Disclosed | YES | `05_provenance/LICENSE_AND_SOURCES.md` |

## Honest Boundaries & `NOT_VERIFIED` Scope
- Minor visual notes retained from blind review: Act 4 overhead shot grazes the bottom-left foot pad edge; other 5 shots use conservative dolly angles; the contact sheet header contains 1 missing glyph box (MP4 frame pixels are clean); `obsidian_mode_check.png` was captured immediately prior to syncing the `.hud-sub` subtitle string to `Ebonized Ash & Brushed Chrome` (DOM switch subsequently re-verified with `0` JS errors).
- External human-ear speaker auditioning and full-speed 30 fps desktop playback review remain `NOT_VERIFIED` (authored agent inspected all 16 seconds at 1 fps + audio track directly).
