# KEPLER K1 — Blender 5.3 Cycles 3D Commercial Master (v2.0)

Fully procedural, ray-traced 18-second hardware commercial film rendered in **Blender 5.3.0 Cycles** (`METAL` GPU / OpenImageDenoise), composited with Swiss typography and callouts via Pillow, and mastered with synthesized 48 kHz stereo mechanical foley via FFmpeg two-pass `loudnorm`.

## Deliverables in This Folder
- `kepler_k1_3d_commercial_720p24.mp4` — Master H.264/AAC film (`1280×720 @ 24 fps`, `18.000 s`, `6.03 MB`, `-14.50 LUFS`, `-2.82 dBTP`, `48 kHz` stereo, `0` black frames, `0` silence gaps `> 0.5s`)
- `contact_sheet_3d_3x2.png` — 6-shot visual audit sheet (`frames 28, 112, 214, 296, 356, 414`)
- `hero_lookdev_v7.png` — Approved hero lookdev still (`89/100 PASS` isolated blind check)
- `build_kepler_film.py` — Portable procedural 3D modeling, materials, micro-cement cyclorama, 6-layer exploded animation, lighting & camera script
- `compose_kepler_film.py` — Frame overlay compositor (Swiss typography + seamless scrims + exploded callouts), 48 kHz stereo foley synthesizer, FFmpeg encoder & loudness master
- `textures/dial_{albedo,emit,rough}_v5.png` — Original procedural OLED dial maps

## Honest Known Limitations
- **Resolution/FPS**: Native master is `1280×720 @ 24 fps` (1080p/30fps re-render available from `build_kepler_film.py` on buyer request).
- **Shot 2 OLED Readout**: The amber jewel pip rotates through 10 detent steps around the collar, while the inner `18:40` dial readout stays a static texture during the spin (animated readout texture available on request).
- **Audio**: Procedurally synthesized stereo mechanical foley (not live studio foley recordings).

## Reproducing from Source
Requirements: Blender 5.3+, Python 3 with Pillow (`PIL`), FFmpeg with `libx264` & `loudnorm`.

```bash
# 1. Diagnostic 3-frame render check
blender --background --python build_kepler_film.py -- --mode test

# 2. Full 432-frame Cycles PNG sequence render (resumable)
blender --background --python build_kepler_film.py -- --mode full

# 3. Composite typography, synthesize 48 kHz foley, encode & master MP4
python3 compose_kepler_film.py
```
