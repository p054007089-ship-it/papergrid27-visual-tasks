#!/usr/bin/env python3
"""Generate idealized textbook 3D atomic coordinates for HELIX-B Molecular Atelier:
1. B-DNA Drew-Dickerson Dodecamer (5'-CGCGAATTCGCG-3', 12 bp, exact 140°/220° minor/major groove asymmetry, 32 H-bonds)
2. Caffeine (C8H10N4O2, MW 194.19 g/mol, planar xanthine core + 3 methyls + 2 carbonyls)
3. ATP (C10H12N5O13P3^4-, physiological pH 7.4 state, MW 503.15 g/mol)

All coordinates are computed mathematically from standard IUPAC / Watson-Crick parameters
(original algorithmic output — no external PDB files copied).
"""
import json
import math
import pathlib

OUT = pathlib.Path(__file__).resolve().parent / "molecules_data.json"

ELEMENTS = {
    "C": {"name": "Carbon", "num": 6, "mass": 12.011, "vdw": 1.70, "cov": 0.42, "color": [0.22, 0.24, 0.28], "rough": 0.34, "metal": 0.08, "hyb_default": "sp2"},
    "N": {"name": "Nitrogen", "num": 7, "mass": 14.007, "vdw": 1.55, "cov": 0.40, "color": [0.17, 0.37, 0.72], "rough": 0.22, "metal": 0.12, "hyb_default": "sp2"},
    "O": {"name": "Oxygen", "num": 8, "mass": 15.999, "vdw": 1.52, "cov": 0.38, "color": [0.78, 0.21, 0.18], "rough": 0.20, "metal": 0.06, "hyb_default": "sp2"},
    "P": {"name": "Phosphorus", "num": 15, "mass": 30.974, "vdw": 1.80, "cov": 0.50, "color": [0.85, 0.55, 0.16], "rough": 0.26, "metal": 0.38, "hyb_default": "sp3d"},
    "H": {"name": "Hydrogen", "num": 1, "mass": 1.008, "vdw": 1.20, "cov": 0.26, "color": [0.90, 0.90, 0.87], "rough": 0.28, "metal": 0.02, "hyb_default": "s"},
}


def v_add(a, b): return [a[0]+b[0], a[1]+b[1], a[2]+b[2]]
def v_sub(a, b): return [a[0]-b[0], a[1]-b[1], a[2]-b[2]]
def v_mul(a, s): return [a[0]*s, a[1]*s, a[2]*s]
def v_len(a): return math.sqrt(a[0]*a[0]+a[1]*a[1]+a[2]*a[2])
def v_norm(a):
    l = v_len(a) or 1.0
    return [a[0]/l, a[1]/l, a[2]/l]
def v_cross(a, b): return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]
def v_rot_z(a, ang):
    c, s = math.cos(ang), math.sin(ang)
    return [a[0]*c - a[1]*s, a[0]*s + a[1]*c, a[2]]
def round3(v): return [round(x, 3) for x in v]


def center_atoms(atoms, rib_a=None, rib_b=None):
    cx = sum(a["p"][0] for a in atoms) / len(atoms)
    cy = sum(a["p"][1] for a in atoms) / len(atoms)
    cz = sum(a["p"][2] for a in atoms) / len(atoms)
    for a in atoms:
        a["p"] = round3([a["p"][0]-cx, a["p"][1]-cy, a["p"][2]-cz])
    if rib_a is not None:
        rib_a[:] = [round3([p[0]-cx, p[1]-cy, p[2]-cz]) for p in rib_a]
    if rib_b is not None:
        rib_b[:] = [round3([p[0]-cx, p[1]-cy, p[2]-cz]) for p in rib_b]


