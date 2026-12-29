#!/usr/bin/env python3
"""Compose an original 16.0s 120 BPM warm ambient-synthwave track & extract exact 480-frame FFT bands."""
import json
import math
import pathlib
import struct
import wave
import numpy as np

OUT = pathlib.Path(__file__).resolve().parent
SR = 48000
DUR = 16.0
FPS = 30
FRAMES = int(DUR * FPS)
BPM = 120.0
BEAT = 60.0 / BPM # 0.5s


def compose() -> tuple[np.ndarray, np.ndarray]:
    n = int(SR * DUR)
    t = np.arange(n, dtype=np.float64) / SR
    L = np.zeros(n, dtype=np.float64)
    R = np.zeros(n, dtype=np.float64)

    # Chord progression: Am9 -> Fmaj7 -> Cmaj9 -> Em7 (4s per chord = 8 beats)
    chords = [
        (0.0, [220.0, 261.63, 329.63, 392.0, 493.88]),
        (4.0, [174.61, 220.0, 261.63, 329.63, 392.0]),
        (8.0, [130.81, 196.0, 246.94, 293.66, 329.63]),
        (12.0, [164.81, 196.0, 246.94, 293.66, 392.0]),
    ]
    for start, freqs in chords:
        i0, i1 = int(start * SR), int((start + 4.0) * SR)
        lt = t[i0:i1] - start
        env = np.minimum(1.0, lt / 0.25) * np.minimum(1.0, (4.0 - lt) / 0.35)
        pad_l = np.zeros_like(lt)
        pad_r = np.zeros_like(lt)
        for idx, f in enumerate(freqs):
            det = 1.0 + (idx - 2) * 0.0022
            sig = np.sin(2 * np.pi * f * lt) * 0.55 + np.sin(2 * np.pi * f * det * lt) * 0.45
            pan = 0.28 + 0.44 * (idx / (len(freqs) - 1))
            pad_l += sig * math.sqrt(1 - pan)
            pad_r += sig * math.sqrt(pan)
        L[i0:i1] += pad_l * env * 0.065
        R[i0:i1] += pad_r * env * 0.065

    # Warm analog kick on every beat (0..31)
    for b in range(int(DUR / BEAT)):
        s = b * BEAT
        i0 = int(s * SR)
        klen = min(n - i0, int(0.32 * SR))
        kt = np.arange(klen) / SR
        f_sweep = 48.0 + 98.0 * np.exp(-kt * 26.0)
        phase = 2 * np.pi * np.cumsum(f_sweep) / SR
        kick = np.sin(phase) * np.exp(-kt * 9.5) * np.minimum(1.0, kt / 0.004)
        L[i0:i0+klen] += kick * 0.36
        R[i0:i0+klen] += kick * 0.36

    # Soft Rhodes-style arpeggio on eighth notes (16th variation on bars 3-4)
    arp_patterns = [
        [440.0, 523.25, 659.25, 493.88, 523.25, 392.0, 659.25, 523.25],
        [349.23, 440.0, 523.25, 659.25, 440.0, 523.25, 392.0, 440.0],
        [392.0, 493.88, 587.33, 659.25, 493.88, 587.33, 392.0, 523.25],
        [329.63, 392.0, 493.88, 587.33, 493.88, 392.0, 329.63, 293.66],
    ]
    for step in range(int(DUR / 0.25)):
        s = step * 0.25
        bar = min(3, int(s // 4.0))
        freq = arp_patterns[bar][step % 8]
        i0 = int(s * SR)
        alen = min(n - i0, int(0.42 * SR))
        at = np.arange(alen) / SR
        bell = (np.sin(2 * np.pi * freq * at) + 0.32 * np.sin(2 * np.pi * freq * 2 * at) * np.exp(-at * 12.0)) * np.exp(-at * 6.5) * np.minimum(1.0, at / 0.008)
        pan = 0.5 + 0.32 * math.sin(step * 0.9)
        L[i0:i0+alen] += bell * 0.14 * math.sqrt(1 - pan)
        R[i0:i0+alen] += bell * 0.14 * math.sqrt(pan)

    # Crisp vinyl-dust shaker on off-beats
    rng = np.random.default_rng(3435)
    for step in range(int(DUR / 0.25)):
        if step % 2 == 1:
            s = step * 0.25
            i0 = int(s * SR)
            slen = min(n - i0, int(0.065 * SR))
            st = np.arange(slen) / SR
            noise = rng.uniform(-1, 1, slen)
            # Crude high-pass via first difference
            hp = np.diff(noise, prepend=0.0) * np.exp(-st * 62.0)
            L[i0:i0+slen] += hp * 0.075
            R[i0:i0+slen] += hp * 0.065

    # Master fade in/out + soft saturation
    master_env = np.minimum(1.0, t / 0.25) * np.minimum(1.0, (DUR - t) / 0.85)
    L = np.tanh(L * master_env * 1.25) * 0.88
    R = np.tanh(R * master_env * 1.25) * 0.88
    return L, R


def extract_fft(L: np.ndarray, R: np.ndarray) -> dict:
    mono = 0.5 * (L + R)
    win_size = 2048
    hann = np.hanning(win_size)
    freqs = np.fft.rfftfreq(win_size, 1.0 / SR)
    band_edges = np.geomspace(38.0, 11000.0, 49) # 48 log-spaced spectrum bars
    frames = []
    for f in range(FRAMES):
        center = int((f / FPS) * SR)
        i0 = max(0, center - win_size // 2)
        seg = mono[i0:i0+win_size]
        if len(seg) < win_size:
            seg = np.pad(seg, (0, win_size - len(seg)))
        spec = np.abs(np.fft.rfft(seg * hann)) / (win_size * 0.25)
        bars = []
        for b in range(48):
            mask = (freqs >= band_edges[b]) & (freqs < band_edges[b+1])
            val = float(np.mean(spec[mask])) if np.any(mask) else 0.0
            bars.append(round(min(1.0, math.sqrt(val) * 1.65), 4))
        low = float(np.mean(bars[:12]))
        mid = float(np.mean(bars[12:30]))
        high = float(np.mean(bars[30:]))
        rms_l = float(np.sqrt(np.mean(L[i0:i0+len(seg)]**2))) if len(seg) else 0.0
        rms_r = float(np.sqrt(np.mean(R[i0:i0+len(seg)]**2))) if len(seg) else 0.0
        frames.append({
            "t": round(f / FPS, 4),
            "low": round(min(1.0, low * 1.15), 4),
            "mid": round(min(1.0, mid * 1.25), 4),
            "high": round(min(1.0, high * 1.35), 4),
            "rms_l": round(min(1.0, rms_l * 2.8), 4),
            "rms_r": round(min(1.0, rms_r * 2.8), 4),
            "bars": bars,
        })
    return {"title": "AURA NO. 04 · WARM TAPE", "bpm": BPM, "fps": FPS, "duration": DUR, "frames": frames}


def main() -> None:
    L, R = compose()
    wav_path = OUT / "aura_track.wav"
    inter = np.empty(len(L) * 2, dtype=np.int16)
    inter[0::2] = np.clip(L * 32767, -32767, 32767).astype(np.int16)
    inter[1::2] = np.clip(R * 32767, -32767, 32767).astype(np.int16)
    with wave.open(str(wav_path), "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR)
        wf.writeframes(inter.tobytes())
    data = extract_fft(L, R)
    (OUT / "track_fft.json").write_text(json.dumps(data, separators=(",", ":")), encoding="utf-8")
    # Also embed as JS global so index.html works from file:// without CORS errors!
    (OUT / "track_fft.js").write_text("window.AURA_FFT = " + json.dumps(data, separators=(",", ":")) + ";\n", encoding="utf-8")
    print(f"SYNTH_DONE: {wav_path.stat().st_size/1024:.1f} KB WAV, {len(data['frames'])} FFT frames")


if __name__ == "__main__":
    main()
