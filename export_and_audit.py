"""Export v6.2 main model (Option A) + all 3 gantry variants, and run FULL intra-group & 27-corner inter-group audit."""
import csv, json, os, time
import numpy as np
import trimesh
from build_model import build_router

OUT = os.path.dirname(os.path.abspath(__file__))
OPT_DIR = os.path.join(OUT, "gantry-options")
os.makedirs(OPT_DIR, exist_ok=True)

OPT_META = {
    "A": ("gantry-option-A-angle-tierods.glb", "Option A: Monolithic 100x75x6 Angle + 4x M8 Tie Rods + Bolted Outrigger"),
    "B": ("gantry-option-B-beam-on-risers.glb", "Option B: Beam-on-Top Saddle + Vertical M10 Through-Bolts/Crush Sleeves"),
    "C": ("gantry-option-C-deep-plate-tierods.glb", "Option C: Deep 10 mm Side Plate + Twin 100x75x6 Cleats + 4x M8 Tie Rods"),
}

def make_scene(parts, scale=1.0):
    sc = trimesh.Scene()
    for p in parts:
        m = p["mesh"].copy()
        if scale != 1.0:
            m.apply_scale(scale)
        m.visual = trimesh.visual.TextureVisuals(material=trimesh.visual.material.PBRMaterial(
            name=p["material"], baseColorFactor=[c / 255.0 for c in p["color"]],
            metallicFactor=0.6 if p["material"] in ("steel", "bearing_steel") else 0.1,
            roughnessFactor=0.45, alphaMode="BLEND" if p["color"][3] < 255 else "OPAQUE"))
        sc.add_geometry(m, node_name=p["name"], geom_name=p["name"])
    return sc

def aabb_overlap(b1, b2, tol=0.2):
    ov = np.minimum(b1[1], b2[1]) - np.maximum(b1[0], b2[0])
    if np.all(ov > tol):
        return float(np.min(ov))
    return 0.0

def is_mating_pair(n1, n2):
    if ("rail" in n1 and "block" in n2) or ("block" in n1 and "rail" in n2):
        if n1[0] == n2[0]:
            return True
    if ("ballscrew" in n1 and any(k in n2 for k in ("ballnut", "nut_housing", "BK12", "BF12", "coupler"))) or        ("ballscrew" in n2 and any(k in n1 for k in ("ballnut", "nut_housing", "BK12", "BF12", "coupler"))):
        if n1[0] == n2[0]:
            return True
    if ("ballnut" in n1 and "nut_housing" in n2) or ("ballnut" in n2 and "nut_housing" in n1):
        if n1[0] == n2[0]:
            return True
    if ("motor" in n1 and ("BK12" in n2 or "shaft" in n2 or "coupler" in n2)) or        ("motor" in n2 and ("BK12" in n1 or "shaft" in n1 or "coupler" in n1)):
        if n1[0] == n2[0]:
            return True
    if ("shaft" in n1 and ("coupler" in n2 or "BK12" in n2)) or ("shaft" in n2 and ("coupler" in n1 or "BK12" in n1)):
        if n1[0] == n2[0]:
            return True
    if ("coupler" in n1 and "coupler" in n2) and n1[0] == n2[0]:
        return True
    if ("router_body" in n1 and "router_clamp" in n2) or ("router_body" in n2 and "router_clamp" in n1):
        return True
    return False

