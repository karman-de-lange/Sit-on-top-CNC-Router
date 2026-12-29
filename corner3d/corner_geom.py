"""Bolted corner bracket: geometry + GLB export. Units mm.
Front-left corner. X across, Y along the side tube, Z up, Z=0 = frame bottom.
"""
import numpy as np
import trimesh
from shapely.geometry import Polygon

ENGINE = "manifold"

def box(x0, x1, y0, y1, z0, z1):
    b = trimesh.creation.box(extents=(x1 - x0, y1 - y0, z1 - z0))
    b.apply_translation(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))
    return b

def _rot(m, axis):
    if axis == "x":
        m.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [0, 1, 0]))
    elif axis == "y":
        m.apply_transform(trimesh.transformations.rotation_matrix(-np.pi / 2, [1, 0, 0]))
    return m

def cyl(axis, c1, c2, a0, a1, r, sections=64):
    m = trimesh.creation.cylinder(radius=r, height=abs(a1 - a0), sections=sections)
    m = _rot(m, axis)
    mid = (a0 + a1) / 2
    if axis == "x":
        m.apply_translation((mid, c1, c2))
    elif axis == "y":
        m.apply_translation((c1, mid, c2))
    else:
        m.apply_translation((c1, c2, mid))
    return m

def hexprism(axis, c1, c2, a0, a1, af, rot_deg=0.0):
    """Hex prism, af = across flats."""
    R = af / np.sqrt(3)
    m = trimesh.creation.cylinder(radius=R, height=abs(a1 - a0), sections=6)
    # rotate so a flat faces +Z (in local frame) -> looks like a bolt head resting
    m.apply_transform(trimesh.transformations.rotation_matrix(np.radians(30 + rot_deg), [0, 0, 1]))
    m = _rot(m, axis)
    mid = (a0 + a1) / 2
    if axis == "x":
        m.apply_translation((mid, c1, c2))
    elif axis == "y":
        m.apply_translation((c1, mid, c2))
    else:
        m.apply_translation((c1, c2, mid))
    return m

def union(ms):
    ms = [m for m in ms if m is not None]
    return ms[0] if len(ms) == 1 else trimesh.boolean.union(ms, engine=ENGINE)

def diff(a, cutters):
    cutters = [c for c in cutters if c is not None]
    return a if not cutters else trimesh.boolean.difference([a] + cutters, engine=ENGINE)

HOLE_R = 5.25

# ---------------------------------------------------------------- tubes
def y_tube():
    t = box(0, 50, 0, 240, 0, 50)
    cav = box(3, 47, -1, 241, 3, 47)
    holes = [cyl("x", y, 25, -1, 51, HOLE_R) for y in (104, 132)]
    return diff(t, [cav] + holes)

def x_tube():
    t = box(50, 220, 0, 50, 0, 50)
    cav = box(49, 221, 3, 47, 3, 47)
    holes = [cyl("y", x, 25, -1, 51, HOLE_R) for x in (76, 108)]
    return diff(t, [cav] + holes)

def rail():
    # simplified HGR20 profile: base + slightly narrower top with side grooves
    base = box(15, 35, 60, 240, 50, 56)
    top = box(15, 35, 60, 240, 60.5, 67.5)
    mid = box(17.2, 32.8, 60, 240, 55.5, 61)
    m = union([base, top, mid])
    # rail mounting holes (counterbored) on top, typical 60 mm pitch
    cuts = []
    for y in np.arange(75, 240, 60):
        cuts.append(cyl("z", 25, y, 63.5, 68, 4.75))
        cuts.append(cyl("z", 25, y, 50, 63.6, 2.9))
    return diff(m, cuts)

# ---------------------------------------------------------------- bracket parts
def p1_cleat():
    leg_y = box(50, 56, 50, 150, 1, 49)
    leg_x = box(50, 125, 50, 56, 1, 49)
    m = union([leg_y, leg_x])
    holes = [cyl("x", y, 25, 49, 57, HOLE_R) for y in (104, 132)]
    holes += [cyl("y", x, 25, 49, 57, HOLE_R) for x in (76, 108)]
    return diff(m, holes)

def p2_cheek():
    m = box(-6, 0, 86, 148, 10, 48)
    return diff(m, [cyl("x", y, 25, -7, 1, HOLE_R) for y in (104, 132)])

def p3_cheek():
    m = box(54, 128, -8, 0, 0, 50)
    return diff(m, [cyl("y", x, 25, -9, 1, HOLE_R) for x in (76, 108)])

def sleeve_y(y):
    return diff(cyl("x", y, 25, 3, 47, 8.55), [cyl("x", y, 25, 2, 48, 5.35)])

def sleeve_x(x):
    return diff(cyl("y", x, 25, 3, 47, 8.55), [cyl("y", x, 25, 2, 48, 5.35)])

# ---------------------------------------------------------------- fasteners
# stack along axis, coordinate s measured from outer face of outer cheek going inward
# Y bolts (axis X): outer washer outer face at X = -10 ; head bearing at X=-10
# X bolts (axis Y): outer washer outer face at Y = -12
WASHER_T = 4.0
WASHER_R = 12.5
HEAD_H = 6.4
NUT_H = 11.0   # M10 nyloc

