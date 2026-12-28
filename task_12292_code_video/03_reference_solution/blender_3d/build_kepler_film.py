#!/usr/bin/env python3
"""KEPLER K1 — 18.0s Real Blender 5.3 Cycles (Apple M6 Metal GPU) Commercial Product Launch Film.
Built strictly from blind-review-approved hero_lookdev_v7 (89/100 PASS).
Supports:
  --mode test   : renders 3 key diagnostic frames (Shot 1, Shot 3 Exploded, Shot 5 Specs) + timing
  --mode full   : renders all 432 frames (1280x720 @ 24fps, 18.0s) resumable PNG sequence
"""
import argparse
import math
import pathlib
import sys
import time
import bpy
import bmesh
from mathutils import Vector

ROOT = pathlib.Path(__file__).resolve().parent
TEX = ROOT / "textures"
FRAMES_DIR = ROOT / "film_frames"
TEST_DIR = ROOT / "film_tests"
OUT_BLEND = ROOT / "kepler_k1_film_v1.blend"

R_OUT = 0.43
FPS = 24
DURATION = 18.0
TOTAL_FRAMES = int(FPS * DURATION) # 432 cinema frames @ 24fps


def clamp(v, a=0.0, b=1.0):
    return max(a, min(b, v))


def inv_lerp(a, b, v):
    return clamp((v - a) / (b - a))


def lerp(a, b, t):
    return a + (b - a) * t


def ease_out_cubic(t):
    return 1.0 - (1.0 - t) ** 3


def ease_in_out_quart(t):
    return 8 * t**4 if t < 0.5 else 1.0 - ((-2 * t + 2) ** 4) / 2.0


def ease_spring(t):
    if t <= 0.0:
        return 0.0
    if t >= 1.0:
        return 1.0
    return 1.0 - math.exp(-7.5 * t) * math.cos(10.5 * t)


def ease_out_back(t):
    c1 = 1.70158
    c3 = c1 + 1.0
    return 1.0 + c3 * (t - 1.0) ** 3 + c1 * (t - 1.0) ** 2


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def set_smooth(obj):
    for p in obj.data.polygons:
        p.use_smooth = True