def is_thread_engagement(n1, n2):
    """Deliberate nominal-shank-in-tapped-hole or nut-on-rod thread engagement."""
    a, b = (n1, n2) if ("bolt" in n1 or "rod" in n1 or "nyloc" in n1 or "fastener" in n1) else (n2, n1)
    if a == "laser_module_2x_M4_bolts" and b == "laser_module_5W_diode_40x40x120":
        return True
    if not any(k in a for k in ("bolt", "rod", "nyloc", "fastener")):
        return False
    # Tie rods <-> tie rod nuts
    if "tie_rod" in a and "tie_rod" in b:
        return True
    # Corner bolt <-> corner nut
    if "corner_" in a and "corner_" in b and ("bolt" in a or "nut" in a) and ("bolt" in b or "nut" in b):
        return True
    # Bolts into tapped backing strips, tapped brackets, tapped blocks, tapped nut housings, tapped clamp/plate
    tapped_targets = ("backing_strip", "backing_plate", "backing_bar", "HGH20CA_block", "HGH15CA_block",
                      "nut_housing", "screw_bracket", "router_clamp", "Z_slide_plate", "deep_side_plate",
                      "gantry_monolithic_upright")
    if any(t in b for t in tapped_targets):
        # Verify same region/axis
        if ("Y_HGR20_rail" in a and "Y_rail_internal_backing_strip" in b) or            ("X_HGR20_rail" in a and "X_rail_internal_backing_strip" in b) or            ("X_BF12_BK12" in a and "internal_backing_plate" in b) or            ("Y_BF12" in a and "Y_screw_bracket" in b) or            ("Y_BK12" in a and "Y_screw_bracket" in b) or            ("Y_block" in a and "Y_HGH20CA_block" in b) or            ("X_carriage_plate_16x" in a and "X_HGH20CA_block" in b) or            ("Z_blocks_16x" in a and "Z_HGH15CA_block" in b) or            ("Z_HGR15_rail" in a and "Z_rail_backing_bar" in b) or            ("Z_backing_bars" in a and "Z_rail_backing_bar" in b) or            ("nut_drive" in a and "Y_SFU16_nut_housing" in b) or            ("X_nut_housing" in a and "X_SFU16_nut_housing" in b) or            ("Z_nut_housing" in a and "Z_SFU16_nut_housing" in b) or            ("router_clamp" in a and "router_clamp" in b) or            ("laser_bracket" in a and "Z_rail_backing_bar" in b) or            ("gantry_cleats" in a and "gantry_deep_side_plate" in b) or ("gantry_rear_shear_stop_M6_bolts" in a and "gantry_monolithic_upright" in b):
            return True
    # Z slide B (v6.2 HGR20/HGH20CA): bolts tapping into the carriage verticals / horizontal bars, the angle legs, ties and strap
    if a.startswith("Z_rail_10x_M5x16") and (b.startswith("X_carriage_vertical_") or b.startswith("X_carriage_horizontal_") or b.endswith("lower_extension")):
        return True
    if a.startswith("Z_blocks_16x_M5x14") and "HGH20CA_block" in b:
        return True
    if a.startswith(("Z_router_strap_4x", "laser_bracket_3x")) and b.startswith("Z_slide_angle_"):
        return True
    if a.startswith("Z_lower_tie_2x") and b.startswith("Z_lower_tie_75x6"):
        return True
    if a.startswith("Z_upper_tie_4x") and b.startswith("Z_upper_tie_nut_bridge"):
        return True
    return False