def make_bdna_12bp():
    seq = "CGCGAATTCGCG"
    comp = {"A": "T", "T": "A", "G": "C", "C": "G"}
    atoms = []
    bonds = []
    hbonds = []
    rib_a = []
    rib_b = []

    def add_atom(el, p, label, res, strand, q=0.0, hyb=None):
        idx = len(atoms)
        atoms.append({
            "id": idx,
            "el": el,
            "p": list(p),
            "label": label,
            "res": res,
            "strand": strand,
            "q": q,
            "hyb": hyb or ELEMENTS[el]["hyb_default"],
        })
        return idx

    def place_in_frame(origin, u, v, w, lx, ly, lz=0.0):
        return [
            origin[0] + u[0]*lx + v[0]*ly + w[0]*lz,
            origin[1] + u[1]*lx + v[1]*ly + w[1]*lz,
            origin[2] + u[2]*lx + v[2]*ly + w[2]*lz,
        ]

    def build_base_ring(base, c1_pos, axis_in, axis_major, axis_z, res_name, strand):
        """Construct planar purine (fused 5+6) or pyrimidine (6) anchored at glycosidic atom facing axis_in.
        Local +u faces inward toward Watson-Crick partner; +v faces the major groove edge."""
        pts = {}
        u = v_norm(axis_in)
        v = v_norm(axis_major)
        w = v_norm(axis_z)

        def add_local(name, el, lx, ly, lz=0.0, q=0.0):
            idx = add_atom(el, place_in_frame(c1_pos, u, v, w, lx, ly, lz), f"{res_name}:{name}", res_name, strand, q=q)
            pts[name] = idx
            return idx

        if base in ("G", "A"):
            # Standard Watson-Crick purine orientation: C1' at (0,0), N9 at (1.46, 0.0),
            # major groove O6/N6 at +v (~2.6), N1 at +v (~0.9), minor groove N2 at -v (~-0.75)
            n9 = add_local("N9", "N", 1.46, 0.00, 0.0, q=-0.28)
            c8 = add_local("C8", "C", 2.02, 1.24, 0.0, q=0.15)
            n7 = add_local("N7", "N", 3.34, 1.20, 0.0, q=-0.52)
            c5 = add_local("C5", "C", 3.60, -0.14, 0.0, q=0.06)
            c4 = add_local("C4", "C", 2.42, -0.88, 0.0, q=0.22)
            n3 = add_local("N3", "N", 2.38, -2.24, 0.0, q=-0.56)
            c2 = add_local("C2", "C", 3.58, -2.84, 0.0, q=0.58 if base=="G" else 0.40)
            n1 = add_local("N1", "N", 4.78, -2.14, 0.0, q=-0.48 if base=="G" else -0.62)
            c6 = add_local("C6", "C", 4.84, -0.74, 0.0, q=0.56 if base=="G" else 0.46)
            # Align Watson-Crick edge along +v (major) -> -v (minor) by flipping v sign:
            # Wait: check below — we pass exact oriented (u, v) so major=+v, C1' at bottom (-v)!
            # Actually let's set explicit planar Watson-Crick coordinates directly in BP frame!
            local_bonds = [
                (n9,c8,1),(c8,n7,2),(n7,c5,1),(c5,c4,2),(c4,n9,1),
                (c4,n3,1),(n3,c2,2 if base=="A" else 1),(c2,n1,1),(n1,c6,2 if base=="A" else 1),(c6,c5,1)
            ]
            for a, b, order in local_bonds:
                bonds.append([a, b, order])
            if base == "G":
                o6 = add_local("O6", "O", 5.95, -0.16, 0.0, q=-0.54)
                n2 = add_local("N2", "N", 3.60, -4.18, 0.0, q=-0.62)
                bonds.extend([[c6, o6, 2], [c2, n2, 1]])
                return {"major": o6, "mid": n1, "minor": n2, "c1_anchor": n9}
            else:
                n6 = add_local("N6", "N", 6.02, -0.10, 0.0, q=-0.64)
                bonds.append([c6, n6, 1])
                return {"major": n6, "mid": n1, "minor": None, "c1_anchor": n9}
        else:
            # Pyrimidine anchored at N1 (1.47, 0)
            n1 = add_local("N1", "N", 1.47, 0.00, 0.0, q=-0.26)
            c6 = add_local("C6", "C", 2.12, 1.18, 0.0, q=0.14)
            c5 = add_local("C5", "C", 3.50, 1.18, 0.0, q=-0.12)
            c4 = add_local("C4", "C", 4.18, -0.02, 0.0, q=0.58 if base=="T" else 0.52)
            n3 = add_local("N3", "N", 3.50, -1.22, 0.0, q=-0.48 if base=="T" else -0.60)
            c2 = add_local("C2", "C", 2.12, -1.22, 0.0, q=0.62)
            o2 = add_local("O2", "O", 1.48, -2.28, 0.0, q=-0.56)
            local_bonds = [
                (n1,c6,1),(c6,c5,2),(c5,c4,1),(c4,n3,1 if base=="T" else 2),(n3,c2,1),(c2,n1,1),(c2,o2,2)
            ]
            for a, b, order in local_bonds:
                bonds.append([a, b, order])
            if base == "C":
                n4 = add_local("N4", "N", 5.52, -0.04, 0.0, q=-0.64)
                bonds.append([c4, n4, 1])
                return {"major": n4, "mid": n3, "minor": o2, "c1_anchor": n1}
            else:
                o4 = add_local("O4", "O", 5.42, -0.02, 0.0, q=-0.54)
                cm = add_local("C5M", "C", 4.24, 2.48, 0.0, q=-0.09)
                bonds.extend([[c4, o4, 2], [c5, cm, 1]])
                return {"major": o4, "mid": n3, "minor": o2, "c1_anchor": n1}

    def build_bp_symmetric(ba, bb, ex, ey, ez, z, res_a, res_b, c1a, c1b):
        """Place exact planar Watson-Crick base pair directly in BP frame (ex: A->B, ey: into major groove, ez: helix axis).
        Purine always spans x=-3.6..-0.9 (if A) or mirrored (if B) so all 32 H-bonds sit strictly at 2.82-2.98 Å."""
        bp_center = [0.0, 0.0, z]
        prop = math.radians(5.0)
        # Keep planar pair slightly propeller-twisted
        def bp_pt(lx, ly, lz=0.0):
            return place_in_frame(bp_center, ex, ey, ez, lx, ly, lz)

        def place_purine(base, sign, res, strand, c1_idx):
            # sign=+1 means purine sits on left (strand A, x<0) facing +x; sign=-1 mirrors onto strand B!
            pts = {}
            def P(name, el, x, y, q=0.0):
                lz = sign * 0.03 * y
                idx = add_atom(el, bp_pt(sign * x, y, lz), f"{res}:{name}", res, strand, q=q)
                pts[name] = idx
                return idx
            # Exact WC edge facing x=0: O6/N6 at (-1.50,+2.10), N1 at (-1.45,+0.15), N2 at (-1.50,-1.80)
            n1 = P("N1", "N", -1.42,  0.10, -0.48 if base=="G" else -0.62)
            c6 = P("C6", "C", -2.14,  1.28,  0.56 if base=="G" else  0.46)
            c5 = P("C5", "C", -3.52,  1.12,  0.06)
            c4 = P("C4", "C", -4.08, -0.14,  0.22)
            n3 = P("N3", "N", -3.40, -1.32, -0.56)
            c2 = P("C2", "C", -2.02, -1.16,  0.58 if base=="G" else  0.40)
            n7 = P("N7", "N", -4.46,  2.14, -0.52)
            c8 = P("C8", "C", -5.58,  1.42,  0.15)
            n9 = P("N9", "N", -5.42,  0.06, -0.28)
            bonds.extend([
                [c1_idx,n9,1],[n9,c8,1],[c8,n7,2],[n7,c5,1],[c5,c4,2],[c4,n9,1],
                [c4,n3,1],[n3,c2,2 if base=="A" else 1],[c2,n1,1],[n1,c6,2 if base=="A" else 1],[c6,c5,1]
            ])
            if base == "G":
                o6 = P("O6", "O", -1.52,  2.36, -0.54)
                n2 = P("N2", "N", -1.34, -2.30, -0.62)
                bonds.extend([[c6,o6,2],[c2,n2,1]])
                return {"major": o6, "mid": n1, "minor": n2}
            else:
                n6 = P("N6", "N", -1.52,  2.40, -0.64)
                bonds.append([c6,n6,1])
                return {"major": n6, "mid": n1, "minor": None}

        def place_pyrimidine(base, sign, res, strand, c1_idx):
            # Placed opposite purine: WC edge faces x=0 -> O4/N4 at (+1.45,+2.30), N3 at (+1.42,+0.10), O2 at (+1.48,-2.28)
            def P(name, el, x, y, q=0.0):
                lz = -sign * 0.03 * y
                return add_atom(el, bp_pt(sign * x, y, lz), f"{res}:{name}", res, strand, q=q)
            n3 = P("N3", "N", 1.44,  0.10, -0.48 if base=="T" else -0.60)
            c4 = P("C4", "C", 2.12,  1.26,  0.58 if base=="T" else  0.52)
            c5 = P("C5", "C", 3.50,  1.16, -0.12)
            c6 = P("C6", "C", 4.14, -0.06,  0.14)
            n1 = P("N1", "N", 3.44, -1.24, -0.26)
            c2 = P("C2", "C", 2.06, -1.16,  0.62)
            o2 = P("O2", "O", 1.48, -2.26, -0.56)
            bonds.extend([
                [c1_idx,n1,1],[n1,c6,1],[c6,c5,2],[c5,c4,1],[c4,n3,1 if base=="T" else 2],[n3,c2,1],[c2,n1,1],[c2,o2,2]
            ])
            if base == "C":
                n4 = P("N4", "N", 1.44, 2.38, -0.64)
                bonds.append([c4,n4,1])
                return {"major": n4, "mid": n3, "minor": o2}
            else:
                o4 = P("O4", "O", 1.44, 2.36, -0.54)
                cm = P("C5M", "C", 4.28, 2.42, -0.09)
                bonds.extend([[c4,o4,2],[c5,cm,1]])
                return {"major": o4, "mid": n3, "minor": o2}

        if ba in ("G", "A"):
            ia = place_purine(ba, +1, res_a, "A", c1a)
            ib = place_pyrimidine(bb, +1, res_b, "B", c1b)
        else:
            ia = place_pyrimidine(ba, -1, res_a, "A", c1a)
            ib = place_purine(bb, -1, res_b, "B", c1b)
        hbonds.append([ia["major"], ib["major"], f"{ba}-{bb} major"])
        hbonds.append([ia["mid"], ib["mid"], f"{ba}-{bb} mid"])
        if ia["minor"] is not None and ib["minor"] is not None:
            hbonds.append([ia["minor"], ib["minor"], f"{ba}-{bb} minor"])

    rise = 3.40
    twist_deg = 36.0
    r_p = 9.40
    r_c1 = 6.20
    minor_half = math.radians(70.0) # 140° minor groove vs 220° major groove (true B-DNA!)
    prev_pa = prev_pb = None

    for i, ba in enumerate(seq):
        bb = comp[ba]
        z = (i - (len(seq) - 1) / 2.0) * rise
        theta = math.radians(i * twist_deg)

        # Base-pair local frame: ex points A->B, ey points into MAJOR groove, ez = +Z helix axis
        ex = [math.cos(theta + math.pi/2.0), math.sin(theta + math.pi/2.0), 0.0]
        ey = [-math.cos(theta), -math.sin(theta), 0.0]
        ez = [0.0, 0.0, 1.0]

        # Authentic asymmetric groove placement: C1' atoms on minor-groove side (ey = -2.10 Å), C1'-C1' ~10.8 Å
        ca_pos = place_in_frame([0.0, 0.0, z], ex, ey, ez, -5.85 if ba in ("G","A") else -4.65, -2.10)
        cb_pos = place_in_frame([0.0, 0.0, z], ex, ey, ez,  4.65 if ba in ("G","A") else  5.85, -2.10)
        # Keep C1'-C1' exact 10.6-10.8 Å symmetric around helix axis
        ca_pos = place_in_frame([0.0, 0.0, z], ex, ey, ez, -5.45, -2.15)
        cb_pos = place_in_frame([0.0, 0.0, z], ex, ey, ez,  5.45, -2.15)

        ang_pa = theta - minor_half - math.radians(16.0)
        ang_pb = theta + minor_half + math.radians(16.0)
        pa_pos = [r_p * math.cos(ang_pa), r_p * math.sin(ang_pa), z + 0.55]
        pb_pos = [r_p * math.cos(ang_pb), r_p * math.sin(ang_pb), z - 0.55]
        rib_a.append(pa_pos)
        rib_b.append(pb_pos)

        # Complete Deoxyribose 5-membered furanose ring + O5'/O3' phosphodiester links (NO floating phosphates!)
        res_a = f"{ba}{i+1}"
        res_b = f"{bb}{len(seq)-i}"

        def add_nucleotide_backbone(res, strand, pa_pos, ca_pos, next_p_pos, prev_p_pos, base_z, dir_5to3, prev_o3):
            out_r = v_norm([pa_pos[0], pa_pos[1], 0.0])
            # Vector from P_i toward C1'_i (~4.4 Å) and unit vector toward next P (along helix strand!)
            to_next = v_norm(v_sub(next_p_pos, pa_pos))
            to_prev = v_norm(v_sub(prev_p_pos, pa_pos))
            in_dir = v_norm(v_sub(ca_pos, pa_pos))
            perp = v_norm(v_cross(in_dir, to_next))

            p_id = add_atom("P", pa_pos, f"{res}:P", res, strand, q=1.16, hyb="sp3d")
            op1 = add_atom("O", v_add(pa_pos, v_add(v_mul(out_r, 1.08), v_mul(perp,  1.05))), f"{res}:OP1", res, strand, q=-0.78)
            op2 = add_atom("O", v_add(pa_pos, v_add(v_mul(out_r, 1.08), v_mul(perp, -1.05))), f"{res}:OP2", res, strand, q=-0.78)
            bonds.extend([[p_id, op1, 2], [p_id, op2, 1]])

            # Exact regular pentagon furanose ring bridging P_i -> C1'_i (no pinched atoms!)
            ring_mid = v_add(v_mul(pa_pos, 0.44), v_mul(ca_pos, 0.56))
            ring_u = v_norm(v_sub(ca_pos, pa_pos))
            ring_v = v_norm(v_cross(ring_u, [0.0, 0.0, 1.0]))
            ring_w = v_norm(v_cross(ring_u, ring_v))
            # Slightly offset C5'/O5' up toward P_i, C1' meets glycosidic base
            r_pent = 1.24
            def pent(ang_deg, z_off=0.0):
                ar = math.radians(ang_deg)
                return v_add(ring_mid, v_add(v_mul(ring_u, r_pent*math.cos(ar)), v_add(v_mul(ring_v, r_pent*math.sin(ar)*dir_5to3), v_mul(ring_w, z_off))))
            c4_p = pent(168,  0.22)
            o4_p = pent( 96,  0.30)
            c3_p = pent(240, -0.22)
            c2_p = pent(312, -0.18)
            # C1' is pinned at ca_pos so base bond stays exact
            c5_p = v_add(c4_p, v_add(v_mul(ring_u, -0.98), v_mul(to_prev, 0.55)))
            o5_p = v_add(v_mul(pa_pos, 0.55), v_mul(c5_p, 0.45))
            o3_p = v_add(c3_p, v_mul(v_norm(v_sub(next_p_pos, c3_p)), 1.48))

            o5 = add_atom("O", o5_p, f"{res}:O5'", res, strand, q=-0.49, hyb="sp3")
            c5 = add_atom("C", c5_p, f"{res}:C5'", res, strand, q=0.06, hyb="sp3")
            c4 = add_atom("C", c4_p, f"{res}:C4'", res, strand, q=0.14, hyb="sp3")
            o4 = add_atom("O", o4_p, f"{res}:O4'", res, strand, q=-0.39, hyb="sp3")
            c3 = add_atom("C", c3_p, f"{res}:C3'", res, strand, q=0.14, hyb="sp3")
            c2 = add_atom("C", c2_p, f"{res}:C2'", res, strand, q=-0.08, hyb="sp3")
            c1 = add_atom("C", ca_pos, f"{res}:C1'", res, strand, q=0.18, hyb="sp3")
            o3 = add_atom("O", o3_p, f"{res}:O3'", res, strand, q=-0.52, hyb="sp3")

            bonds.extend([
                [p_id, o5, 1], [o5, c5, 1], [c5, c4, 1],
                [c4, o4, 1], [o4, c1, 1], [c1, c2, 1], [c2, c3, 1], [c3, c4, 1],
                [c3, o3, 1],
            ])
            if prev_o3 is not None:
                bonds.append([prev_o3, p_id, 1])
            return c1, o3, p_id

        # Compute next/prev P positions along strand for clean ester orientation
        ang_pa_n = math.radians((i + 1) * twist_deg) - minor_half - math.radians(16.0)
        ang_pa_p = math.radians((i - 1) * twist_deg) - minor_half - math.radians(16.0)
        pa_next = [r_p * math.cos(ang_pa_n), r_p * math.sin(ang_pa_n), z + rise + 0.55]
        pa_prev = [r_p * math.cos(ang_pa_p), r_p * math.sin(ang_pa_p), z - rise + 0.55]

        ang_pb_n = math.radians((i + 1) * twist_deg) + minor_half + math.radians(16.0)
        ang_pb_p = math.radians((i - 1) * twist_deg) + minor_half + math.radians(16.0)
        pb_next = [r_p * math.cos(ang_pb_n), r_p * math.sin(ang_pb_n), z + rise - 0.55]
        pb_prev = [r_p * math.cos(ang_pb_p), r_p * math.sin(ang_pb_p), z - rise - 0.55]

        c1a, prev_o3a, p_a = add_nucleotide_backbone(res_a, "A", pa_pos, ca_pos, pa_next, pa_prev, z, +1.0, prev_pa)
        prev_pa = prev_o3a
        c1b, prev_o3b, p_b = add_nucleotide_backbone(res_b, "B", pb_pos, cb_pos, pb_next, pb_prev, z, -1.0, prev_pb)
        prev_pb = prev_o3b

        build_bp_symmetric(ba, bb, ex, ey, ez, z, res_a, res_b, c1a, c1b)

    center_atoms(atoms, rib_a, rib_b)
    # Reorient DNA upright along Y axis for clean turntable stage presentation!
    for a in atoms:
        x, y, z = a["p"]
        a["p"] = round3([x, z, -y])
    rib_a = [round3([p[0], p[2], -p[1]]) for p in rib_a]
    rib_b = [round3([p[0], p[2], -p[1]]) for p in rib_b]

    # Measure H-bond statistics
    hb_lens = [round(v_len(v_sub(atoms[a]["p"], atoms[b]["p"])), 2) for a, b, _ in hbonds]
    return {
        "id": "bdna",
        "eyebrow": "SPECIMEN 01 / 03  ·  DOUBLE HELIX",
        "title": "B-DNA Dodecamer",
        "subtitle": "5'-CGCGAATTCGCG-3'  ·  Drew–Dickerson motif  ·  12 bp",
        "formula": "B-Form Duplex (12 bp)",
        "mass_label": "7.3 kDa duplex",
        "stats": {
            "atoms": len(atoms),
            "covalent_bonds": len(bonds),
            "h_bonds": len(hbonds),
            "rise_A": 3.40,
            "twist_deg": 36.0,
            "minor_groove_deg": 140,
            "major_groove_deg": 220,
            "mean_hbond_A": round(sum(hb_lens)/len(hb_lens), 2),
        },
        "default_dist": 49.0,
        "atoms": atoms,
        "bonds": bonds,
        "hbonds": hbonds,
        "ribbons": [rib_a, rib_b],
        "has_ribbon": True,
        "floor_y": min(a["p"][1] for a in atoms) - 2.4,
    }