def washer(axis, c1, c2, a0, a1):
    return diff(cyl(axis, c1, c2, a0, a1, WASHER_R), [cyl(axis, c1, c2, a0 - 1, a1 + 1, HOLE_R)])

def bolt(axis, c1, c2, s_head, length):
    """Hex head outside, shank going inward (+axis). s_head = bearing face coordinate."""
    head = hexprism(axis, c1, c2, s_head - HEAD_H, s_head, 16.0)
    # small chamfer on head top
    shank = cyl(axis, c1, c2, s_head - 0.01, s_head + length, 5.0)
    tip = cyl(axis, c1, c2, s_head + length - 0.8, s_head + length + 0.01, 4.6)
    return union([head, shank])

def nut(axis, c1, c2, a0):
    """Nyloc nut starting at a0 going inward."""
    body = hexprism(axis, c1, c2, a0, a0 + NUT_H - 2.5, 16.0)
    top = cyl(axis, c1, c2, a0 + NUT_H - 3.0, a0 + NUT_H, 7.3, sections=48)
    m = union([body, top])
    return diff(m, [cyl(axis, c1, c2, a0 - 1, a0 + NUT_H + 1, 4.6)])

def fasteners_y(y):
    """Returns dict of meshes for one Y-tube bolt (axis X)."""
    s0 = -10.0
    grip_end = 56.0          # inner face of cleat
    inner_w_end = grip_end + WASHER_T   # 60
    return {
        "bolt": bolt("x", y, 25, s0, 85.0),
        "washer_out": washer("x", y, 25, s0, s0 + WASHER_T),
        "washer_in": washer("x", y, 25, grip_end, inner_w_end),
        "nut": nut("x", y, 25, inner_w_end),
    }

def fasteners_x(x):
    s0 = -12.0
    grip_end = 56.0
    inner_w_end = grip_end + WASHER_T
    return {
        "bolt": bolt("y", x, 25, s0, 90.0),
        "washer_out": washer("y", x, 25, s0, s0 + WASHER_T),
        "washer_in": washer("y", x, 25, grip_end, inner_w_end),
        "nut": nut("y", x, 25, inner_w_end),
    }

COL = dict(
    tube=(168, 176, 186, 255),
    rail=(214, 218, 224, 255),
    p1=(38, 110, 220, 255),
    p2=(245, 130, 25, 255),
    p3=(40, 170, 75, 255),
    sleeve=(240, 190, 30, 255),
    bolt=(58, 62, 70, 255),
    washer=(95, 100, 110, 255),
    nut=(70, 74, 84, 255),
)

def build_parts():
    parts = []
    def add(name, mesh, col, group):
        parts.append(dict(name=name, mesh=mesh, color=COL[col], group=group))
    add("Y_tube_50x50x3", y_tube(), "tube", "tube")
    add("X_tube_50x50x3", x_tube(), "tube", "tube")
    add("HGR20_rail", rail(), "rail", "rail")
    add("P1_inside_cleat", p1_cleat(), "p1", "p1")
    add("P2_Y_outer_cheek", p2_cheek(), "p2", "p2")
    add("P3_X_outer_cheek", p3_cheek(), "p3", "p3")
    for y in (104, 132):
        add(f"sleeve_Y_{y}", sleeve_y(y), "sleeve", "sleeve")
    for x in (76, 108):
        add(f"sleeve_X_{x}", sleeve_x(x), "sleeve", "sleeve")
    for y in (104, 132):
        f = fasteners_y(y)
        add(f"bolt_Y_{y}", f["bolt"], "bolt", "bolt_y")
        add(f"washer_out_Y_{y}", f["washer_out"], "washer", "bolt_y")
        add(f"washer_in_Y_{y}", f["washer_in"], "washer", "nut_y")
        add(f"nut_Y_{y}", f["nut"], "nut", "nut_y")
    for x in (76, 108):
        f = fasteners_x(x)
        add(f"bolt_X_{x}", f["bolt"], "bolt", "bolt_x")
        add(f"washer_out_X_{x}", f["washer_out"], "washer", "bolt_x")
        add(f"washer_in_X_{x}", f["washer_in"], "washer", "nut_x")
        add(f"nut_X_{x}", f["nut"], "nut", "nut_x")
    return parts

if __name__ == "__main__":
    parts = build_parts()
    scene = trimesh.Scene()
    for p in parts:
        m = p["mesh"].copy()
        m.visual = trimesh.visual.TextureVisuals(material=trimesh.visual.material.PBRMaterial(
            baseColorFactor=[c / 255 for c in p["color"]], metallicFactor=0.25, roughnessFactor=0.55))
        print(f"{p['name']:22s} faces={len(m.faces):6d} watertight={m.is_watertight} bounds={np.round(m.bounds, 1).tolist()}")
        scene.add_geometry(m, node_name=p["name"], geom_name=p["name"])
    import os
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "bolted-corner-bracket.glb")
    scene.export(out)
    print("saved", out)