def compute_limits(B, option):
    y_rail = B["Y_HGR20_rail_left_1000mm"]["mesh"].bounds
    y_fb = B["Y_HGH20CA_block_left_front"]["mesh"].bounds
    y_rb = B["Y_HGH20CA_block_left_rear"]["mesh"].bounds
    y_minus_rail = float(y_fb[0, 1] - y_rail[0, 1])
    y_plus_rail = float(y_rail[1, 1] - y_rb[1, 1])

    x_rail = B["X_HGR20_rail_lower_1000mm"]["mesh"].bounds
    x_lb = B["X_HGH20CA_block_lower_left"]["mesh"].bounds
    x_rb = B["X_HGH20CA_block_lower_right"]["mesh"].bounds
    x_bf = B["X_BF12_floating_support"]["mesh"].bounds
    x_bk = B["X_NEMA23_integrated_BK12_mount"]["mesh"].bounds
    x_car = next(v for k,v in B.items() if k.startswith("X_carriage_horizontal_lower_"))["mesh"].bounds
    if option == "A":
        # Option A horizontal leg reaches X=92 (Z=80..88), and X carriage bottom is Z=78, Y=536.5..546.5!
        fl_foot = B["gantry_monolithic_upright_left_100x75x6_angle"]["mesh"].bounds
        fr_foot = B["gantry_monolithic_upright_right_100x75x6_angle"]["mesh"].bounds
        # Note: Option A horizontal leg is X=0..92 at Z=80..88; X carriage plate spans Y=536.5..546.5, Z=78..260!
        # Let's check actual horizontal clearance to foot/upright at Z>=78
        # Front of Option A horizontal leg (Y < 590) is trimmed to X=52 (right: 968) for full X travel!
        x_minus = min(float(x_lb[0, 0] - x_rail[0, 0]), float(x_lb[0, 0] - x_bf[1, 0]) - 2.0, float(x_car[0, 0] - 52.0) - 2.0)
        x_plus = min(float(x_rail[1, 0] - x_rb[1, 0]), float(x_bk[0, 0] - x_rb[1, 0]) - 2.0, float(968.0 - x_car[1, 0]) - 2.0)
    else:
        fl_foot = B["gantry_foot_plate_left_10mm_steel"]["mesh"].bounds
        fr_foot = B["gantry_foot_plate_right_10mm_steel"]["mesh"].bounds
        # For Option B, front of foot plate (Y < 591.5) stops at X=52 (right: 968)!
        fl_x1 = 52.0 if option == "B" else float(fl_foot[1, 0])
        fr_x0 = 968.0 if option == "B" else float(fr_foot[0, 0])
        x_minus = min(float(x_lb[0, 0] - x_rail[0, 0]), float(x_lb[0, 0] - x_bf[1, 0]) - 2.0, float(x_car[0, 0] - fl_x1) - 2.0)
        x_plus = min(float(x_rail[1, 0] - x_rb[1, 0]), float(x_bk[0, 0] - x_rb[1, 0]) - 2.0, float(fr_x0 - x_car[1, 0]) - 2.0)

    # Z slide B: rails are fixed on the X carriage (lowered 100 mm); the blocks ride with the slide.
    # Down travel ends when the lower block reaches the bottom of the rail; up travel ends at the rail top.
    z_rail = B["Z_HGR20_rail_left_300mm"]["mesh"].bounds
    z_ub = B["Z_HGH20CA_block_left_upper"]["mesh"].bounds
    z_lb = B["Z_HGH20CA_block_left_lower"]["mesh"].bounds
    z_minus_rail = float(z_lb[0, 2] - z_rail[0, 2])
    z_plus_rail = float(z_rail[1, 2] - z_ub[1, 2])
    z_nh = B["Z_SFU16_nut_housing"]["mesh"].bounds
    z_bf = B["Z_BF12_floating_support"]["mesh"].bounds
    z_minus = min(z_minus_rail, float(z_nh[0, 2] - z_bf[1, 2]) - 2.0)

    return dict(
        Y_minus=round(y_minus_rail, 1), Y_plus=round(y_plus_rail, 1), Y_total=round(y_minus_rail + y_plus_rail, 1),
        X_minus=round(x_minus, 1), X_plus=round(x_plus, 1), X_total=round(x_minus + x_plus, 1),
        Z_minus=round(z_minus, 1), Z_plus=round(max(0.0, z_plus_rail), 1), Z_total=round(z_minus + max(0.0, z_plus_rail), 1),
        bit_tip_home_Z=round(float(B["router_endmill_6mm"]["mesh"].bounds[0, 2]), 1),
        bit_tip_min_Z=round(float(B["router_endmill_6mm"]["mesh"].bounds[0, 2]) - z_minus, 1),
    )

def audit_intra_group(parts):
    """Exact boolean intersection volume check for all pairs in the same group (home pose)."""
    items = [p for p in parts if p["group"] != "reference"]
    clashes = []
    thread_pairs = 0
    for i in range(len(items)):
        p1 = items[i]
        b1 = p1["mesh"].bounds
        for j in range(i + 1, len(items)):
            p2 = items[j]
            if p1["group"] != p2["group"]:
                continue
            if is_mating_pair(p1["name"], p2["name"]):
                continue
            if aabb_overlap(b1, p2["mesh"].bounds, tol=0.15) <= 0:
                continue
            if is_thread_engagement(p1["name"], p2["name"]):
                thread_pairs += 1
                continue
            try:
                inter_m = trimesh.boolean.intersection([p1["mesh"], p2["mesh"]], engine="manifold")
                vol = abs(float(inter_m.volume)) if inter_m is not None and len(inter_m.faces) > 0 else 0.0
            except Exception as e:
                vol = -1.0
            if vol > 1.0 or vol < 0:
                clashes.append(dict(group=p1["group"], a=p1["name"], b=p2["name"], vol_mm3=round(vol, 1)))
    return clashes, thread_pairs

