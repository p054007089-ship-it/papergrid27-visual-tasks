#!/usr/bin/env python3
"""Render ONLY Shot 1 + Shot 2 (frames 0..149) of KEPLER K1 with live ticking OLED dial (18:30 -> 18:40)
synced 1:1 with the 10 spring-damped brass detent clicks! Leaves original film_frames/ untouched."""
import argparse
import pathlib
import sys
import time
import bpy

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import build_kepler_film as bkf

ANIM_DIR = ROOT / "textures" / "anim_steps"
OUT_DIR = ROOT / "film_frames_v21"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def get_dial_step(t: float) -> int:
    """Exact sync with collar detent clicks in Shot 2 (t = 3.2 -> 6.2s, 10 clicks -> 18:30..18:40)."""
    if t < 3.2:
        return 0
    if t >= 6.2:
        return 10
    rot_t = (t - 3.2) / 3.0
    # Advance digit slightly past the crisp start of each mechanical click!
    return min(10, int(rot_t * 10.0 + 0.08) + 1)


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["test", "full"], default="test")
    args = ap.parse_args(argv)

    rig = bkf.build_rig()
    sc = bpy.context.scene

    # Pre-load all 11 albedo + emit image datablocks once for blazing fast swaps!
    alb_imgs = [bpy.data.images.load(str(ANIM_DIR / f"dial_albedo_s{i:02d}.png"), check_existing=True) for i in range(11)]
    emi_imgs = [bpy.data.images.load(str(ANIM_DIR / f"dial_emit_s{i:02d}.png"), check_existing=True) for i in range(11)]

    nt = bpy.data.materials["ObsidianDialV5"].node_tree
    tex_nodes = [n for n in nt.nodes if n.type == "TEX_IMAGE"]
    t_alb = next(n for n in tex_nodes if n.image and "albedo" in n.image.name)
    t_emi = next(n for n in tex_nodes if n.image and "emit" in n.image.name)

    def render_one(f: int):
        t = f / bkf.FPS
        step = get_dial_step(t)
        t_alb.image = alb_imgs[step]
        t_emi.image = emi_imgs[step]
        bkf.apply_frame_state(rig, t)
        out_p = OUT_DIR / f"f_{f:04d}.png"
        sc.render.filepath = str(out_p)
        bpy.ops.render.render(write_still=True)
        return step, out_p

    if args.mode == "test":
        t0 = time.time()
        for f in [28, 77, 112, 148]:
            tf = time.time()
            step, out_p = render_one(f)
            print(f"TEST f={f:04d} t={f/bkf.FPS:.2f}s step={step:02d} (18:{30+step:02d}) elapsed={time.time()-tf:.2f}s -> {out_p}", flush=True)
        print(f"TEST_TOTAL={time.time()-t0:.2f}s", flush=True)
    else:
        t_all = time.time()
        # Frames 0..149 inclusive (150 frames); frames 150..431 already land on 18:40 identically!
        for f in range(150):
            out_p = OUT_DIR / f"f_{f:04d}.png"
            if out_p.exists() and out_p.stat().st_size > 10000:
                continue
            step, _ = render_one(f)
            if f % 15 == 0 or f == 149:
                print(f"PROGRESS {f+1}/150 step={step:02d} (18:{30+step:02d}) elapsed={time.time()-t_all:.1f}s", flush=True)
        print("SHOT12_V21_DONE", flush=True)


if __name__ == "__main__":
    main()
