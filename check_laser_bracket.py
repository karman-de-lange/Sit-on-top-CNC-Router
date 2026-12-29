"""Clearance and tool-access checks for the one-piece laser angle bracket (bolted to the left Z-slide angle back leg)."""
import json, os
import numpy as np
import trimesh
from build_model import build_router
from cad_lib import box, cyl, inter

OUT = os.path.dirname(os.path.abspath(__file__))
res = build_router("A")
parts = [p for p in res["PARTS"] if p["group"] != "reference"]
B = {p["name"]: p for p in parts}

def vol(a, b):
    ov = np.minimum(a.bounds[1], b.bounds[1]) - np.maximum(a.bounds[0], b.bounds[0])
    if np.any(ov <= 0.001):
        return 0.0
    m = inter(a, b)
    return abs(float(m.volume)) if m is not None and len(m.faces) else 0.0

def moved(m, v):
    c = m.copy()
    c.apply_translation(v)
    return c

def distance(a, b):
    _, d, _ = trimesh.proximity.closest_point(b, a.vertices)
    _, e, _ = trimesh.proximity.closest_point(a, b.vertices)
    return float(min(d.min(), e.min()))

ANG_YF = 500.5
br = B["laser_bracket_compact_L_mount_100x75x6_angle"]["mesh"]
laser = [p for p in parts if p["name"].startswith("laser_")]
report = {
    "bracket_bounds_home_mm": np.round(br.bounds, 3).tolist(),
    "bracket_watertight": bool(br.is_watertight),
    "bracket_solids": len(br.split(only_watertight=False)),
}

# Same-group clearances: sample surfaces as well as vertices.
def sampled(m):
    pts, _ = trimesh.sample.sample_surface(m, 3000, seed=1)
    return np.vstack([m.vertices, pts])

def dist(a, b):
    _, d, _ = trimesh.proximity.closest_point(b, sampled(a))
    _, e, _ = trimesh.proximity.closest_point(a, sampled(b))
    return round(float(min(d.min(), e.min())), 2)

targets = [n for n in B if n.startswith(("router_", "Z_slide_angle_left", "Z_router_strap", "Z_HGH15CA_block_left"))]
report["bracket_clearances_mm"] = {}
for n in targets:
    if n.startswith("Z_slide_angle_left"):
        report["bracket_clearances_mm"][n] = {"contact_allowed": True, "intersection_mm3": round(vol(br, B[n]["mesh"]), 4)}
    else:
        report["bracket_clearances_mm"][n] = {
            "distance_mm": dist(br, B[n]["mesh"]),
            "intersection_mm3": round(vol(br, B[n]["mesh"]), 4),
        }

ly1_l = 469.5
ly0_l = ly1_l - 40.0
full_laser = box(427.5, 467.5, ly0_l, ly1_l, 175.0, 295.0)
report["nominal_40x40_laser_envelope"] = {
    "intersection_with_bracket_mm3": round(vol(full_laser, br), 4),
    "distance_to_router_mm": dist(full_laser, B["router_body_65mm_palm_router"]["mesh"]),
    "distance_to_bit_mm": dist(full_laser, B["router_endmill_6mm"]["mesh"]),
}

report["full_plunge"] = {
    "bracket_min_z_mm": round(float(br.bounds[0, 2] - 100.0), 2),
    "laser_assembly_min_z_mm": round(min(float(p["mesh"].bounds[0, 2]) for p in laser) - 100.0, 2),
    "bit_tip_z_mm": round(float(B["router_endmill_6mm"]["mesh"].bounds[0, 2] - 100.0), 2),
    "bracket_to_bit_distance_mm": dist(moved(br, [0, 0, -100]), moved(B["router_endmill_6mm"]["mesh"], [0, 0, -100])),
}