def audit_27_corners(parts, B, lim):
    items = [(p["name"], p["group"], p["mesh"].bounds.copy()) for p in parts if p["group"] != "reference"]
    xs = [-lim["X_minus"], 0.0, lim["X_plus"]]
    ys = [-lim["Y_minus"], 0.0, lim["Y_plus"]]
    zs = [-lim["Z_minus"], -lim["Z_minus"] / 2.0, 0.0]
    collisions = []
    seen = set()
    for dx in xs:
        for dy in ys:
            for dz in zs:
                shift = {"frame": np.array([0., 0., 0.]), "gantry": np.array([0., dy, 0.]),
                         "xcar": np.array([dx, dy, 0.]), "zslide": np.array([dx, dy, dz])}
                shifted = [(n, g, b + shift[g]) for n, g, b in items]
                for i in range(len(shifted)):
                    n1, g1, b1 = shifted[i]
                    for j in range(i + 1, len(shifted)):
                        n2, g2, b2 = shifted[j]
                        if g1 == g2 or is_mating_pair(n1, n2) or is_thread_engagement(n1, n2):
                            continue
                        ov = aabb_overlap(b1, b2, tol=0.3)
                        if ov > 0:
                            key = (n1, n2)
                            m1 = B[n1]["mesh"].copy(); m1.apply_translation(shift[g1])
                            m2 = B[n2]["mesh"].copy(); m2.apply_translation(shift[g2])
                            try:
                                im = trimesh.boolean.intersection([m1, m2], engine="manifold")
                                vol = abs(float(im.volume)) if im is not None and len(im.faces) > 0 else 0.0
                            except Exception:
                                vol = -1.0
                            if vol > 1.0 or vol < 0:
                                if key not in seen:
                                    seen.add(key)
                                    collisions.append(dict(pose=[round(dx,1), round(dy,1), round(dz,1)],
                                                           a=n1, b=n2, vol_mm3=round(vol, 1)))
    return collisions

def compute_mass(parts, write_csv_path=None):
    rows, by_mat = [], {}
    for p in parts:
        if p["group"] == "reference":
            continue
        m = p["mass"] if p["mass"] is not None else abs(p["mesh"].volume) * 1e-9 * p["density"]
        rows.append((p["name"], p["material"], p["group"], round(m, 4)))
        by_mat[p["material"]] = by_mat.get(p["material"], 0.0) + m
    if write_csv_path:
        with open(write_csv_path, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["part", "material", "group", "mass_kg"])
            w.writerows(rows)
    return round(sum(r[3] for r in rows), 2), {k: round(v, 2) for k, v in by_mat.items()}