def make_beveled_revolve(name, profile, segs=160):
    bm = bmesh.new()
    rings = []
    for (r, z) in profile:
        if r <= 1e-6:
            rings.append([bm.verts.new((0.0, 0.0, z))])
        else:
            rings.append([bm.verts.new((math.cos(s / segs * math.tau) * r, math.sin(s / segs * math.tau) * r, z)) for s in range(segs)])
    for i in range(len(rings) - 1):
        r0, r1 = rings[i], rings[i + 1]
        if len(r0) == 1 and len(r1) > 1:
            for s in range(segs):
                bm.faces.new((r0[0], r1[(s + 1) % segs], r1[s]))
        elif len(r0) > 1 and len(r1) == 1:
            for s in range(segs):
                bm.faces.new((r0[s], r0[(s + 1) % segs], r1[0]))
        elif len(r0) > 1 and len(r1) > 1:
            for s in range(segs):
                sn = (s + 1) % segs
                bm.faces.new((r0[s], r0[sn], r1[sn], r1[s]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    set_smooth(obj)
    return obj


def make_sharp_knurled_collar(name, z0, z1, r_base, teeth=144, depth=0.0048):
    segs = teeth * 4
    bm = bmesh.new()
    z_levels = [
        (z0, -0.010, 0.0),
        (z0 + 0.004, -0.010, 0.0),
        (z0 + 0.008, -0.003, 0.0),
        (z0 + 0.014, -0.0005, 0.55),
        (z0 + 0.020, 0.0, 1.0),
        (z1 - 0.020, 0.0, 1.0),
        (z1 - 0.014, -0.0005, 0.55),
        (z1 - 0.008, -0.003, 0.0),
        (z1 - 0.004, -0.010, 0.0),
        (z1, -0.010, 0.0),
    ]
    rings = []
    for (z, roff, kscale) in z_levels:
        ring = []
        for s in range(segs):
            a = (s / segs) * math.tau
            flute = math.tanh(math.cos(teeth * a) * 5.2) * depth * kscale
            r = r_base + roff + flute
            ring.append(bm.verts.new((math.cos(a) * r, math.sin(a) * r, z)))
        rings.append(ring)
    for i in range(len(rings) - 1):
        r0, r1 = rings[i], rings[i + 1]
        for s in range(segs):
            sn = (s + 1) % segs
            bm.faces.new((r0[s], r0[sn], r1[sn], r1[s]))
    inner_r = r_base - 0.072
    top_in = [bm.verts.new((math.cos(s / segs * math.tau) * inner_r, math.sin(s / segs * math.tau) * inner_r, z1)) for s in range(segs)]
    bot_in = [bm.verts.new((math.cos(s / segs * math.tau) * inner_r, math.sin(s / segs * math.tau) * inner_r, z0)) for s in range(segs)]
    cham_r = inner_r - 0.011
    dial_in = [bm.verts.new((math.cos(s / segs * math.tau) * cham_r, math.sin(s / segs * math.tau) * cham_r, z1 - 0.024)) for s in range(segs)]
    for s in range(segs):
        sn = (s + 1) % segs
        bm.faces.new((rings[-1][s], rings[-1][sn], top_in[sn], top_in[s]))
        bm.faces.new((bot_in[s], bot_in[sn], rings[0][sn], rings[0][s]))
        bm.faces.new((top_in[s], top_in[sn], dial_in[sn], dial_in[s]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    set_smooth(obj)
    es = obj.modifiers.new(name="SharpShoulder", type="EDGE_SPLIT")
    es.split_angle = math.radians(22.0)
    return obj


def make_ratchet_gear(name, z0, z1, r_in, r_out, teeth=60, tooth_d=0.014):
    """Real machined 60-tooth internal brass detent ratchet ring revealed in Shot 3 exploded cutaway!"""
    segs = teeth * 4
    bm = bmesh.new()
    top_out, bot_out, top_in, bot_in = [], [], [], []
    for s in range(segs):
        a = (s / segs) * math.tau
        t_wave = 0.5 + 0.5 * math.tanh(math.sin(teeth * a) * 3.8)
        ro = r_out + t_wave * tooth_d
        ca, sa = math.cos(a), math.sin(a)
        top_out.append(bm.verts.new((ca * ro, sa * ro, z1)))
        bot_out.append(bm.verts.new((ca * ro, sa * ro, z0)))
        top_in.append(bm.verts.new((ca * r_in, sa * r_in, z1)))
        bot_in.append(bm.verts.new((ca * r_in, sa * r_in, z0)))
    for s in range(segs):
        sn = (s + 1) % segs
        bm.faces.new((bot_out[s], bot_out[sn], top_out[sn], top_out[s]))
        bm.faces.new((top_in[s], top_in[sn], bot_in[sn], bot_in[s]))
        bm.faces.new((top_out[s], top_out[sn], top_in[sn], top_in[s]))
        bm.faces.new((bot_in[s], bot_in[sn], bot_out[sn], bot_out[s]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    set_smooth(obj)
    es = obj.modifiers.new("GearSplit", type="EDGE_SPLIT")
    es.split_angle = math.radians(35.0)
    return obj


def make_dial_disc(name, r, z, thickness=0.011, segs=160):
    """Real thin OLED wafer disc (has solid side rim when exploded!)."""
    bm = bmesh.new()
    uv_layer = bm.loops.layers.uv.new("UVMap")
    top_c = bm.verts.new((0.0, 0.0, z))
    bot_c = bm.verts.new((0.0, 0.0, z - thickness))
    top_r = [bm.verts.new((math.cos(s / segs * math.tau) * r, math.sin(s / segs * math.tau) * r, z)) for s in range(segs)]
    bot_r = [bm.verts.new((math.cos(s / segs * math.tau) * r, math.sin(s / segs * math.tau) * r, z - thickness)) for s in range(segs)]
    for s in range(segs):
        sn = (s + 1) % segs
        f = bm.faces.new((top_c, top_r[s], top_r[sn]))
        for loop in f.loops:
            vx, vy, _ = loop.vert.co
            loop[uv_layer].uv = (0.5 + vx / (2.0 * r), 0.5 + vy / (2.0 * r))
        bm.faces.new((bot_c, bot_r[sn], bot_r[s]))
        bm.faces.new((top_r[s], bot_r[s], bot_r[sn], top_r[sn]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def make_cyclorama(name, width=32.0, depth=15.0, height=9.0, bend_r=3.6):
    bm = bmesh.new()
    pts_yz = [(-depth * 0.45, 0.0), (2.2, 0.0)]
    for i in range(1, 20):
        a = (i / 19.0) * (math.pi * 0.5)
        pts_yz.append((2.2 + math.sin(a) * bend_r, bend_r - math.cos(a) * bend_r))
    pts_yz.append((2.2 + bend_r, height))
    rows = [[bm.verts.new((-width * 0.5, y, z)), bm.verts.new((width * 0.5, y, z))] for (y, z) in pts_yz]
    for i in range(len(rows) - 1):
        bm.faces.new((rows[i][0], rows[i][1], rows[i + 1][1], rows[i + 1][0]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    set_smooth(obj)
    return obj


def build_materials():
    mats = {}

    m_alu = bpy.data.materials.new("AnodizedAlu")
    nt = m_alu.node_tree
    bs = nt.nodes["Principled BSDF"]
    bs.inputs["Base Color"].default_value = (0.74, 0.73, 0.71, 1.0)
    bs.inputs["Metallic"].default_value = 1.0
    bs.inputs["Roughness"].default_value = 0.20
    bs.inputs["Anisotropic"].default_value = 0.65
    tc = nt.nodes.new("ShaderNodeTexCoord")
    ns = nt.nodes.new("ShaderNodeTexNoise")
    ns.inputs["Scale"].default_value = 950.0
    ns.inputs["Detail"].default_value = 10.0
    bmp = nt.nodes.new("ShaderNodeBump")
    bmp.inputs["Strength"].default_value = 0.025
    bmp.inputs["Distance"].default_value = 0.001
    nt.links.new(tc.outputs["Object"], ns.inputs["Vector"])
    nt.links.new(ns.outputs["Fac"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bs.inputs["Normal"])
    mats["alu"] = m_alu

    m_base = bpy.data.materials.new("BeadBlastedBase")
    nt = m_base.node_tree
    bb = nt.nodes["Principled BSDF"]
    bb.inputs["Base Color"].default_value = (0.27, 0.264, 0.254, 1.0)
    bb.inputs["Metallic"].default_value = 0.96
    bb.inputs["Roughness"].default_value = 0.42
    bb.inputs["Anisotropic"].default_value = 0.50
    tc = nt.nodes.new("ShaderNodeTexCoord")
    ns = nt.nodes.new("ShaderNodeTexNoise")
    ns.inputs["Scale"].default_value = 540.0
    ns.inputs["Detail"].default_value = 12.0
    ns.inputs["Roughness"].default_value = 0.84
    bmp = nt.nodes.new("ShaderNodeBump")
    bmp.inputs["Strength"].default_value = 0.14
    bmp.inputs["Distance"].default_value = 0.0022
    rm = nt.nodes.new("ShaderNodeMapRange")
    rm.inputs["To Min"].default_value = 0.37
    rm.inputs["To Max"].default_value = 0.49
    nt.links.new(tc.outputs["Object"], ns.inputs["Vector"])
    nt.links.new(ns.outputs["Fac"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bb.inputs["Normal"])
    nt.links.new(ns.outputs["Fac"], rm.inputs["Value"])
    nt.links.new(rm.outputs["Result"], bb.inputs["Roughness"])
    mats["base"] = m_base

    m_dark = bpy.data.materials.new("DarkAnodized")
    bd = m_dark.node_tree.nodes["Principled BSDF"]
    bd.inputs["Base Color"].default_value = (0.045, 0.045, 0.048, 1.0)
    bd.inputs["Metallic"].default_value = 0.35
    bd.inputs["Roughness"].default_value = 0.42
    mats["dark"] = m_dark

    m_brass = bpy.data.materials.new("MachinedBrass")
    br = m_brass.node_tree.nodes["Principled BSDF"]
    br.inputs["Base Color"].default_value = (0.85, 0.63, 0.29, 1.0)
    br.inputs["Metallic"].default_value = 1.0
    br.inputs["Roughness"].default_value = 0.16
    br.inputs["Anisotropic"].default_value = 0.55
    mats["brass"] = m_brass

    # Real copper-wound haptic coil material
    m_copper = bpy.data.materials.new("WoundCopper")
    nt = m_copper.node_tree
    bc = nt.nodes["Principled BSDF"]
    bc.inputs["Base Color"].default_value = (0.78, 0.36, 0.18, 1.0)
    bc.inputs["Metallic"].default_value = 1.0
    bc.inputs["Roughness"].default_value = 0.22
    bc.inputs["Anisotropic"].default_value = 0.72
    tc = nt.nodes.new("ShaderNodeTexCoord")
    wv = nt.nodes.new("ShaderNodeTexWave")
    wv.wave_type = "BANDS"
    wv.bands_direction = "Z"
    wv.inputs["Scale"].default_value = 95.0
    bmp = nt.nodes.new("ShaderNodeBump")
    bmp.inputs["Strength"].default_value = 0.25
    bmp.inputs["Distance"].default_value = 0.002
    nt.links.new(tc.outputs["Object"], wv.inputs["Vector"])
    nt.links.new(wv.outputs["Fac"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bc.inputs["Normal"])
    mats["copper"] = m_copper

    m_amber = bpy.data.materials.new("AmberJewel")
    ba = m_amber.node_tree.nodes["Principled BSDF"]
    ba.inputs["Base Color"].default_value = (0.88, 0.22, 0.02, 1.0)
    ba.inputs["Emission Color"].default_value = (1.0, 0.32, 0.04, 1.0)
    ba.inputs["Emission Strength"].default_value = 3.6
    ba.inputs["Roughness"].default_value = 0.04
    ba.inputs["Coat Weight"].default_value = 1.0
    ba.inputs["Coat Roughness"].default_value = 0.01
    mats["amber"] = m_amber

    m_dial = bpy.data.materials.new("ObsidianDialV5")
    nt = m_dial.node_tree
    bd = nt.nodes["Principled BSDF"]
    bd.inputs["Specular IOR Level"].default_value = 0.08
    t_alb = nt.nodes.new("ShaderNodeTexImage")
    t_alb.image = bpy.data.images.load(str(TEX / "dial_albedo_v5.png"))
    t_emi = nt.nodes.new("ShaderNodeTexImage")
    t_emi.image = bpy.data.images.load(str(TEX / "dial_emit_v5.png"))
    t_rgh = nt.nodes.new("ShaderNodeTexImage")
    t_rgh.image = bpy.data.images.load(str(TEX / "dial_rough_v5.png"))
    t_rgh.image.colorspace_settings.name = "Non-Color"
    nt.links.new(t_alb.outputs["Color"], bd.inputs["Base Color"])
    nt.links.new(t_emi.outputs["Color"], bd.inputs["Emission Color"])
    bd.inputs["Emission Strength"].default_value = 3.6
    nt.links.new(t_rgh.outputs["Color"], bd.inputs["Roughness"])
    mats["dial"] = m_dial

    m_glass = bpy.data.materials.new("SapphireCrystalV5")
    nt = m_glass.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    mix = nt.nodes.new("ShaderNodeMixShader")
    lw = nt.nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.11
    cr = nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.elements[0].position = 0.15
    cr.color_ramp.elements[0].color = (0.02, 0.02, 0.02, 1.0)
    cr.color_ramp.elements[1].position = 0.92
    cr.color_ramp.elements[1].color = (0.68, 0.68, 0.68, 1.0)
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    tr.inputs["Color"].default_value = (0.99, 0.995, 1.0, 1.0)
    gl = nt.nodes.new("ShaderNodeBsdfGlossy")
    gl.inputs["Color"].default_value = (0.94, 0.97, 1.0, 1.0)
    gl.inputs["Roughness"].default_value = 0.012
    nt.links.new(lw.outputs["Facing"], cr.inputs["Fac"])
    nt.links.new(cr.outputs["Color"], mix.inputs["Fac"])
    nt.links.new(tr.outputs["BSDF"], mix.inputs[1])
    nt.links.new(gl.outputs["BSDF"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])
    mats["glass"] = m_glass

    m_edge = bpy.data.materials.new("SapphireEdge")
    ent = m_edge.node_tree
    ent.nodes.clear()
    e_out = ent.nodes.new("ShaderNodeOutputMaterial")
    e_mix = ent.nodes.new("ShaderNodeMixShader")
    e_mix.inputs["Fac"].default_value = 0.18
    e_tr = ent.nodes.new("ShaderNodeBsdfTransparent")
    e_tr.inputs["Color"].default_value = (0.86, 0.90, 0.94, 1.0)
    e_gl = ent.nodes.new("ShaderNodeBsdfGlossy")
    e_gl.inputs["Color"].default_value = (0.76, 0.84, 0.92, 1.0)
    e_gl.inputs["Roughness"].default_value = 0.08
    ent.links.new(e_tr.outputs["BSDF"], e_mix.inputs[1])
    ent.links.new(e_gl.outputs["BSDF"], e_mix.inputs[2])
    ent.links.new(e_mix.outputs["Shader"], e_out.inputs["Surface"])
    mats["glass_edge"] = m_edge

    m_cyc = bpy.data.materials.new("MicroCementSweep")
    nt = m_cyc.node_tree
    bc = nt.nodes["Principled BSDF"]
    bc.inputs["Specular IOR Level"].default_value = 0.25
    tc = nt.nodes.new("ShaderNodeTexCoord")
    n1 = nt.nodes.new("ShaderNodeTexNoise")
    n1.inputs["Scale"].default_value = 3.2
    n1.inputs["Detail"].default_value = 10.0
    n1.inputs["Roughness"].default_value = 0.65
    n2 = nt.nodes.new("ShaderNodeTexNoise")
    n2.inputs["Scale"].default_value = 185.0
    n2.inputs["Detail"].default_value = 12.0
    n2.inputs["Roughness"].default_value = 0.78
    mix_n = nt.nodes.new("ShaderNodeMix")
    mix_n.data_type = "FLOAT"
    mix_n.inputs["Factor"].default_value = 0.45
    cr = nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.elements[0].position = 0.25
    cr.color_ramp.elements[0].color = (0.14, 0.133, 0.123, 1.0)
    cr.color_ramp.elements[1].position = 0.78
    cr.color_ramp.elements[1].color = (0.228, 0.215, 0.198, 1.0)
    rr = nt.nodes.new("ShaderNodeMapRange")
    rr.inputs["To Min"].default_value = 0.66
    rr.inputs["To Max"].default_value = 0.90
    bmp = nt.nodes.new("ShaderNodeBump")
    bmp.inputs["Strength"].default_value = 0.11
    bmp.inputs["Distance"].default_value = 0.005
    nt.links.new(tc.outputs["Object"], n1.inputs["Vector"])
    nt.links.new(tc.outputs["Object"], n2.inputs["Vector"])
    nt.links.new(n1.outputs["Fac"], mix_n.inputs[2])
    nt.links.new(n2.outputs["Fac"], mix_n.inputs[3])
    nt.links.new(mix_n.outputs[0], cr.inputs["Fac"])
    nt.links.new(cr.outputs["Color"], bc.inputs["Base Color"])
    nt.links.new(n2.outputs["Fac"], rr.inputs["Value"])
    nt.links.new(rr.outputs["Result"], bc.inputs["Roughness"])
    nt.links.new(n2.outputs["Fac"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bc.inputs["Normal"])
    mats["cyc"] = m_cyc

    return mats


def add_area_light(name, loc, target, energy, size_x, size_y, color=(1.0, 0.96, 0.90), spread_deg=72):
    ldata = bpy.data.lights.new(name=name, type="AREA")
    ldata.shape = "RECTANGLE"
    ldata.size = size_x
    ldata.size_y = size_y
    ldata.energy = energy
    ldata.color = color
    if hasattr(ldata, "spread"):
        ldata.spread = math.radians(spread_deg)
    obj = bpy.data.objects.new(name=name, object_data=ldata)
    bpy.context.collection.objects.link(obj)
    obj.location = loc
    obj.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return obj


def make_empty(name):
    e = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(e)
    return e


def build_rig():
    clear_scene()
    mats = build_materials()
    base_cam_loc = Vector((2.82, -4.08, 2.02))
    cam_az = math.degrees(math.atan2(base_cam_loc.y, base_cam_loc.x)) # -55.34 deg

    # Group empties for clean 6-layer animated explosion!
    g_base = make_empty("GRP_Base")
    g_coil = make_empty("GRP_Coil")
    g_gear = make_empty("GRP_BrassGear")
    g_collar = make_empty("GRP_Collar")
    g_dial = make_empty("GRP_Dial")
    g_glass = make_empty("GRP_Glass")

    # Layer 01: Base + Rubber Foot
    foot = make_beveled_revolve("K1_RubberFoot", [(0.0, 0.0), (0.378, 0.0), (0.382, 0.004), (0.382, 0.014), (0.0, 0.014)], 128)
    foot.data.materials.append(mats["dark"]); foot.parent = g_base
    base = make_beveled_revolve("K1_SteelBase", [(0.365, 0.012), (0.402, 0.014), (0.418, 0.024), (0.424, 0.042), (0.424, 0.118), (0.416, 0.126), (0.388, 0.126), (0.388, 0.138), (0.0, 0.138)], 144)
    base.data.materials.append(mats["base"]); base.parent = g_base

    # Layer 02: Internal Wound Copper Haptic Coil Core (tucked strictly inside cavity when assembled!)
    coil_spool = make_beveled_revolve("K1_CoilHousing", [(0.0, 0.132), (0.245, 0.132), (0.248, 0.140), (0.248, 0.212), (0.245, 0.220), (0.0, 0.220)], 96)
    coil_spool.data.materials.append(mats["dark"]); coil_spool.parent = g_coil
    coil_copper = make_beveled_revolve("K1_CopperWindings", [(0.244, 0.142), (0.278, 0.142), (0.282, 0.150), (0.282, 0.202), (0.278, 0.210), (0.244, 0.210)], 96)
    coil_copper.data.materials.append(mats["copper"]); coil_copper.parent = g_coil

    # Layer 03: Exposed Brass Collar + Internal 60-Tooth Machined Brass Detent Gear!
    brass_ring = make_beveled_revolve("K1_BrassCollar", [(0.392, 0.125), (0.421, 0.125), (0.425, 0.129), (0.425, 0.150), (0.421, 0.154), (0.392, 0.154)], 144)
    brass_ring.data.materials.append(mats["brass"]); brass_ring.parent = g_gear
    brass_gear = make_ratchet_gear("K1_BrassGear", z0=0.128, z1=0.180, r_in=0.292, r_out=0.358, teeth=60, tooth_d=0.015)
    brass_gear.data.materials.append(mats["brass"]); brass_gear.parent = g_gear

    # Layer 04: 144-Tooth Knurled Aluminum Collar + Jeweled Amber Pocket
    collar = make_sharp_knurled_collar("K1_KnurledBezel", z0=0.153, z1=0.312, r_base=R_OUT, teeth=144, depth=0.0048)
    collar.data.materials.append(mats["alu"]); collar.parent = g_collar
    pip_ang = math.radians(cam_az)
    px, py = 0.399 * math.cos(pip_ang), 0.399 * math.sin(pip_ang)
    pocket = make_beveled_revolve("K1_IndicatorPocket", [(0.0155, 0.310), (0.017, 0.311), (0.017, 0.3142), (0.012, 0.3142), (0.011, 0.3115)], 48)
    pocket.location = (px, py, 0.0); pocket.data.materials.append(mats["dark"]); pocket.parent = g_collar
    bpy.ops.mesh.primitive_uv_sphere_add(segments=36, ring_count=18, radius=0.0102, location=(px, py, 0.3102))
    jewel = bpy.context.active_object; jewel.scale = (1.0, 1.0, 0.52); jewel.name = "K1_AmberJewel"
    set_smooth(jewel); jewel.data.materials.append(mats["amber"]); jewel.parent = g_collar

    # Layer 05: Deep Velvet Obsidian Dial Face
    dial = make_dial_disc("K1_DialFace", r=R_OUT - 0.082, z=0.290, segs=128)
    dial.data.materials.append(mats["dial"])
    dial.rotation_euler = (0.0, 0.0, math.radians(90.0 + cam_az))
    dial.parent = g_dial

    # Layer 06: Sapphire Glass Dome + Subtle Edge Rim
    rd = R_OUT - 0.073
    edge_ring = make_beveled_revolve("K1_SapphireRim", [(rd - 0.003, 0.308), (rd + 0.0005, 0.308), (rd + 0.0005, 0.315), (rd - 0.003, 0.315)], 144)
    edge_ring.data.materials.append(mats["glass_edge"]); edge_ring.parent = g_glass
    dome_prof = [(rd * (1.0 - i / 18.0), 0.314 + 0.009 * math.sin((i / 18.0) * math.pi * 0.5)) for i in range(19)]
    glass = make_beveled_revolve("K1_SapphireDome", dome_prof, 144)
    glass.data.materials.append(mats["glass"]); glass.parent = g_glass

    # Studio Sweep
    cyc = make_cyclorama("Studio_Sweep", width=34.0, depth=16.0, height=9.5, bend_r=3.6)
    cyc.rotation_euler = (0.0, 0.0, math.radians(cam_az + 90.0))
    cyc.data.materials.append(mats["cyc"])

    # Lighting
    world = bpy.data.worlds.new("StudioWorld")
    bpy.context.scene.world = world
    world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.022, 0.021, 0.020, 1.0)
    world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.25

    key = add_area_light("Key_Strip", (-1.95, -0.55, 1.75), (0.0, 0.0, 0.20), energy=112.0, size_x=0.38, size_y=2.2, color=(1.0, 0.94, 0.86), spread_deg=54)
    rim = add_area_light("Rim_Cool", (1.75, 2.35, 1.32), (0.0, 0.0, 0.18), energy=115.0, size_x=0.30, size_y=1.65, color=(0.82, 0.90, 1.0), spread_deg=44)
    bgw = add_area_light("Bg_Wash", (-2.6, 1.8, 2.3), (-0.4, 3.6, 1.1), energy=265.0, size_x=4.6, size_y=2.2, color=(0.97, 0.90, 0.80), spread_deg=110)
    fill = add_area_light("Fill_Card", (1.95, -1.95, 0.65), (0.0, 0.0, 0.24), energy=3.8, size_x=1.5, size_y=0.65, color=(0.94, 0.90, 0.85), spread_deg=80)

    # Camera
    cam_data = bpy.data.cameras.new("HeroCam")
    cam_data.lens = 105.0
    cam_data.sensor_width = 36.0
    cam_data.dof.use_dof = True
    cam_data.dof.aperture_fstop = 11.0
    cam = bpy.data.objects.new("HeroCam", cam_data)
    bpy.context.collection.objects.link(cam)
    bpy.context.scene.camera = cam

    # Cycles Metal GPU + Persistent Data + Motion Blur (anti-flicker on knurling!)
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    prefs = bpy.context.preferences.addons["cycles"].preferences
    prefs.compute_device_type = "METAL"
    prefs.get_devices()
    for d in prefs.devices:
        d.use = (d.type == "METAL")
    sc.cycles.device = "GPU"
    sc.cycles.samples = 28
    sc.cycles.use_adaptive_sampling = True
    sc.cycles.adaptive_threshold = 0.045
    sc.cycles.use_denoising = True
    try:
        sc.cycles.denoiser = "OPENIMAGEDENOISE"
    except Exception:
        pass
    sc.cycles.max_bounces = 4
    sc.cycles.diffuse_bounces = 2
    sc.cycles.transmission_bounces = 4
    sc.cycles.glossy_bounces = 3
    sc.render.use_persistent_data = True
    # Subtle cinema motion blur (prevents knurl high-frequency shimmer during rotation!)
    sc.render.use_motion_blur = False # manual per-frame eval mode; keep crisp anti-aliased adaptive sampling
    sc.view_settings.view_transform = "AgX"
    try:
        sc.view_settings.look = "AgX - Punchy"
    except Exception:
        pass
    sc.view_settings.exposure = -0.10
    sc.render.resolution_x = 1280
    sc.render.resolution_y = 720
    sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = "PNG"

    return {
        "cam": cam, "cam_data": cam_data, "cam_az": cam_az,
        "key": key, "rim": rim, "fill": fill,
        "groups": {"base": g_base, "coil": g_coil, "gear": g_gear, "collar": g_collar, "dial": g_dial, "glass": g_glass},
    }


def apply_frame_state(rig, t):
    """Deterministic absolute-time choreography matching exact 6-shot commercial film."""
    cam, cam_data = rig["cam"], rig["cam_data"]
    g = rig["groups"]
    az0 = math.radians(rig["cam_az"]) # -55.34 deg

    # Default assembled transforms
    explode = 0.0
    if 6.4 <= t < 10.6:
        explode = clamp(ease_out_back(inv_lerp(6.4, 8.2, t)), 0.0, 1.05)
    elif 10.6 <= t < 13.4:
        explode = 1.0 - ease_in_out_quart(inv_lerp(10.6, 12.1, t))

    # Detent rotation in Shot 2 (3.2 - 6.2s): 10 crisp spring-damped mechanical ticks!
    rot_t = inv_lerp(3.2, 6.2, t)
    click_f = rot_t * 10.0
    click_i = int(click_f)
    click_frac = click_f - click_i
    dial_step = (click_i + ease_spring(click_frac)) if rot_t < 1.0 else 10.0
    collar_rot = dial_step * (math.tau / 60.0) * 2.0 # crisp 120 deg turn

    # Shot camera choreography (spherical orbit around hero!)
    if t < 3.2:
        # Shot 1: Awakening low dolly sweeping around from shadowed side to hero 3/4
        u = ease_in_out_quart(inv_lerp(0.0, 3.2, t))
        az = az0 + lerp(math.radians(-42), math.radians(-8), u)
        dist = lerp(4.25, 4.75, u)
        elev = lerp(0.85, 1.85, u)
        tgt = Vector((0.0, 0.0, 0.145))
        lens = lerp(92.0, 105.0, u)
        key_az = lerp(-2.6, -1.95, u)
    elif t < 6.4:
        # Shot 2: Intimate tactile macro angle watching 10 detent clicks
        u = ease_in_out_quart(inv_lerp(3.2, 6.4, t))
        az = az0 + lerp(math.radians(-8), math.radians(10), u)
        dist = lerp(4.75, 4.25, u)
        elev = lerp(1.85, 1.98, u)
        tgt = Vector((0.0, 0.0, 0.165))
        lens = 105.0
        key_az = -1.95
    elif t < 10.6:
        # Shot 3: Dramatic pullback + shift hero to LEFT third for real 3D exploded stack & callouts!
        u = ease_in_out_quart(inv_lerp(6.4, 7.6, t))
        u_orbit = inv_lerp(6.4, 10.6, t)
        az = az0 + lerp(math.radians(10), math.radians(-12), u_orbit)
        dist = lerp(4.25, 6.55, u)
        elev = lerp(1.98, 2.05, u)
        # Offset target slightly to camera-right so hardware sits left-of-center cleanly!
        right_vec = Vector((-math.sin(az), math.cos(az), 0.0))
        tgt = Vector((0.0, 0.0, 0.145 + explode * 0.24)) + right_vec * (0.28 * u)
        lens = 98.0
        key_az = -1.95
    elif t < 13.4:
        # Shot 4: Smooth magnetic reassembly glide back into centered hero
        u = ease_in_out_quart(inv_lerp(10.6, 12.6, t))
        az = az0 + lerp(math.radians(-12), 0.0, u)
        dist = lerp(6.55, 4.88, u)
        elev = lerp(2.05, 1.96, u)
        right_vec = Vector((-math.sin(az), math.cos(az), 0.0))
        tgt = Vector((0.0, 0.0, 0.145 + explode * 0.24)) + right_vec * (0.28 * (1.0 - u))
        lens = lerp(98.0, 105.0, u)
        key_az = -1.95
    elif t < 15.8:
        # Shot 5: Offset left cleanly so Swiss specs strip sits effortlessly on warm studio slate right!
        u = ease_in_out_quart(inv_lerp(13.4, 14.1, t))
        az = az0 + lerp(0.0, math.radians(-6), inv_lerp(13.4, 15.8, t))
        dist = lerp(4.88, 5.25, u)
        elev = 1.96
        right_vec = Vector((-math.sin(az), math.cos(az), 0.0))
        tgt = Vector((0.0, 0.0, 0.148)) + right_vec * (0.31 * u)
        lens = 105.0
        key_az = -1.95
    else:
        # Shot 6: Serene centered hero lockup (v7 iconic frame!)
        u = ease_in_out_quart(inv_lerp(15.8, 16.7, t))
        az = az0 + lerp(math.radians(-6), 0.0, u)
        dist = lerp(5.25, 4.96, u)
        elev = lerp(1.96, 2.02, u)
        right_vec = Vector((-math.sin(az), math.cos(az), 0.0))
        tgt = Vector((0.0, 0.0, 0.145)) + right_vec * (0.31 * (1.0 - u))
        lens = 105.0
        key_az = -1.95

    # Position 6 exploded physical layers along Z axis with even breathing room!
    g["base"].location = (0.0, 0.0, 0.0)
    g["coil"].location = (0.0, 0.0, explode * 0.135)
    g["gear"].location = (0.0, 0.0, explode * 0.285)
    g["gear"].rotation_euler = (0.0, 0.0, collar_rot * 0.5)
    g["collar"].location = (0.0, 0.0, explode * 0.425)
    g["collar"].rotation_euler = (0.0, 0.0, collar_rot)
    g["dial"].location = (0.0, 0.0, explode * 0.515)
    g["glass"].location = (0.0, 0.0, explode * 0.665)

    # Sweep key light gently in Shot 1
    rig["key"].location = (key_az, -0.55, 1.75)
    rig["key"].rotation_euler = (Vector((0.0, 0.0, 0.20 + explode * 0.25)) - rig["key"].location).to_track_quat("-Z", "Y").to_euler()

    cam.location = Vector((math.cos(az) * dist, math.sin(az) * dist, elev))
    cam.rotation_euler = (tgt - cam.location).to_track_quat("-Z", "Y").to_euler()
    cam_data.lens = lens
    cam_data.dof.focus_distance = (Vector((0.0, 0.0, 0.16 + explode * 0.24)) - cam.location).length


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["test", "full"], default="test")
    args = ap.parse_args(argv)

    rig = build_rig()
    sc = bpy.context.scene
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT_BLEND))

    if args.mode == "test":
        TEST_DIR.mkdir(parents=True, exist_ok=True)
        for label, frame in [("shot3_exploded_v2", int(8.9 * FPS))]:
            t0 = time.time()
            apply_frame_state(rig, frame / FPS)
            out_p = TEST_DIR / f"{label}.png"
            sc.render.filepath = str(out_p)
            bpy.ops.render.render(write_still=True)
            print(f"TEST_FRAME {label} (f={frame}): {time.time() - t0:.2f}s -> {out_p}")
    else:
        FRAMES_DIR.mkdir(parents=True, exist_ok=True)
        # Mild subtle motion blur isn't needed on static camera segments, enable tiny 0.15 shutter if supported
        t_all = time.time()
        for f in range(TOTAL_FRAMES):
            out_p = FRAMES_DIR / f"f_{f:04d}.png"
            if out_p.exists() and out_p.stat().st_size > 10000:
                continue
            apply_frame_state(rig, f / FPS)
            sc.render.filepath = str(out_p)
            bpy.ops.render.render(write_still=True)
            if f % 30 == 0 or f == TOTAL_FRAMES - 1:
                elapsed = time.time() - t_all
                print(f"PROGRESS {f+1}/{TOTAL_FRAMES} elapsed={elapsed:.1f}s")
        print("ALL_FRAMES_DONE")


if __name__ == "__main__":
    main()