# Straight 6 mm diameter driver paths, 60 mm long, in front of the bracket mounting leg.
access = []
dz_g = res["ctx"]["GZ0"] - 88.0
for x, z in ((424.0, 258.0 + dz_g), (424.0, 336.0 + dz_g), (424.0, 297.0 + dz_g)):
    tool = cyl("y", x, z, ANG_YF - 6.0 - 60.0, ANG_YF - 5.71, 3.0, 20)
    blocked = [p["name"] for p in parts if vol(tool, p["mesh"]) > 0.5]
    access.append({
        "x": x, "z": z,
        "blocked_with_laser_fitted": blocked,
        "blocked_before_fitting_laser": [n for n in blocked if not n.startswith("laser_module_") and n != "laser_focus_lens_housing"],
    })
report["m5_driver_access"] = access

# Bracket bolts tap into the left Z-angle back leg (6 mm): probe the tapped hole.
taps = []
leg = B["Z_slide_angle_left_100x75x6_250mm"]["mesh"]
for x, z in ((424.0, 258.0 + dz_g), (424.0, 336.0 + dz_g), (424.0, 297.0 + dz_g)):
    probe = cyl("y", x, z, ANG_YF + 0.3, ANG_YF + 5.2, 1.9, 16)
    taps.append({"x": x, "z": z, "tapped_hole_obstruction_mm3": round(vol(probe, leg), 4),
                 "depth_mm": 5.5, "engagement_mm": 5.0})
report["tapped_holes"] = taps

# Z-block M4 bolts through the back legs: driver access from the front (bracket fitted).
blk_access = []
for side, xr in (("left", 450.0), ("right", 570.0)):
    for zc in res["ctx"]["ZB_Z"]:
        for sx in (-13.0, 13.0):
            for sz in (-15.0, 15.0):
                x, z = xr + sx, zc + sz
                tool = cyl("y", x, z, ANG_YF - 4.0 - 60.0, ANG_YF - 4.01, 1.75, 20)   # 3 mm hex key for M4 socket
                blk_access.append({"side": side, "x": x, "z": z,
                                   "blocked_by": [p["name"] for p in parts if vol(tool, p["mesh"]) > 0.5]})
report["z_block_bolt_driver_access"] = blk_access

side = []
laser_sy = (ly0_l + ly1_l) / 2.0
for z in (275.0 + dz_g, 315.0 + dz_g):
    tool = cyl("x", laser_sy, z, 409.5 - 4.0 - 60.0, 409.5 - 4.0 - 0.01, 3.0, 20)
    side.append({"y": laser_sy, "z": z, "blocked_by": [p["name"] for p in parts if vol(tool, p["mesh"]) > 0.5]})
report["laser_m4_driver_access"] = side

with open(os.path.join(OUT, "geometry-check-report.json")) as f:
    lim = json.load(f)["usable_travel_mm"]

# Additional conservative check: sweep the laser assembly through Z at every X/Y
# travel combination against parts that do not move with the Z slide.
sweep = []
for dx in (-lim["X_minus"], 0.0, lim["X_plus"]):
    for dy in (-lim["Y_minus"], 0.0, lim["Y_plus"]):
        for lp in laser:
            b = lp["mesh"].bounds.copy()
            b += np.array([dx, dy, 0.0])
            b[0, 2] -= lim["Z_minus"]
            sm = box(b[0, 0], b[1, 0], b[0, 1], b[1, 1], b[0, 2], b[1, 2])
            for p in parts:
                g = p["group"]
                if g == "zslide":
                    continue
                sh = {"frame": [0, 0, 0], "gantry": [0, dy, 0], "xcar": [dx, dy, 0]}[g]
                pb = p["mesh"].bounds + sh
                if np.all(np.minimum(b[1], pb[1]) - np.maximum(b[0], pb[0]) > 0.01):
                    v = vol(sm, moved(p["mesh"], sh))
                    if v > 0.1:
                        sweep.append({"dx": dx, "dy": dy, "a": lp["name"], "b": p["name"], "bounding_sweep_intersection_mm3": round(v, 3)})
report["laser_swept_z_checks"] = sweep

with open(os.path.join(OUT, "geometry-check-report.json"), "r+") as f:
    rep = json.load(f)
    rep["laser_bracket_check"] = report
    f.seek(0); json.dump(rep, f, indent=2); f.truncate()
print(json.dumps(report, indent=2))