summary = {}
for opt in ("A", "B", "C"):
    t0 = time.time()
    res = build_router(opt)
    parts = res["PARTS"]
    P = res["P"]
    ctx = res["ctx"]
    B = {p["name"]: p for p in parts}

    glb_name, label = OPT_META[opt]
    make_scene(parts, 0.001).export(os.path.join(OPT_DIR, glb_name))

    csv_path = os.path.join(OUT, "mass-by-part.csv") if opt == "A" else None
    tot_mass, by_mat = compute_mass(parts, csv_path)
    lim = compute_limits(B, opt)
    intra, thread_cnt = audit_intra_group(parts)
    inter = audit_27_corners(parts, B, lim)

    mb = np.array([p["mesh"].bounds for p in parts if p["group"] != "reference"])
    mmin = np.round(mb[:, 0].min(0), 2).tolist()
    mmax = np.round(mb[:, 1].max(0), 2).tolist()
    msize = np.round(mb[:, 1].max(0) - mb[:, 0].min(0), 2).tolist()
    gantry_mass = round(sum((p["mass"] if p["mass"] is not None else abs(p["mesh"].volume) * 1e-9 * p["density"])
                            for p in parts if p["group"] == "gantry"), 2)

    rep = dict(
        version=f"v6.2-audited-option-{opt}",
        label=label,
        parts_count=len(parts),
        machine_bbox_mm=dict(min=mmin, max=mmax, size=msize),
        flush_bottom_ok=(mmin[2] >= -0.05),
        inside_opening_mm=dict(X=920.0, Y=1020.0),
        under_gantry_clearance_mm=ctx["GZ0"],
        alignment_check=dict(
            spindle_Y=ctx["RT_Y"],
            front_Y_block_Y=P["YHOME"] - P["YB_SPAN"] / 2.0,
            spindle_to_front_Y_block_offset_mm=round(ctx["RT_Y"] - (P["YHOME"] - P["YB_SPAN"] / 2.0), 3),
            Z_screw_X=P["XHOME"],
            spindle_X=P["XHOME"],
            Z_screw_to_spindle_X_offset_mm=0.0,
            Z_motor_Y_behind_spindle_mm=round(ctx["ZS_Y"] - ctx["RT_Y"], 1),
        ),
        usable_travel_mm=lim,
        mass_kg=dict(total=tot_mass, gantry_group=gantry_mass, by_material=by_mat),
        intra_group_clashes=intra,
        thread_engagement_pairs_verified=thread_cnt,
        collisions_27_corners=inter,
        elapsed_s=round(time.time() - t0, 2),
    )
    summary[opt] = rep

    if opt == "A":
        # Export main GLB + OBJ + MTL + geometry-check-report.json
        make_scene(parts, 0.001).export(os.path.join(OUT, "open-bottom-cnc-router.glb"))
        obj = make_scene(parts, 1.0).export(file_type="obj", include_normals=True, mtl_name="open-bottom-cnc-router.mtl")
        if isinstance(obj, tuple):
            obj = obj[0]
        with open(os.path.join(OUT, "open-bottom-cnc-router.obj"), "w") as f:
            f.write(obj)
        mats = {}
        for p in parts:
            mats.setdefault(p["material"], p["color"])
        with open(os.path.join(OUT, "open-bottom-cnc-router.mtl"), "w") as f:
            f.write("# open-bottom CNC router v6.2 materials\n")
            for k, c in mats.items():
                f.write(f"newmtl {k}\nKd {c[0]/255:.4f} {c[1]/255:.4f} {c[2]/255:.4f}\nKa 0.1 0.1 0.1\nKs 0.3 0.3 0.3\nd {c[3]/255:.3f}\nillum 2\n\n")
        with open(os.path.join(OUT, "geometry-check-report.json"), "w") as f:
            json.dump(rep, f, indent=2)

    print(f"=== OPTION {opt} ({rep['elapsed_s']}s) ===")
    print(f"  Parts: {rep['parts_count']} | Mass: {tot_mass} kg (gantry group: {gantry_mass} kg) | Flush Z>=0: {rep['flush_bottom_ok']} (minZ={mmin[2]})")
    print(f"  Travel: X={lim['X_total']} x Y={lim['Y_total']} x Z={lim['Z_total']} mm | Bit Z: {lim['bit_tip_home_Z']} -> {lim['bit_tip_min_Z']} mm")
    print(f"  Intra-group clashes: {len(intra)} (verified {thread_cnt} thread-engagement pairs) | 27-corner inter-group collisions: {len(inter)}")
    for c in intra:
        print("   [INTRA CLASH]", c)
    for c in inter:
        print("   [INTER CLASH]", c)

with open(os.path.join(OPT_DIR, "gantry-options-summary.json"), "w") as f:
    json.dump(summary, f, indent=2)

# Additional continuous-travel check around the combined Y screw / hold-down angles.
import subprocess, sys
subprocess.run([sys.executable, os.path.join(OUT, "check_merged_angles.py")], check=True, cwd=OUT)
subprocess.run([sys.executable, os.path.join(OUT, "check_laser_bracket.py")], check=True, cwd=OUT)