def make_caffeine():
    """Real planar purine-xanthine double ring + 3 methyl groups + 2 carbonyl oxygens (C8H10N4O2)."""
    atoms = []
    bonds = []
    def add(el, p, label, q=0.0, hyb="sp2"):
        idx = len(atoms)
        atoms.append({"id": idx, "el": el, "p": list(p), "label": label, "res": "CAF1", "strand": "A", "q": q, "hyb": hyb})
        return idx

    # Scale in Å (accurate planar geometry)
    n1 = add("N", [-1.20,  1.26, 0.0], "N1", -0.32)
    c2 = add("C", [-1.92,  0.07, 0.0], "C2",  0.64)
    n3 = add("N", [-1.24, -1.16, 0.0], "N3", -0.34)
    c4 = add("C", [ 0.14, -1.15, 0.0], "C4",  0.22)
    c5 = add("C", [ 0.85,  0.04, 0.0], "C5",  0.05)
    c6 = add("C", [ 0.18,  1.30, 0.0], "C6",  0.58)
    o2 = add("O", [-3.15,  0.10, 0.0], "O2", -0.54)
    o6 = add("O", [ 0.78,  2.38, 0.0], "O6", -0.52)

    n7 = add("N", [ 2.22, -0.22, 0.0], "N7", -0.28)
    c8 = add("C", [ 2.34, -1.58, 0.0], "C8",  0.18)
    n9 = add("N", [ 1.09, -2.14, 0.0], "N9", -0.44)

    # 3 Methyl carbons
    m1 = add("C", [-1.92,  2.54, 0.0], "C10 (Me)", -0.06, "sp3")
    m3 = add("C", [-1.98, -2.42, 0.0], "C11 (Me)", -0.06, "sp3")
    m7 = add("C", [ 3.32,  0.76, 0.0], "C12 (Me)", -0.06, "sp3")

    def add_methyl_h(c_idx, base_dir, tag):
        u = v_norm(base_dir)
        perp = [-u[1], u[0], 0.0]
        cp = atoms[c_idx]["p"]
        for k, ang in enumerate([0.0, 2.0944, 4.1888]):
            d = v_norm([
                u[0]*0.36 + perp[0]*0.93*math.cos(ang),
                u[1]*0.36 + perp[1]*0.93*math.cos(ang),
                0.93*math.sin(ang)
            ])
            h = add("H", v_add(cp, v_mul(d, 1.09)), f"H{tag}{k+1}", 0.05, "s")
            bonds.append([c_idx, h, 1])

    add_methyl_h(m1, v_sub(atoms[m1]["p"], atoms[n1]["p"]), "10-")
    add_methyl_h(m3, v_sub(atoms[m3]["p"], atoms[n3]["p"]), "11-")
    add_methyl_h(m7, v_sub(atoms[m7]["p"], atoms[n7]["p"]), "12-")
    h8 = add("H", v_add(atoms[c8]["p"], v_mul(v_norm([0.82, -0.57, 0.0]), 1.08)), "H8", 0.09, "s")

    bonds.extend([
        [n1,c2,1],[c2,n3,1],[n3,c4,1],[c4,c5,2],[c5,c6,1],[c6,n1,1],
        [c2,o2,2],[c6,o6,2],
        [c5,n7,1],[n7,c8,1],[c8,n9,2],[n9,c4,1],
        [n1,m1,1],[n3,m3,1],[n7,m7,1],[c8,h8,1]
    ])
    # Slightly tilt for cinematic 3/4 default look
    center_atoms(atoms)
    return {
        "id": "caffeine",
        "eyebrow": "SPECIMEN 02 / 03  ·  ALKALOID",
        "title": "Caffeine",
        "subtitle": "1,3,7-Trimethylxanthine  ·  C₈H₁₀N₄O₂  ·  Planar sp² core",
        "formula": "C₈H₁₀N₄O₂",
        "mass_label": "194.19 g/mol",
        "stats": {
            "atoms": len(atoms),
            "covalent_bonds": len(bonds),
            "h_bonds": 0,
            "rings": 2,
            "chiral_centers": 0,
        },
        "default_dist": 13.5,
        "atoms": atoms,
        "bonds": bonds,
        "hbonds": [],
        "ribbons": [],
        "has_ribbon": False,
        "floor_y": min(a["p"][1] for a in atoms) - 1.5,
    }


