
"""Continuous Y-travel clearance check for the four combined Y screw / hold-down angles.
Adds results to geometry-check-report.json. Run after export_and_audit_v4.py."""
import json, os
import numpy as np
from shapely.geometry import Polygon, box as sbox
from shapely.ops import unary_union
from build_model import build_router

ROOT = os.path.dirname(os.path.abspath(__file__))
rp = os.path.join(ROOT, "geometry-check-report.json")
report = json.load(open(rp))
lim = report["usable_travel_mm"]
parts = build_router("A")["PARTS"]
B = {p["name"]: p for p in parts}

def proj(m):
    ps = []
    for t in m.triangles:
        p = Polygon(t[:, [0, 2]])
        if p.area > 1e-8:
            ps.append(p)
    return unary_union(ps)

cache = {}
def pr(n):
    if n not in cache:
        cache[n] = proj(B[n]["mesh"])
    return cache[n]

angles = [n for n in B if n.startswith("Y_screw_bracket_and_hold_down_")]
fast = [n for n in B if n.startswith("hold_down_") or
        (n.startswith("corner_") and any(k in n for k in ("Y_tube", "X_tube")))]
stationary = angles + fast
results, clashes = {}, []
for sn in stationary:
    sm = B[sn]["mesh"]
    near = []
    for p in parts:
        g, n, m = p["group"], p["name"], p["mesh"]
        if g in ("frame", "reference"):
            continue
        b = m.bounds
        if b[1, 1] - lim["Y_minus"] > sm.bounds[1, 1] or b[0, 1] + lim["Y_plus"] < sm.bounds[0, 1]:
            continue
        if g == "gantry":
            env = pr(n)
        else:
            dz = lim["Z_minus"] if g == "zslide" else 0.0
            env = sbox(b[0, 0] - lim["X_minus"], b[0, 2] - dz, b[1, 0] + lim["X_plus"], b[1, 2] + lim["Z_plus"])
        a = pr(sn)
        overlap = float(a.intersection(env).area)
        d = float(a.distance(env))
        if overlap > 0.01 and (g == "gantry"):
            clashes.append(dict(stationary=sn, moving=n, projected_overlap_mm2=round(overlap, 3)))
        near.append((d, n, overlap))
    near.sort()
    if sn in angles or sn.startswith("hold_down_M10"):
        results[sn] = [dict(part=n, xz_clearance_mm=round(d, 3)) for d, n, o in near[:5]]
    for d, n, o in near:
        if o > 0.01 and B[n]["group"] != "gantry":
            clashes.append(dict(stationary=sn, moving=n, conservative_envelope_overlap_mm2=round(o, 3)))

nut = {}
for side in ("left", "right"):
    b = B[f"Y_SFU16_nut_housing_{side}"]["mesh"].bounds
    nut[side] = dict(
        x_mm=[round(float(b[0,0]), 2), round(float(b[1,0]), 2)],
        z_mm=[round(float(b[0,2]), 2), round(float(b[1,2]), 2)],
        front_limit_y_mm=[round(float(b[0,1] - lim["Y_minus"]), 2), round(float(b[1,1] - lim["Y_minus"]), 2)],
        rear_limit_y_mm=[round(float(b[0,1] + lim["Y_plus"]), 2), round(float(b[1,1] + lim["Y_plus"]), 2)],
        vertical_clearance_over_foot_mm=round(float(b[0,2]) - 6.0, 2),
        lateral_clearance_to_clamp_slot_mm=round(float(b[0,0]) + 83.5 if side == "left" else (1020 + 83.5) - float(b[1,0]), 2),
        vertical_clearance_over_hold_down_bolt_heads_mm=None,
    )
    del nut[side]["vertical_clearance_over_hold_down_bolt_heads_mm"]
    hd = []
    for end in ("front", "rear"):
        fd = float(pr(f"Y_SFU16_nut_housing_{side}").distance(pr(f"hold_down_M10_fasteners_{side}_{end}")))
        cd = min(float(pr(f"Y_SFU16_nut_housing_{side}").distance(pr(n))) for n in B
                 if n.startswith(f"corner_{end}_{side}_") and "hex_bolt_Y_tube" in n)
        hd.append(dict(end=end, hold_down_fasteners_xz_mm=round(fd, 2), corner_bolts_xz_mm=round(cd, 2)))
    nut[side]["fastener_clearances"] = hd

internal = []
for side in ("left", "right"):
    st = B[f"Y_rail_internal_backing_strip_{side}_20x6_steel"]["mesh"]
    sleeves = [n for n in B if (n.startswith("corner_") and n.endswith("") and f"_{side}_sleeve_16x3_Y_tube" in n)
               or n.startswith(f"hold_down_sleeves_{side}_")]
    internal.append(dict(side=side, backing_strip_bounds_mm=st.bounds.round(2).tolist(),
                         sleeves=len(sleeves),
                         vertical_gap_backing_to_sleeves_mm=round(float(st.bounds[0,2]) - max(float(B[n]["mesh"].bounds[1,2]) for n in sleeves), 2),
                         vertical_gap_backing_to_M10_bolt_mm=round(float(st.bounds[0,2]) - 30.0, 2)))

report["combined_angle_check"] = dict(
    angles=[dict(name=n, bounds_mm=B[n]["mesh"].bounds.round(2).tolist(),
                 watertight=bool(B[n]["mesh"].is_watertight), solids=int(len(B[n]["mesh"].split()))) for n in angles],
    method="XZ projection of every moving part against each combined angle and corner fastener, wherever its Y range can overlap during full travel; conservative bounding envelopes for X carriage and Z slide.",
    continuous_sweep_clashes=clashes,
    nearest_moving_parts=results,
    y_nut_housing=nut,
    internal_y_tube=internal,
)
json.dump(report, open(rp, "w"), indent=2)
print(json.dumps(dict(clashes=clashes, nut=nut, internal=internal), indent=2))
assert not clashes