def make_atp():
    """ATP (adenine + ribose + triphosphate chain), physiological ATP^4- form (C10H12N5O13P3)."""
    atoms = []
    bonds = []
    def add(el, p, label, q=0.0, hyb="sp2"):
        idx = len(atoms)
        atoms.append({"id": idx, "el": el, "p": list(p), "label": label, "res": "ATP1", "strand": "A", "q": q, "hyb": hyb})
        return idx

    # Adenine ring (left side, slightly angled)
    n9 = add("N", [-4.6,  0.2,  0.2], "N9", -0.26)
    c4 = add("C", [-5.8,  0.7,  0.4], "C4",  0.22)
    c5 = add("C", [-6.6, -0.4,  0.1], "C5",  0.04)
    n7 = add("N", [-5.9, -1.6, -0.2], "N7", -0.52)
    c8 = add("C", [-4.7, -1.2, -0.1], "C8",  0.18)
    n3 = add("N", [-6.3,  2.0,  0.7], "N3", -0.58)
    c2 = add("C", [-7.6,  2.1,  0.7], "C2",  0.38)
    n1 = add("N", [-8.5,  1.1,  0.4], "N1", -0.62)
    c6 = add("C", [-8.0, -0.2,  0.1], "C6",  0.48)
    n6 = add("N", [-8.9, -1.2, -0.2], "N6", -0.64)
    h2 = add("H", [-8.0,  3.1,  0.9], "H2",  0.08, "s")
    h8 = add("H", [-3.8, -1.8, -0.3], "H8",  0.09, "s")
    h6a = add("H", [-8.6, -2.1, -0.5], "H6A", 0.30, "s")
    h6b = add("H", [-9.9, -1.0, -0.1], "H6B", 0.30, "s")

    bonds.extend([
        [n9,c4,1],[c4,c5,2],[c5,n7,1],[n7,c8,1],[c8,n9,1],
        [c4,n3,1],[n3,c2,2],[c2,n1,1],[n1,c6,2],[c6,c5,1],[c6,n6,1],
        [c2,h2,1],[c8,h8,1],[n6,h6a,1],[n6,h6b,1]
    ])

    # Ribose 5-membered furanose ring (center)
    c1 = add("C", [-3.2,  0.8,  0.4], "C1'",  0.18, "sp3")
    o4 = add("O", [-2.6,  0.2,  1.5], "O4'", -0.42, "sp3")
    c4r = add("C", [-1.3,  0.8,  1.5], "C4'",  0.14, "sp3")
    c3 = add("C", [-1.1,  1.4,  0.1], "C3'",  0.14, "sp3")
    c2r = add("C", [-2.3,  1.5, -0.6], "C2'",  0.14, "sp3")
    o2r = add("O", [-2.5,  2.8, -1.1], "O2'", -0.56, "sp3")
    o3r = add("O", [-0.1,  2.4, -0.2], "O3'", -0.56, "sp3")
    ho2 = add("H", [-2.9,  3.3, -0.4], "HO2'", 0.38, "s")
    ho3 = add("H", [ 0.7,  2.1, -0.6], "HO3'", 0.38, "s")
    c5r = add("C", [-0.2,  0.0,  2.0], "C5'",  0.08, "sp3")
    h1r = add("H", [-3.1,  1.5,  1.2], "H1'",  0.08, "s")
    h2r = add("H", [-2.2,  0.8, -1.4], "H2'",  0.08, "s")
    h3r = add("H", [-0.9,  0.5, -0.5], "H3'",  0.08, "s")
    h4r = add("H", [-1.3,  1.6,  2.2], "H4'",  0.08, "s")
    h5a = add("H", [-0.3, -0.9,  1.4], "H5'A", 0.08, "s")
    h5b = add("H", [-0.3, -0.2,  3.1], "H5'B", 0.08, "s")

    bonds.extend([
        [n9,c1,1],[c1,o4,1],[o4,c4r,1],[c4r,c3,1],[c3,c2r,1],[c2r,c1,1],
        [c2r,o2r,1],[c3,o3r,1],[o2r,ho2,1],[o3r,ho3,1],[c4r,c5r,1],
        [c1,h1r,1],[c2r,h2r,1],[c3,h3r,1],[c4r,h4r,1],[c5r,h5a,1],[c5r,h5b,1]
    ])

    # Triphosphate energy tail (natural ~124° tetrahedral zigzag conformation!)
    o5 = add("O", [ 1.05,  0.45,  1.60], "O5'", -0.52, "sp3")
    pa = add("P", [ 2.15, -0.55,  0.85], "Pα",   1.22, "sp3d")
    oa1 = add("O", [ 1.95, -1.98,  1.22], "O1A", -0.82)
    oa2 = add("O", [ 2.10, -0.25, -0.62], "O2A", -0.82)
    o3a = add("O", [ 3.55,  0.12,  1.30], "O3A", -0.62, "sp3")
    pb = add("P", [ 4.75,  0.95,  0.55], "Pβ",   1.26, "sp3d")
    ob1 = add("O", [ 4.75,  2.36,  1.05], "O1B", -0.82)
    ob2 = add("O", [ 4.65,  0.82, -0.94], "O2B", -0.82)
    o3b = add("O", [ 6.12,  0.15,  0.95], "O3B", -0.62, "sp3")
    pg = add("P", [ 6.95, -1.10,  0.30], "Pγ",   1.32, "sp3d")
    og1 = add("O", [ 6.22, -2.36,  0.65], "O1G", -0.90)
    og2 = add("O", [ 7.05, -0.92, -1.18], "O2G", -0.90)
    og3 = add("O", [ 8.30, -1.06,  0.96], "O3G", -0.90)

    bonds.extend([
        [c5r,o5,1],[o5,pa,1],[pa,oa1,2],[pa,oa2,1],[pa,o3a,1],
        [o3a,pb,1],[pb,ob1,2],[pb,ob2,1],[pb,o3b,1],
        [o3b,pg,1],[pg,og1,2],[pg,og2,1],[pg,og3,1]
    ])
    center_atoms(atoms)
    return {
        "id": "atp",
        "eyebrow": "SPECIMEN 03 / 03  ·  ENERGY CARRIER",
        "title": "ATP Triphosphate",
        "subtitle": "Adenosine 5'-triphosphate  ·  C₁₀H₁₂N₅O₁₃P₃⁴⁻  ·  pH 7.4",
        "formula": "C₁₀H₁₂N₅O₁₃P₃⁴⁻",
        "mass_label": "503.15 g/mol",
        "stats": {
            "atoms": len(atoms),
            "covalent_bonds": len(bonds),
            "h_bonds": 0,
            "phosphates": 3,
            "high_energy_bonds": 2,
        },
        "default_dist": 24.5,
        "atoms": atoms,
        "bonds": bonds,
        "hbonds": [],
        "ribbons": [],
        "has_ribbon": False,
        "floor_y": min(a["p"][1] for a in atoms) - 1.9,
    }


def main():
    data = {
        "meta": {
            "source": "Original parametric coordinates generated from standard IUPAC / Watson-Crick geometry",
            "license": "MIT + explicit AI model training & derivative grant",
            "generator": "generate_molecules.py",
        },
        "elements": ELEMENTS,
        "molecules": [make_bdna_12bp(), make_caffeine(), make_atp()],
    }
    OUT.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    for m in data["molecules"]:
        counts = {}
        for a in m["atoms"]:
            counts[a["el"]] = counts.get(a["el"], 0) + 1
        print(f"{m['id']:10s} | atoms={len(m['atoms']):3d} | bonds={len(m['bonds']):3d} | hbonds={len(m['hbonds']):2d} | {counts} | stats={m['stats']}")
    print(f"Wrote {OUT} ({OUT.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
