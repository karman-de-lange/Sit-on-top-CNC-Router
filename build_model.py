"""Open-bottom sit-on-top CNC router — v6.3 Audited Bolted Rebuild (1:1 mm).

v6.2: Z slide angles shortened from 250 to 200 mm (Z 100..300 at home); Z axis upgraded to HGR20/HGH20CA (300 mm rails
at 148 mm spacing X=436/584 directly over X blocks, 94.5 mm block c/c, left/right 75x6 carriage uprights extended to
Z=306 to back full rail, 6 mm 75x6 packer behind Z nut bridge, inner M5 block bolts 5.25 mm clear of angle root fillet);
laser moved to a low, removable, ±15 mm slotted 100x75x6 L-bracket (nominal lens bottom Z=80 at home -> 30 mm focus on
Z=0 gives 15.0 mm collet-nut clearance with bit removed; laser+bracket unbolts as one unit via 3x M5 for routing).

v6.1: X carriage horizontal bars -> two own 100x75x6 angles (100 mm faces at Z 51..151 / 153..253, 75 mm return legs
back toward the gantry, below and above the beam); 4 solid 75x15 X spacers -> 16x 15 mm sleeves from 19x2 tube;
Y-nut drive spacer stacks -> 8x 29 mm sleeves from 19x2 tube; lightening holes in the front web of each gantry upright;
4x M10 tie rods -> M8 class 8.8. Z assembly sits 4 mm closer to the gantry.
Axes: X = across gantry (0..1020 outer), Y = along side rails (0..1120 outer), Z = up, Z=0 = frame bottom / workpiece top.
100% BOLTED, ZERO WELDS. Supports 3 bolted gantry options via build_router(option="A"|"B"|"C"):
  - Option A (default/main): Monolithic 100x100x8 SAISC angle uprights (r1=12 mm root fillet, locally relieved at beam seat)
                             + 4x full-length M10 Class 8.8 tie rods + rear shear stop + bolted 100x75x6 Y-nut outrigger.
  - Option B: Beam-on-top saddle gantry — 10 mm steel foot plate + 2x vertical M10 through-bolts & 16x3 crush sleeves per end
              + 100x75x6 outer end-cap & rear gusset angles (zero tie rods, zero BK12 window cutout, zero root-fillet grinding).
  - Option C: Deep 10 mm steel side plate (full 110 mm cheek) + 10 mm foot plate + twin 100x75x6 front & rear outer foot cleats
              (16x M8 bolts/side) + 4x full-length M10 tie rods (zero outrigger, zero root-fillet grinding).

All 10 critical audit issues + moderate issues fixed across all 3 options:
  1. Real beam-to-upright joint (4x M10 tie rods or vertical M10 through-bolts + crush sleeves; internal blind end blocks deleted).
  2. Real upright-to-foot load path (monolithic 100x100x8 angle, or 16x M8 twin cleats / saddle pocket).
  3. All 8 Y-block M5 bolt holes drilled cleanly through the gantry foot/angle (rear 4 counterbored flush under beam).
  4. X HGR20 rails + X BF12/BK12 fastened into internal 6 mm tapped steel backing strips/plates inside the 100x50x2 beam.
  5. Y HGR20 rails fastened into internal 25x6 mm tapped steel backing strips inside the 50x50x3 Y tubes (7.5 full threads).
  6. X-carriage spine trimmed to Z = 460.0 mm (1.0 mm clear below Z motor at Z = 461.0 mm).
  7. X nut housing centred (X = 485..525) + XB_DX = 74 mm -> clears left X blocks & grease nipples by >2.2 mm.
  8. All Z-axis fasteners modelled, drilled, and reachable (Z blocks re-spaced clear of 40 mm X spacers; Z HGR15 M4x18 bolts
     engage backing bars; backing bars bolted to Z slide plate; Z/X nut housings, BK12/BF12, router clamp & laser bracket bolted).
  9. Real SAISC angle-iron root fillets modelled (100x75x6: r1=10 mm; 100x100x8: r1=12 mm). Y ballscrews shifted to X=-48/+1068
     so BF12/BK12 sit directly on the 6 mm angle foot (no loose 2 mm shims), clear of the 10 mm root fillet, tapped into the foot
     (flush Z=0 bottom). Each Y screw bracket and its hold-down are one continuous 282 mm angle with the full 100 mm leg.
 10. Hold-down clamp slots moved outboard of the Y ballscrew & nut housing (X=-89, on full 100 mm angle leg) with hex M10 bolts
     (no weak CSK heads in 6 mm leg).
"""
import math, os, sys
import numpy as np
import trimesh
from cad_lib import *
from parts_drive import *

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "corner3d"))
import corner_geom as CG

COL = dict(
    steel=[72, 78, 86, 255], steel_dark=[45, 48, 54, 255], plate_steel=[110, 116, 124, 255],
    alu=[196, 200, 206, 255], alu_dark=[146, 154, 164, 255], rail=[222, 226, 230, 255],
    block=[115, 124, 136, 255], screw=[205, 208, 212, 255], nut=[170, 140, 70, 255],
    black=[28, 28, 30, 255], motor=[38, 38, 42, 255], coupler=[210, 212, 216, 255],
    spider=[200, 60, 40, 255], bolt=[60, 62, 66, 255], router=[30, 110, 170, 255],
    router_dark=[25, 25, 28, 255], bit=[230, 190, 60, 255], laser=[40, 40, 44, 255],
    laser_accent=[180, 40, 160, 255], work=[214, 184, 136, 110], brass=[190, 150, 60, 255],
    corner_p1=[110, 116, 124, 255], corner_p2=[150, 112, 70, 255], corner_p3=[86, 112, 140, 255],
    sleeve=[190, 150, 60, 255], washer=[150, 154, 160, 255], nyloc=[70, 74, 84, 255],
    angle=[120, 126, 134, 255], backing=[155, 132, 95, 255], rod=[180, 175, 145, 255],
)

RAIL = {
    20: dict(W=20.0, H=17.5, groove_z=(6.0, 12.0), groove_d=1.6, hole_d=6.0, cb_d=9.5, cb_depth=8.5, pitch=60.0, end=20.0),
    15: dict(W=15.0, H=15.0, groove_z=(5.0, 10.5), groove_d=1.3, hole_d=4.5, cb_d=7.5, cb_depth=5.3, pitch=60.0, end=20.0),
}
BLOCK = {
    20: dict(W=44.0, L=77.5, H=30.0, end_t=3.0, nip_d=6.0),
    15: dict(W=34.0, L=61.4, H=24.0, end_t=2.8, nip_d=5.0),
}

# ------------------------------------------------------------------ geometry helpers
def hollow_tube(x0, x1, y0, y1, z0, z1, wall, axis):
    outer = box(x0, x1, y0, y1, z0, z1)
    if axis == "y":
        inner = box(x0 + wall, x1 - wall, y0 - 1, y1 + 1, z0 + wall, z1 - wall)
    elif axis == "x":
        inner = box(x0 - 1, x1 + 1, y0 + wall, y1 - wall, z0 + wall, z1 - wall)
    else:
        inner = box(x0 + wall, x1 - wall, y0 + wall, y1 - wall, z0 - 1, z1 + 1)
    return diff(outer, inner)

def angle_profile_2d(leg_a, leg_b, t, r_root, n_arc=8):
    """2D L-section in local (a, b) >= 0 with outer corner at (0, 0), legs along +a and +b,
    thickness t, and circular inside root fillet of radius r_root."""
    pts = [(0.0, 0.0), (leg_a, 0.0), (leg_a, t)]
    if r_root > 0.1:
        ca, cb = t + r_root, t + r_root
        for i in range(n_arc + 1):
            ang = -math.pi / 2 - (math.pi / 2) * (i / n_arc)  # -90 deg (t+r, t) -> -180 deg (t, t+r)
            pts.append((ca + r_root * math.cos(ang), cb + r_root * math.sin(ang)))
    else:
        pts.append((t, t))
    pts.extend([(t, leg_b), (0.0, leg_b)])
    return pts

def angle_along_y(x_corner, z_corner, sx, sz, leg_x, leg_z, t, r_root, y0, y1):
    """Extrude an SAISC angle section along Y from y0 to y1.
    Outer corner is at (x_corner, z_corner); legs extend in direction sx (+1/-1) in X and sz (+1/-1) in Z."""
    pts_local = angle_profile_2d(leg_x, leg_z, t, r_root)
    pts = [(x_corner + sx * a, z_corner + sz * b) for a, b in pts_local]
    return extrude_poly(pts, y0, y1, "xz")

def angle_along_x(y_corner, z_corner, sy, sz, leg_y, leg_z, t, r_root, x0, x1):
    """Extrude an SAISC angle section along X from x0 to x1.
    Outer corner is at (y_corner, z_corner); legs extend in direction sy (+1/-1) in Y and sz (+1/-1) in Z."""
    pts_local = angle_profile_2d(leg_y, leg_z, t, r_root)
    pts = [(y_corner + sy * a, z_corner + sz * b) for a, b in pts_local]
    return extrude_poly(pts, x0, x1, "yz")

def washer_axis(axis, c1, c2, a0, a1, d, od=None):
    od = od or d * 2.0
    a0, a1 = min(a0, a1), max(a0, a1)
    return diff(cyl(axis, c1, c2, a0, a1, od / 2, 28), cyl(axis, c1, c2, a0 - 1, a1 + 1, d / 2 + 0.3, 20))

def nyloc_axis(axis, c1, c2, a0, a1, d, flip=False):
    af = d * 1.6
    a0, a1 = min(a0, a1), max(a0, a1)
    h = a1 - a0
    if not flip:
        body = hex_nut(axis, c1, c2, a0, a0 + h * 0.72, af)
        top = cyl(axis, c1, c2, a0 + h * 0.68, a1, d * 0.72, 24)
    else:
        body = hex_nut(axis, c1, c2, a1 - h * 0.72, a1, af)
        top = cyl(axis, c1, c2, a0, a0 + h * 0.32, d * 0.72, 24)
    return diff(union([body, top]), cyl(axis, c1, c2, a0 - 1, a1 + 1, d / 2 - 0.3, 18))

def hex_bolt(axis, c1, c2, head_base, direction, d, shank_len, af=None, head_h=None):
    af = af or d * 1.6
    head_h = head_h or d * 0.64
    h0, h1 = sorted([head_base, head_base - direction * head_h])
    s0, s1 = sorted([head_base, head_base + direction * shank_len])
    head = hex_nut(axis, c1, c2, h0, h1, af)
    shank = cyl(axis, c1, c2, s0, s1, d / 2, 18)
    return union([head, shank])

def sleeve_axis(axis, c1, c2, a0, a1, ro=9.525, ri=7.525):
    a0, a1 = min(a0, a1), max(a0, a1)
    return diff(cyl(axis, c1, c2, a0, a1, ro, 28), [cyl(axis, c1, c2, a0 - 1, a1 + 1, ri, 20)])

def rail_mesh(size, axis, c_lat, base, a0, a1, normal="+z", shank_len=None, hole_shift=0.0):
    r = RAIL[size]
    W, H = r["W"], r["H"]
    sgn = 1 if normal[0] == "+" else -1
    nax = normal[1]
    top = base + sgn * H
    lo, hi = sorted([base, top])
    body = box(-W / 2, W / 2, a0, a1, lo, hi)
    cuts = []
    g0, g1 = r["groove_z"]
    for s in (-1, 1):
        zl, zh = sorted([base + sgn * g0, base + sgn * g1])
        xa = s * W / 2
        xb = s * (W / 2 - r["groove_d"])
        cuts.append(box(xa + s * 0.5, xb, a0 - 1, a1 + 1, zl, zh))
    L = a1 - a0
    n = int(math.floor((L - 2 * r["end"]) / r["pitch"])) + 1
    start = a0 + (L - (n - 1) * r["pitch"]) / 2
    hole_pos = [start + i * r["pitch"] + hole_shift for i in range(n)]
    for hp in hole_pos:
        cuts.append(cyl("z", 0, hp, lo - 1, hi + 1, r["hole_d"] / 2, 16))
        cb_lo, cb_hi = sorted([top, top - sgn * r["cb_depth"]])
        cuts.append(cyl("z", 0, hp, cb_lo - (0.01 if sgn > 0 else 0), cb_hi + (0.01 if sgn < 0 else 0), r["cb_d"] / 2, 20))
    body = diff(body, cuts)
    V = body.vertices.copy()
    if axis == "y" and nax == "z":
        Vw = np.c_[V[:, 0] + c_lat, V[:, 1], V[:, 2]]
    elif axis == "x" and nax == "z":
        Vw = np.c_[V[:, 1], V[:, 0] + c_lat, V[:, 2]]
    elif axis == "x" and nax == "y":
        Vw = np.c_[V[:, 1], V[:, 2], V[:, 0] + c_lat]
    elif axis == "z" and nax == "y":
        Vw = np.c_[V[:, 0] + c_lat, V[:, 2], V[:, 1]]
    elif axis == "z" and nax == "x":
        Vw = np.c_[V[:, 2], V[:, 0] + c_lat, V[:, 1]]
    else:
        raise ValueError((axis, normal))
    body.vertices = Vw
    if body.volume < 0:
        body.invert()
    bolts = []
    d = 5.0 if size == 20 else 4.0
    sl = shank_len if shank_len is not None else (20.0 if size == 20 else 18.0)
    for hp in hole_pos:
        cb_bottom = top - sgn * r["cb_depth"]
        if nax == "z":
            c1, c2 = c_lat, hp
        elif axis == "x" and nax == "y":
            c1, c2 = hp, c_lat
        elif axis == "z" and nax == "y":
            c1, c2 = c_lat, hp
        elif axis == "z" and nax == "x":
            c1, c2 = hp, c_lat
        bolts.append(socket_screw(nax, c1, c2, cb_bottom, -sgn, d, sl, head_d=d * 1.5, head_h=d * 0.8))
    return body, union(bolts), hole_pos

def block_mesh(size, axis, c_lat, base, c_along, normal="+z"):
    r = RAIL[size]; b = BLOCK[size]
    sgn = 1 if normal[0] == "+" else -1
    nax = normal[1]
    W, L, H = b["W"], b["L"], b["H"]
    rw = r["W"]
    top = base + sgn * H
    lo, hi = sorted([base, top])
    body = box(-W / 2, W / 2, c_along - L / 2, c_along + L / 2, lo, hi)
    zl, zh = sorted([base - sgn * 1.0, base + sgn * r["H"]])
    chan = box(-rw / 2 - 0.6, rw / 2 + 0.6, c_along - L / 2 - b["end_t"] - 1.0, c_along + L / 2 + b["end_t"] + 1.0, zl, zh)
    d = 4.2 if size == 20 else 3.3
    px = 16.0 if size == 20 else 13.0
    py = 18.0 if size == 20 else 15.0
    holes = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            hl, hh = sorted([top, top - sgn * 8.0])
            holes.append(cyl("z", sx * px, c_along + sy * py, hl - 0.01, hh + 0.01, d / 2, 14))
    body = diff(body, holes)
    extras = []
    for s in (-1, 1):
        e0 = c_along + s * L / 2
        e1 = e0 + s * b["end_t"]
        extras.append(box(-W / 2 + 1.0, W / 2 - 1.0, e0, e1, *sorted([base + sgn * 2.0, top - sgn * 1.0])))
    nip_base = c_along + L / 2 + b["end_t"]
    nip_z = base + sgn * (r["H"] + (H - r["H"]) / 2)
    extras.append(cyl("y", 0, nip_z, nip_base, nip_base + 5.0, b["nip_d"] / 2, 12))
    m = diff(union([body] + extras), chan)
    V = m.vertices.copy()
    if axis == "y" and nax == "z":
        Vw = np.c_[V[:, 0] + c_lat, V[:, 1], V[:, 2]]
    elif axis == "x" and nax == "y":
        Vw = np.c_[V[:, 1], V[:, 2], V[:, 0] + c_lat]
    elif axis == "z" and nax == "y":
        Vw = np.c_[V[:, 0] + c_lat, V[:, 2], V[:, 1]]
    else:
        raise ValueError((axis, normal))
    m.vertices = Vw
    if m.volume < 0:
        m.invert()
    return m

# ------------------------------------------------------------------ main builder
def build_router(gantry_option="A"):
    """Build the complete CNC router model for gantry_option in ('A', 'B', 'C').
    Returns dict(PARTS=..., P=..., ctx=...)."""
    assert gantry_option in ("A", "B", "C"), gantry_option
    foot_t = 6.0 if gantry_option == "A" else 10.0

    P = dict(
        GANTRY_OPTION=gantry_option,
        FX=1020.0, FY=1120.0, T=50.0, WALL=3.0,
        GD=50.0, GH=100.0,
        FOOT_T=foot_t,
        YB_SPAN=173.0,
        XB_DX=74.0,                         # 148 mm X-block c/c (clears centred X nut housing + grease nipple by >2.2 mm)
        RAIL_Y0=60.0, RAIL_LEN=1000.0,
        XRAIL_X0=10.0,
        SCREW_LEN=1000.0,
        ZRAIL_LEN=300.0,
        Z_SCREW_LEN=300.0,
        ROUTER_BODY_TOP_ABOVE_BIT=230.0,
        BIT_TIP_AT_Z0=25.0,
    )
    P["GZ0"] = 50.0 + 30.0 + foot_t         # 88.0 (Option A) or 90.0 (Options B & C)
    P["GZ1"] = P["GZ0"] + P["GH"]           # 188.0 or 190.0
    P["GCZ"] = (P["GZ0"] + P["GZ1"]) / 2.0  # 138.0 or 140.0
    P["RAIL_Y1"] = P["RAIL_Y0"] + P["RAIL_LEN"]
    P["YHOME"] = 530.0
    P["GY0"] = P["YHOME"] + P["YB_SPAN"] / 2.0 - P["GD"] / 2.0   # 591.5
    P["GY1"] = P["GY0"] + P["GD"]                                 # 641.5
    P["XHOME"] = P["FX"] / 2.0                                    # 510.0

    FX, FY, T, WALL = P["FX"], P["FY"], P["T"], P["WALL"]
    GY0, GY1, GZ0, GZ1, GCZ = P["GY0"], P["GY1"], P["GZ0"], P["GZ1"], P["GCZ"]
    GF = GY0

    PARTS = []
    def add(name, mesh, color, group="frame", material="steel", density=7850.0, mass=None):
        assert mesh is not None and len(mesh.faces) > 0, name
        PARTS.append(dict(name=name, mesh=mesh, color=color, group=group, material=material, density=density, mass=mass))

    def mirror_x(mesh):
        m = mesh.copy()
        V = m.vertices.copy()
        V[:, 0] = FX - V[:, 0]
        m.vertices = V
        m.invert()
        return m

    def place_corner(mesh, mx, my):
        m = mesh.copy()
        V = m.vertices.copy()
        if mx: V[:, 0] = FX - V[:, 0]
        if my: V[:, 1] = FY - V[:, 1]
        m.vertices = V
        if mx != my: m.invert()
        return m

    # -------------------------------------------------------------- 1. FRAME + Y RAILS + BACKING STRIPS
    # Y rails at X=25 / X=995; compute hole positions first so we drill the Y tubes and internal backing strips
    YRAIL_C = {"left": 25.0, "right": FX - 25.0}
    y_rail_meshes = {}
    y_rail_bolts = {}
    y_rail_hp = None
    for side in ("left", "right"):
        m, b, hp = rail_mesh(20, "y", YRAIL_C[side], 50.0, P["RAIL_Y0"], P["RAIL_Y1"], "+z", shank_len=20.0)
        y_rail_meshes[side] = m
        y_rail_bolts[side] = b
        y_rail_hp = hp

    HD_FRONT = (222.0, 282.0)
    HD_REAR = (838.0, 898.0)
    HD_BOLTS = {"front": (237.0, 267.0), "rear": (853.0, 883.0)}
    y_side_bolts_v = [104.0, 132.0, FY - 132.0, FY - 104.0] + list(HD_BOLTS["front"]) + list(HD_BOLTS["rear"])
    x_side_bolts_u = [76.0, 108.0, FX - 108.0, FX - 76.0]

    yl = hollow_tube(0, 50, 0, FY, 0, 50, WALL, "y")
    yr = hollow_tube(FX - 50, FX, 0, FY, 0, 50, WALL, "y")
    yl = diff(yl, [cyl("x", v, 25.0, -1, 51, 5.25, 28) for v in y_side_bolts_v]
                  + [cyl("z", YRAIL_C["left"], hp, 46.5, 51.0, 2.75, 16) for hp in y_rail_hp])
    yr = diff(yr, [cyl("x", v, 25.0, FX - 51, FX + 1, 5.25, 28) for v in y_side_bolts_v]
                  + [cyl("z", YRAIL_C["right"], hp, 46.5, 51.0, 2.75, 16) for hp in y_rail_hp])
    xf = hollow_tube(50, FX - 50, 0, 50, 0, 50, WALL, "x")
    xr = hollow_tube(50, FX - 50, FY - 50, FY, 0, 50, WALL, "x")
    xf = diff(xf, [cyl("y", u, 25.0, -1, 51, 5.25, 28) for u in x_side_bolts_u])
    xr = diff(xr, [cyl("y", u, 25.0, FY - 51, FY + 1, 5.25, 28) for u in x_side_bolts_u])
    add("frame_Y_side_tube_left_50x50x3_L1120", yl, COL["steel"])
    add("frame_Y_side_tube_right_50x50x3_L1120", yr, COL["steel"])
    add("frame_front_cross_tube_50x50x3_L920", xf, COL["steel"])
    add("frame_rear_cross_tube_50x50x3_L920", xr, COL["steel"])

    # Internal 20x6x1020 mm tapped mild steel backing strips inside Y tubes (Z=41..47, 6.5 mm above 19x2 sleeves!)
    for side in ("left", "right"):
        xc = YRAIL_C[side]
        strip = box(xc - 10.0, xc + 10.0, 50.0, FY - 50.0, 41.0, 47.0)
        strip = diff(strip, [cyl("z", xc, hp, 40.0, 48.0, 2.1, 14) for hp in y_rail_hp])
        add(f"Y_rail_internal_backing_strip_{side}_20x6_steel", strip, COL["backing"], "frame", "steel")

    # Bolted corner brackets (4 corners, exact corner_geom.py)
    CORNERS = [("front_left", False, False), ("front_right", True, False),
               ("rear_left", False, True), ("rear_right", True, True)]
    for nm, mx, my in CORNERS:
        tag = f"corner_{nm}"
        add(f"{tag}_P1_inside_cleat_100x75x6_angle_48mm", place_corner(CG.p1_cleat(), mx, my), COL["corner_p1"])
        add(f"{tag}_P3_X_tube_outer_cheek_6x50x75", place_corner(CG.p3_cheek(), mx, my), COL["corner_p3"])
        for v in (104, 132):
            add(f"{tag}_sleeve_19x2_Y_tube_v{v}", place_corner(CG.sleeve_y(v), mx, my), COL["sleeve"])
            f = CG.fasteners_y(v)
            add(f"{tag}_M10x75_hex_bolt_Y_tube_v{v}", place_corner(f["bolt"], mx, my), COL["bolt"])
            add(f"{tag}_DIN7349_washer_outer_Y_tube_v{v}", place_corner(f["washer_out"], mx, my), COL["washer"])
            add(f"{tag}_DIN7349_washer_inner_Y_tube_v{v}", place_corner(f["washer_in"], mx, my), COL["washer"])
            add(f"{tag}_M10_nyloc_nut_Y_tube_v{v}", place_corner(f["nut"], mx, my), COL["nyloc"])
        for u in (76, 108):
            add(f"{tag}_sleeve_19x2_X_tube_u{u}", place_corner(CG.sleeve_x(u), mx, my), COL["sleeve"])
            f = CG.fasteners_x(u)
            add(f"{tag}_M10x85_hex_bolt_X_tube_u{u}", place_corner(f["bolt"], mx, my), COL["bolt"])
            add(f"{tag}_DIN7349_washer_outer_X_tube_u{u}", place_corner(f["washer_out"], mx, my), COL["washer"])
            add(f"{tag}_DIN7349_washer_inner_X_tube_u{u}", place_corner(f["washer_in"], mx, my), COL["washer"])
            add(f"{tag}_M10_nyloc_nut_X_tube_u{u}", place_corner(f["nut"], mx, my), COL["nyloc"])

    # -------------------------------------------------------------- 2. Y AXIS + SCREW BRACKETS + OUTBOARD HOLD-DOWNS
    # Shifted Y screw outward to X=-48 (right +1068) so BF12/BK12 (W=60 -> X=-78..-18) clear the 10 mm root fillet
    # (which ends at X=-16) by 2 mm, and sit directly on Z=6 (6 mm horizontal leg of 100x75x6 angle; NO loose 2 mm shims!).
    YAX = {"left": -48.0, "right": FX + 48.0}
    YS_Z = 6.0 + 25.0   # 31.0 mm

    for side in ("left", "right"):
        add(f"Y_HGR20_rail_{side}_1000mm", y_rail_meshes[side], COL["rail"], "frame", "bearing_steel")
        add(f"Y_HGR20_rail_{side}_M5x20_bolts", y_rail_bolts[side], COL["bolt"], "frame", "steel")
        for i, yc in enumerate((P["YHOME"] - P["YB_SPAN"] / 2, P["YHOME"] + P["YB_SPAN"] / 2)):
            blk = block_mesh(20, "y", YRAIL_C[side], 50.0, yc, "+z")
            add(f"Y_HGH20CA_block_{side}_{'front' if i == 0 else 'rear'}", blk, COL["block"], "gantry", "bearing_steel")

    for side in ("left", "right"):
        xa = YAX[side]
        tip_fixed = 1076.0
        s_nut = tip_fixed - P["YHOME"]
        bs = ballscrew("y", xa, YS_Z, tip_fixed, True, P["SCREW_LEN"], s_nut, "", "frame", COL, base_dir="+z")
        add(f"Y_SFU1605_ballscrew_{side}_1000mm", bs["shaft"], COL["screw"], "frame", "steel")
        add(f"Y_SFU1605_ballnut_{side}", bs["nut"], COL["nut"], "gantry", "steel")
        nh = nut_housing("y", xa, YS_Z, P["YHOME"] - 29.0, False, "+z", 20.0)
        add(f"Y_SFU16_nut_housing_{side}", nh, COL["alu"], "gantry", "alu", 2700)
        shoulder = tip_fixed - 39.0   # 1037.0
        im = integrated_mount("y", xa, YS_Z, shoulder, +1, "-z", 25.0)
        add(f"Y_NEMA23_integrated_BK12_mount_{side}", im, COL["black"], "frame", "steel")
        motor_face = shoulder + 100.0
        body, shaft = nema23("y", xa, YS_Z, motor_face, +1)
        add(f"Y_NEMA23_motor_{side}_57x112", body, COL["motor"], "frame", "motor", mass=1.63)
        add(f"Y_NEMA23_shaft_{side}", shaft, COL["rail"], "frame", "steel")
        h1, sp, h2 = plum_coupler("y", xa, YS_Z, shoulder + 38.0, shoulder + 78.0)
        add(f"Y_coupler_hub_motor_{side}", h1, COL["coupler"], "frame", "alu", 2700)
        add(f"Y_coupler_spider_{side}", sp, COL["spider"], "frame", "pu", 1200)
        add(f"Y_coupler_hub_screw_{side}", h2, COL["coupler"], "frame", "alu", 2700)
        tip_float = tip_fixed - P["SCREW_LEN"]   # 76.0
        bf = bf_block_topmount("y", xa, YS_Z, tip_float - 20.0, "-z", 20.0, 25.0)
        add(f"Y_BF12_floating_support_{side}", bf, COL["black"], "frame", "steel")

    # Combined Y screw + hold-down brackets: continuous 100x75x6 angle with REAL r1=10 mm root fillet, Y=0..282 (front) and 838..1120 (rear)
    # Horizontal leg full 100 mm (X=-100..0), vertical leg trimmed to 48 mm (Z=0..48).
    # Local washer seat relief at v=104, 132 (Z=12..17) so DIN 7349 R=12.5 washer sits flat on X=-6.
    # M6 tapped holes in Z=0..6 foot for BF12 (Y=66, X=-71,-25) and BK12 (Y=1049.5, X=-71,-25) -> 6 full threads, flush Z=0!
    def make_ysb(y0, y1, corner_vs, brg_y, is_bf, end):
        br = angle_along_y(0.0, 0.0, -1.0, +1.0, 100.0, 48.0, 6.0, 10.0, y0, y1)
        cuts = []
        for v in corner_vs:
            cuts.append(cyl("x", v, 25.0, -7.0, 1.0, 5.25, 28))
            # Spot-face relief of root fillet toe under the DIN 7349 outer washer (R=12.5 -> Z=12.5..37.5)
            cuts.append(cyl("x", v, 25.0, -16.5, -6.0, 13.0, 32))
        for bx in (YAX["left"] - 23.0, YAX["left"] + 23.0):
            cuts.append(cyl("z", bx, brg_y, -0.5, 7.0, 2.5, 16))   # M6 tap drill
        h0, h1 = HD_FRONT if end == "front" else HD_REAR
        yc = (h0 + h1) / 2.0
        cuts.append(box(-94.5, -83.5, yc - 12.0, yc + 12.0, -1.0, 7.0))  # outboard M10 clamp slot at X=-89
        for v in HD_BOLTS[end]:
            cuts.append(cyl("x", v, 25.0, -7.0, 1.0, 5.25, 28))
            cuts.append(cyl("x", v, 25.0, -16.5, -6.0, 10.5, 28))   # fillet relief for DIN 125 washer
        br = diff(br, cuts)
        # Mounting bolts: BF12 step top Z=38.5 -> M6x40 + 2mm washer (tip Z=0.5); BK12 step top Z=36.0 -> M6x35 (tip Z=1.0)
        bolts = []
        for bx in (YAX["left"] - 23.0, YAX["left"] + 23.0):
            if is_bf:
                bolts.append(washer_axis("z", bx, brg_y, 38.5, 40.5, 6.0, od=12.0))
                bolts.append(socket_screw("z", bx, brg_y, 40.5, -1, 6.0, 40.0))
            else:
                bolts.append(socket_screw("z", bx, brg_y, 36.0, -1, 6.0, 35.0))
        return br, union(bolts)

    fb_l, fb_bolts_l = make_ysb(0.0, HD_FRONT[1], (104.0, 132.0), 66.0, True, "front")
    rb_l, rb_bolts_l = make_ysb(HD_REAR[0], FY, (FY - 132.0, FY - 104.0), 1049.5, False, "rear")
    add("Y_screw_bracket_and_hold_down_left_front_100x75x6_angle", fb_l, COL["angle"])
    add("Y_screw_bracket_and_hold_down_right_front_100x75x6_angle", mirror_x(fb_l), COL["angle"])
    add("Y_screw_bracket_and_hold_down_left_rear_100x75x6_angle", rb_l, COL["angle"])
    add("Y_screw_bracket_and_hold_down_right_rear_100x75x6_angle", mirror_x(rb_l), COL["angle"])
    add("Y_BF12_M6_mounting_bolts_left", fb_bolts_l, COL["bolt"])
    add("Y_BF12_M6_mounting_bolts_right", mirror_x(fb_bolts_l), COL["bolt"])
    add("Y_BK12_M6_mounting_bolts_left", rb_bolts_l, COL["bolt"])
    add("Y_BK12_M6_mounting_bolts_right", mirror_x(rb_bolts_l), COL["bolt"])

    # Hold-down side M10 through-bolts and anti-crush sleeves, through the combined angle above.
    # Standard M10x80 hex bolts + DIN 125 washers (no weak CSK in 6 mm leg).
    for end in ("front", "rear"):
        hd_fast = []
        hd_slv = []
        for v in HD_BOLTS[end]:
            hd_fast.append(washer_axis("x", v, 25.0, 50.0, 52.0, 10.0, od=20.0))
            hd_fast.append(hex_bolt("x", v, 25.0, 52.0, -1, 10.0, 70.0))
            hd_slv.append(sleeve_axis("x", v, 25.0, 3.0, 47.0))
            hd_fast.append(washer_axis("x", v, 25.0, -8.0, -6.0, 10.0, od=20.0))
            hd_fast.append(nyloc_axis("x", v, 25.0, -18.0, -8.0, 10.0, flip=True))
        add(f"hold_down_sleeves_left_{end}_19x2", union(hd_slv), COL["sleeve"])
        add(f"hold_down_sleeves_right_{end}_19x2", mirror_x(union(hd_slv)), COL["sleeve"])
        add(f"hold_down_M10_fasteners_left_{end}", union(hd_fast), COL["bolt"])
        add(f"hold_down_M10_fasteners_right_{end}", mirror_x(union(hd_fast)), COL["bolt"])

    # -------------------------------------------------------------- 3. GANTRY BEAM + INTERNAL RAIL/BK12 BACKING STRIPS
    XRAIL_Z = {"lower": GZ0 + 10.0, "upper": GZ1 - 10.0}
    x_rail_meshes = {}
    x_rail_bolts = {}
    x_rail_hp = None
    for nm, zc in XRAIL_Z.items():
        m, b, hp = rail_mesh(20, "x", zc, GF, P["XRAIL_X0"], P["XRAIL_X0"] + P["RAIL_LEN"], "-y", shank_len=18.0)
        x_rail_meshes[nm] = m
        x_rail_bolts[nm] = b
        x_rail_hp = hp

    beam = hollow_tube(0, FX, GY0, GY1, GZ0, GZ1, 2.0, "x")
    beam_cuts = []
    # X rail M5 clearance holes in front 2 mm wall
    for zc in XRAIL_Z.values():
        for hp in x_rail_hp:
            beam_cuts.append(cyl("y", hp, zc, GY0 - 1.0, GY0 + 3.0, 2.75, 16))
    # X BF12 (X=16, Z=GCZ+-23) and X BK12 (X=999.5, Z=GCZ+-23) M6 clearance holes in front 2 mm wall
    for bx in (16.0, 999.5):
        for sz in (-23.0, 23.0):
            beam_cuts.append(cyl("y", bx, GCZ + sz, GY0 - 1.0, GY0 + 3.0, 3.25, 16))
    if gantry_option == "B":
        # Vertical M10 through-bolt holes in top & bottom walls of beam at X=62, 86 (and right mirror), Y=621.5
        for bx in (62.0, 86.0, FX - 86.0, FX - 62.0):
            beam_cuts.append(cyl("z", bx, 621.5, GZ0 - 1.0, GZ1 + 1.0, 5.25, 24))
    beam = diff(beam, beam_cuts)
    add("gantry_beam_100x50x2_L1020_existing_stock", beam, COL["steel_dark"], "gantry", "steel")

    # Internal 20x6x1012 mm tapped steel backing strips for upper & lower X HGR20 rails.
    # 16x6 is not stocked. Notch 2 mm at both ends to clear the 60x6 bearing backing plates.
    for nm, z0s, z1s in (("lower", GZ0 + 2.0, GZ0 + 22.0), ("upper", GZ1 - 22.0, GZ1 - 2.0)):
        st = box(4.0, FX - 4.0, GY0 + 2.0, GY0 + 8.0, z0s, z1s)
        zc = XRAIL_Z[nm]
        cuts = [cyl("y", hp, zc, GY0 + 1.0, GY0 + 9.0, 2.1, 14) for hp in x_rail_hp]
        nz0, nz1 = ((GZ0 + 20.0, GZ0 + 23.0) if nm == "lower" else (GZ1 - 23.0, GZ1 - 20.0))
        for xa, xb in ((3.0, 33.0), (983.0, FX - 3.0)):
            cuts.append(box(xa, xb, GY0 + 1.0, GY0 + 9.0, nz0, nz1))
        st = diff(st, cuts)
        add(f"X_rail_internal_backing_strip_{nm}_20x6_steel", st, COL["backing"], "gantry", "steel")

    # Internal 60x6 mm tapped steel backing plates for X BF12 (left) and X BK12 (right)
    for tag, x0p, x1p, bx in (("left_BF12", 4.0, 32.0, 16.0), ("right_BK12", 984.0, FX - 4.0, 999.5)):
        bp = box(x0p, x1p, GY0 + 2.0, GY0 + 8.0, GZ0 + 20.0, GZ1 - 20.0)
        bp = diff(bp, [cyl("y", bx, GCZ + sz, GY0 + 1.0, GY0 + 9.0, 2.5, 16) for sz in (-23.0, 23.0)])
        add(f"X_{tag}_internal_backing_plate_28x60x6_from_75x6_steel", bp, COL["backing"], "gantry", "steel")

    # -------------------------------------------------------------- 4. GANTRY UPRIGHTS (OPTIONS A, B, C)
    yf_foot, yr_foot = P["YHOME"] - 135.0, P["YHOME"] + 135.0   # 395..665
    yb_front_c = P["YHOME"] - P["YB_SPAN"] / 2.0                # 443.5
    yb_rear_c = P["YHOME"] + P["YB_SPAN"] / 2.0                 # 616.5
    nh_holes_l = [(YAX["left"] + sx, P["YHOME"] - 29.0 + sy) for sx in (-20.0, 20.0) for sy in (8.0, 32.0)]

    # Y nut drive spacer (Options B & C only: spans Z=51.0..80.0, 29 mm tall).
    # v6.3 Option A: the Y-nut outrigger is flipped and lowered so its 75 mm leg sits directly on the
    # DSG16H nut housing top (Z 51); the 8 x 29 mm sleeves are deleted.
    for side in (("left", "right") if gantry_option != "A" else ()):
        xa = YAX[side]
        hls = [(xa + sx, P["YHOME"] - 29.0 + sy) for sx in (-20.0, 20.0) for sy in (8.0, 32.0)]
        # v6.1: four 29 mm sleeves per side cut from bought 19x2.0 tube (OD 19.05, ID 15.05), one per M5 bolt.
        # Same 29 mm stack (Z 51..80) and same bolt pattern as the former solid 15 + 14 mm spacers.
        sl = [sleeve_axis("z", xx, yy, YS_Z + 20.0, 80.0) for xx, yy in hls]
        add(f"Y_nut_drive_spacer_{side}_4x_29mm_sleeves_19x2_tube", union(sl), COL["sleeve"], "gantry", "steel")

    def add_tie_rods(x_outer_face_l, x_outer_face_r):
        """4x full-length M8 Class 8.8 threaded rods through hollow 100x50x2 beam + washers + nylocs outside uprights (v6.1)."""
        rod_ys = (GY0 + 17.0, GY1 - 11.0)     # 608.5, 630.5 (22 mm c/c -> 2 mm gap between 20 mm OD washers, 4 mm clear of strips/wall)
        rod_zs = (GZ0 + 26.0, GZ1 - 26.0)     # 114, 162 (Option A) or 116, 164 (Option C)
        rods, hw = [], []
        for yy in rod_ys:
            for zz in rod_zs:
                rods.append(cyl("x", yy, zz, x_outer_face_l - 13.0, x_outer_face_r + 13.0, 4.0, 20))
                hw.append(washer_axis("x", yy, zz, x_outer_face_l - 1.6, x_outer_face_l, 8.0, od=16.0))
                hw.append(nyloc_axis("x", yy, zz, x_outer_face_l - 9.6, x_outer_face_l - 1.6, 8.0, flip=True))
                hw.append(washer_axis("x", yy, zz, x_outer_face_r, x_outer_face_r + 1.6, 8.0, od=16.0))
                hw.append(nyloc_axis("x", yy, zz, x_outer_face_r + 1.6, x_outer_face_r + 9.6, 8.0, flip=False))
        add("gantry_4x_M8_full_length_tie_rods", union(rods), COL["rod"], "gantry", "steel")
        add("gantry_tie_rod_washers_and_nylocs", union(hw), COL["nyloc"], "gantry", "steel")
        return [(yy, zz) for yy in rod_ys for zz in rod_zs]

    if gantry_option == "A":
        # OPTION A: Monolithic owned 100x75x6 SAISC unequal angle uprights (100 mm vertical, 75 mm horizontal, r1=10 mm)
        # + 4x M10 tie rods + 20x6 rear shear stop cleat + bolted 100x75x6 Y-nut outrigger.
        rod_pts = add_tie_rods(-6.0, FX + 6.0)
        LIGHT_HOLES = [(448.5, 130.0)]
        outrig_y0, outrig_y1 = 493.0, 545.0   # 52 mm long -> clears right X BK12 neck (Y=548.5) by 3.5 mm!
        # v6.3: outrigger lowered, so the 4x M8 move down to Z 106 / 136 (was 108 / 138).
        # Lower row Z 106: hole bottom 101.75 >= 96 (foot top 86 + r10 root fillet); inside M8 washer
        # (OD 16) bottom Z 98.0 -> 2.0 mm above the fillet. Upper row Z 136: 15 mm to the leg top Z 151.
        outrig_bolts_yz = [(506.0, 106.0), (506.0, 136.0), (532.0, 106.0), (532.0, 136.0)]
        stop_bolts_xy = [(32.0, GY1 + 10.0), (56.0, GY1 + 10.0)]

        for side in ("left", "right"):
            is_l = (side == "left")
            # Build left canonical angle then mirror if right (75 mm horizontal leg X=-6..69, 100 mm vertical leg Z=80..180)
            ang = angle_along_y(-6.0, 80.0, +1.0, +1.0, 75.0, 100.0, 6.0, 10.0, yf_foot, yr_foot)
            cuts = []
            # 1) Trim front horizontal leg to X=52 (Y=395..591.5) for full X-carriage travel (682 mm)
            cuts.append(box(52.0, 72.0, yf_foot - 1.0, GY0, 79.0, 88.0))
            # 1b) Local root-fillet relief in beam + lower X-rail seat zone (Y=572..643) so beam & rail sit dead square
            cuts.append(box(0.0, 11.0, GF - 20.0, GY1 + 1.5, 86.0, 97.0))
            # 1c) Spot-face front outer Y-block bolt seats (X=9) clear of the 10 mm root fillet
            for sy in (-18.0, 18.0):
                cuts.append(cyl("z", YRAIL_C["left"] - 16.0, yb_front_c + sy, 86.0, 97.0, 5.2, 18))
            # 2) All 8 Y-block M5 through-holes drilled cleanly through Z=80..86 (rear 4 recessed flush Z=83.2..86 for DIN 7991 FHCS)
            for yc in (yb_front_c, yb_rear_c):
                for sx in (-16.0, 16.0):
                    for sy in (-18.0, 18.0):
                        cuts.append(cyl("z", YRAIL_C["left"] + sx, yc + sy, 79.0, 87.0, 2.75, 16))
                        if yc == yb_rear_c:
                            cuts.append(cyl("z", YRAIL_C["left"] + sx, yc + sy, 83.2, 87.0, 5.1, 18))
            # 3) 4x M10 tie-rod clearance holes in vertical leg
            for yy, zz in rod_pts:
                cuts.append(cyl("x", yy, zz, -7.0, 1.0, 4.5, 24))   # M8 tie rod, 9 mm clearance
            # 4) 4x M8 outrigger mounting holes in vertical leg
            for yy, zz in outrig_bolts_yz:
                cuts.append(cyl("x", yy, zz, -7.0, 1.0, 4.25, 20))
            # 5) 2x M6 tapped rear shear-stop holes in 6 mm horizontal leg (Y=651.5, no nut underneath -> clears rear Y block!)
            for xx, yy in stop_bolts_xy:
                cuts.append(cyl("z", xx, yy, 79.0, 87.0, 2.5, 18))
            # 6) Right-side X BK12 coupler neck cutout window (Y=546.5..593.5, Z=104..168)
            if not is_l:
                cuts.append(box(-7.0, 1.0, GF - 45.0, GF + 2.0, GCZ - 32.0, GCZ + 32.0))
            # 7) v6.1 lightening holes in the front vertical web (Y 395..591.5, in front of the beam).
            #    The brief asks for three 50 mm holes per upright, but the front web only has room for ONE:
            #    Y 395..501.75 is clear (28 mm to the front end, 28 mm to the first outrigger M8 bolt);
            #    between the outrigger bolts (end 536.25) and the beam front (591.5) there is only 55 mm,
            #    and the rear tail (641.5..665) is 23.5 mm. See rebuild notes.
            for hy, hz in LIGHT_HOLES:
                cuts.append(cyl("x", hy, hz, -7.0, 1.0, 25.0, 64))
            ang = diff(ang, cuts)
            if not is_l:
                ang = mirror_x(ang)
            add(f"gantry_monolithic_upright_{side}_100x75x6_angle", ang, COL["angle"], "gantry", "steel")

            # Y-block M5 bolts (front: M5x12 SHCS from Z=86; rear: M5x12 DIN 7991 countersunk flush at Z=86 -> 6 mm into block!)
            fb = []
            for yc in (yb_front_c, yb_rear_c):
                for sx in (-16.0, 16.0):
                    for sy in (-18.0, 18.0):
                        if yc == yb_front_c:
                            fb.append(socket_screw("z", YRAIL_C[side] + sx, yc + sy, 86.0, -1, 5.0, 12.0))
                        else:
                            fb.append(socket_screw("z", YRAIL_C[side] + sx, yc + sy, 83.2, -1, 5.0, 9.2, head_d=9.8, head_h=2.8))
            add(f"gantry_Y_block_8x_M5_bolts_{side}", union(fb), COL["bolt"], "gantry", "steel")

            # v6.3 Bolted Y-nut outrigger: same 52 mm piece of owned 100x75x6 angle, flipped and lowered.
            # 75 mm leg horizontal, lying ON the DSG16H top: X=-81..-6, Z=51..57 (true 75 mm leg, was modelled 78).
            # 100 mm leg vertical against the upright outer face: X=-12..-6, Z=51..151. Outer corner (-6, 51).
            out = angle_along_y(-6.0, 51.0, -1.0, +1.0, 75.0, 100.0, 6.0, 10.0, outrig_y0, outrig_y1)
            ocuts = [cyl("x", yy, zz, -13.0, -5.0, 4.25, 20) for yy, zz in outrig_bolts_yz]
            ocuts += [cyl("z", xx, yy, 50.0, 58.0, 2.75, 16) for xx, yy in nh_holes_l]
            out = diff(out, ocuts)
            # Outrigger -> upright 4x M8x25 SHCS + washers + nylocs inside (X=0..10, open in front of beam!)
            ob = []
            for yy, zz in outrig_bolts_yz:
                ob.append(socket_screw("x", yy, zz, -12.0, +1, 8.0, 24.0))
                ob.append(washer_axis("x", yy, zz, 0.0, 1.6, 8.0))
                ob.append(nyloc_axis("x", yy, zz, 1.6, 9.6, 8.0))
            # v6.3 outrigger 75 leg -> Y DSG16H nut housing: 4x M5x16 SHCS from Z=57 down to Z=41
            # -> 10 mm into the DSG16H (modelled M5 holes are 12 mm deep from the housing top Z 51).
            db = [socket_screw("z", xx, yy, 57.0, -1, 5.0, 16.0) for xx, yy in nh_holes_l]
            # Rear shear stop cleat (52x20x6 from bought 20x6 flat, 2x M6x12 tapped into 6 mm leg — flush at Z=80!)
            st_blk = box(16.0, 68.0, GY1, GY1 + 20.0, 86.0, 92.0)
            st_blk = diff(st_blk, [cyl("z", xx, yy, 85.0, 93.0, 3.25, 18) for xx, yy in stop_bolts_xy])
            st_bolts = [socket_screw("z", xx, yy, 92.0, -1, 6.0, 12.0) for xx, yy in stop_bolts_xy]
            if not is_l:
                out = mirror_x(out)
                ob = [mirror_x(m) for m in ob]
                db = [mirror_x(m) for m in db]
                st_blk = mirror_x(st_blk)
                st_bolts = [mirror_x(m) for m in st_bolts]
            add(f"gantry_Y_nut_outrigger_{side}_100x75x6_angle", out, COL["corner_p2"], "gantry", "steel")
            add(f"gantry_outrigger_4x_M8_bolts_{side}", union(ob), COL["bolt"], "gantry", "steel")
            add(f"Y_nut_drive_4x_M5_bolts_{side}", union(db), COL["bolt"], "gantry", "steel")
            add(f"gantry_rear_shear_stop_{side}_steel", st_blk, COL["plate_steel"], "gantry", "steel")
            add(f"gantry_rear_shear_stop_M6_bolts_{side}", union(st_bolts), COL["bolt"], "gantry", "steel")

    elif gantry_option == "B":
        # OPTION B: Beam-on-top saddle gantry — L-notched 10 mm steel foot plate (Z=80..90) + 2x vertical M10 through-bolts
        # with 16x3 anti-crush sleeves per end (X=62, 86, Y=621.5) + 6x50 top strap + 100x75x6 outer end-cap (Y=595..665,
        # clears right X BK12 completely -> ZERO window cutting!) + 100x75x6 rear gusset angle.
        yr_foot_b = 685.0   # +20 mm behind beam to give 43.5 mm flange for rear gusset M8 bolts clear of r1=10 mm fillet
        vbolt_xs = (62.0, 86.0)
        vbolt_y = 621.5
        cap_bolts_xy = [(-62.0, 610.0), (-62.0, 650.0), (-32.0, 610.0), (-32.0, 650.0)]
        gus_bolts_xy = [(22.0, 670.0), (54.0, 670.0), (86.0, 670.0)]

        for side in ("left", "right"):
            is_l = (side == "left")
            # L-notched 10 mm steel foot plate: X=-80..52 in front (Y=395..591.5) so X carriage keeps full travel,
            # X=-80..102 under & behind beam (Y=591.5..685) to carry inboard vertical M10 through-bolts & rear gusset!
            foot_prof = [(-80.0, yf_foot), (52.0, yf_foot), (52.0, GY0), (102.0, GY0),
                         (102.0, yr_foot_b), (-80.0, yr_foot_b)]
            foot = extrude_poly(foot_prof, 80.0, 90.0, "xy")
            fcuts = []
            # 8x Y-block M5 holes (rear 4 counterbored flush Z=84.5..90)
            for yc in (yb_front_c, yb_rear_c):
                for sx in (-16.0, 16.0):
                    for sy in (-18.0, 18.0):
                        fcuts.append(cyl("z", YRAIL_C["left"] + sx, yc + sy, 79.0, 91.0, 2.75, 16))
                        if yc == yb_rear_c:
                            fcuts.append(cyl("z", YRAIL_C["left"] + sx, yc + sy, 84.5, 91.0, 4.7, 18))
            # 4x Y-nut drive M5 holes
            for xx, yy in nh_holes_l:
                fcuts.append(cyl("z", xx, yy, 79.0, 91.0, 2.75, 16))
                fcuts.append(cyl("z", xx, yy, 85.0, 91.0, 4.7, 18))
            # 2x vertical M10 beam clamp holes
            for bx in vbolt_xs:
                fcuts.append(cyl("z", bx, vbolt_y, 79.0, 91.0, 5.25, 24))
            # 4x M8 outer end-cap holes + 3x M8 rear gusset holes
            for xx, yy in cap_bolts_xy + gus_bolts_xy:
                fcuts.append(cyl("z", xx, yy, 79.0, 91.0, 4.25, 20))
            foot = diff(foot, fcuts)

            # Outer end-cap 100x75x6 angle (Y=595..665 -> 3.5 mm behind right X BK12, zero cutout needed!)
            cap = angle_along_y(0.0, 90.0, -1.0, +1.0, 75.0, 100.0, 6.0, 10.0, 595.0, 665.0)
            cap = diff(cap, [cyl("z", xx, yy, 89.0, 97.0, 4.25, 20) for xx, yy in cap_bolts_xy])

            # Rear gusset 100x75x6 angle behind beam (X=0..102, Y=641.5..685, Z=90..190)
            gus = angle_along_x(GY1, 90.0, +1.0, +1.0, 43.5, 100.0, 6.0, 10.0, 0.0, 102.0)
            gus = diff(gus, [cyl("z", xx, yy, 89.0, 97.0, 4.25, 20) for xx, yy in gus_bolts_xy])

            # Top 6x50 steel clamping strap across beam top (X=0..102, Y=591.5..641.5, Z=190..196)
            strap = box(0.0, 102.0, GY0, GY1, GZ1, GZ1 + 6.0)
            strap = diff(strap, [cyl("z", bx, vbolt_y, GZ1 - 1.0, GZ1 + 7.0, 5.25, 24) for bx in vbolt_xs])

            # Vertical M10x135 hex through-bolts + 16x3 vertical crush sleeves inside beam + washers + nylocs
            vbolts, vslv = [], []
            for bx in vbolt_xs:
                vslv.append(sleeve_axis("z", bx, vbolt_y, GZ0 + 2.0, GZ1 - 2.0))
                vbolts.append(washer_axis("z", bx, vbolt_y, GZ1 + 6.0, GZ1 + 8.0, 10.0, od=20.0))
                vbolts.append(hex_bolt("z", bx, vbolt_y, GZ1 + 8.0, -1, 10.0, 132.0))
                vbolts.append(washer_axis("z", bx, vbolt_y, 78.0, 80.0, 10.0, od=20.0))
                vbolts.append(nyloc_axis("z", bx, vbolt_y, 68.0, 78.0, 10.0, flip=True))

            # M8 bolts for cap + gusset into foot plate (nuts cleanly underneath foot Z=70..80, clear of Y blocks!)
            cbolts = []
            for xx, yy in cap_bolts_xy + gus_bolts_xy:
                cbolts.append(socket_screw("z", xx, yy, 96.0, -1, 8.0, 28.0))
                cbolts.append(washer_axis("z", xx, yy, 78.4, 80.0, 8.0))
                cbolts.append(nyloc_axis("z", xx, yy, 70.4, 78.4, 8.0, flip=True))

            # Y-block M5 bolts & Y-nut drive M5 bolts
            fb = []
            for yc in (yb_front_c, yb_rear_c):
                for sx in (-16.0, 16.0):
                    for sy in (-18.0, 18.0):
                        if yc == yb_front_c:
                            fb.append(socket_screw("z", YRAIL_C["left"] + sx, yc + sy, 90.0, -1, 5.0, 16.0))
                        else:
                            fb.append(socket_screw("z", YRAIL_C["left"] + sx, yc + sy, 84.5, -1, 5.0, 10.5, head_d=8.5, head_h=4.5))
            db = [socket_screw("z", xx, yy, 85.0, -1, 5.0, 41.0) for xx, yy in nh_holes_l]

            if not is_l:
                foot = mirror_x(foot); cap = mirror_x(cap); gus = mirror_x(gus); strap = mirror_x(strap)
                vbolts = [mirror_x(m) for m in vbolts]; vslv = [mirror_x(m) for m in vslv]
                cbolts = [mirror_x(m) for m in cbolts]; fb = [mirror_x(m) for m in fb]; db = [mirror_x(m) for m in db]

            add(f"gantry_foot_plate_{side}_10mm_steel", foot, COL["plate_steel"], "gantry", "steel")
            add(f"gantry_outer_end_cap_{side}_100x75x6_angle", cap, COL["angle"], "gantry", "steel")
            add(f"gantry_rear_gusset_{side}_100x75x6_angle", gus, COL["corner_p2"], "gantry", "steel")
            add(f"gantry_top_clamp_strap_{side}_6x50_steel", strap, COL["plate_steel"], "gantry", "steel")
            add(f"gantry_beam_crush_sleeves_{side}_17.1x3.2", union(vslv), COL["sleeve"], "gantry", "steel")
            add(f"gantry_vertical_M10_through_bolts_{side}", union(vbolts), COL["bolt"], "gantry", "steel")
            add(f"gantry_saddle_M8_bolts_{side}", union(cbolts), COL["bolt"], "gantry", "steel")
            add(f"gantry_Y_block_8x_M5_bolts_{side}", union(fb), COL["bolt"], "gantry", "steel")
            add(f"Y_nut_drive_4x_M5_bolts_{side}", union(db), COL["bolt"], "gantry", "steel")

    elif gantry_option == "C":
        # OPTION C: Deep 10 mm steel side plate (Z=90..200) + 10 mm steel foot plate (Z=80..90)
        # + Twin 100x75x6 outer foot cleats (Front Y=395..495 + Rear Y=595..665, 16x M8 bolts/side!)
        # + 4x full-length M10 tie rods through beam.
        rod_pts = add_tie_rods(-10.0, FX + 10.0)
        yr_foot_c = 688.0       # +23 mm behind beam so rear outer cleat sits cleanly behind tie-rod washers (Y=640.5)
        fc_y = (395.0, 495.0)
        rc_y = (644.0, yr_foot_c)  # 3.5 mm clear behind tie-rod washers & clear of right X BK12!
        fc_hbolts = [(yy, zz) for yy in (418.0, 472.0) for zz in (118.0, 148.0)]
        fc_vbolts = [(xx, yy) for xx in (-68.0, -38.0) for yy in (418.0, 472.0)]
        rc_hbolts = [(yy, zz) for yy in (666.0,) for zz in (118.0, 148.0)]
        rc_vbolts = [(xx, yy) for xx in (-68.0, -38.0) for yy in (666.0,)]
        all_hbolts = fc_hbolts + rc_hbolts
        all_vbolts = fc_vbolts + rc_vbolts

        for side in ("left", "right"):
            is_l = (side == "left")
            foot = box(-80.0, 52.0, yf_foot, yr_foot_c, 80.0, 90.0)
            fcuts = []
            for yc in (yb_front_c, yb_rear_c):
                for sx in (-16.0, 16.0):
                    for sy in (-18.0, 18.0):
                        fcuts.append(cyl("z", YRAIL_C["left"] + sx, yc + sy, 79.0, 91.0, 2.75, 16))
                        if yc == yb_rear_c:
                            fcuts.append(cyl("z", YRAIL_C["left"] + sx, yc + sy, 84.5, 91.0, 4.7, 18))
            for xx, yy in nh_holes_l:
                fcuts.append(cyl("z", xx, yy, 79.0, 91.0, 2.75, 16))
                fcuts.append(cyl("z", xx, yy, 85.0, 91.0, 4.7, 18))
            for xx, yy in all_vbolts:
                fcuts.append(cyl("z", xx, yy, 79.0, 91.0, 4.25, 20))
            foot = diff(foot, fcuts)

            # Deep 10 mm steel side plate (X=-10..0, Y=395..665, Z=90..200)
            sp = box(-10.0, 0.0, yf_foot, yr_foot_c, 90.0, 200.0)
            scuts = [cyl("x", yy, zz, -11.0, 1.0, 4.5, 24) for yy, zz in rod_pts]   # M8 tie rod
            scuts += [cyl("x", yy, zz, -11.0, 1.0, 4.25, 20) for yy, zz in all_hbolts]
            if not is_l:
                scuts.append(box(-11.0, 1.0, GF - 45.0, GF + 2.0, GCZ - 32.0, GCZ + 32.0))
            sp = diff(sp, scuts)

            # Twin 100x75x6 outer cleats (real r1=10 mm root fillet; bolts at X=-38,-68 and Z=118,148 clear fillet at -26/106!)
            fc = angle_along_y(-10.0, 90.0, -1.0, +1.0, 70.0, 75.0, 6.0, 10.0, fc_y[0], fc_y[1])
            fc = diff(fc, [cyl("x", yy, zz, -17.0, -9.0, 4.25, 20) for yy, zz in fc_hbolts]
                        + [cyl("z", xx, yy, 89.0, 97.0, 4.25, 20) for xx, yy in fc_vbolts])
            rc = angle_along_y(-10.0, 90.0, -1.0, +1.0, 70.0, 75.0, 6.0, 10.0, rc_y[0], rc_y[1])
            rc = diff(rc, [cyl("x", yy, zz, -17.0, -9.0, 4.25, 20) for yy, zz in rc_hbolts]
                        + [cyl("z", xx, yy, 89.0, 97.0, 4.25, 20) for xx, yy in rc_vbolts])

            # Cleat M8 bolts: front horizontal bolts have nuts inside X=0..10 (open!); rear horizontal bolts are behind/beside
            # the beam (Y=612, 648): Y=648 is behind beam (open!), Y=612 sits right at the beam end so we tap Y=612 into the
            # 10 mm steel side plate (10 mm / 1.25 = 8 full threads of M8 in steel — zero nut protrusion inside beam!).
            cbolts = []
            for yy, zz in all_hbolts:
                if yy < GY0 or yy > GY1:
                    cbolts.append(socket_screw("x", yy, zz, -16.0, +1, 8.0, 28.0))
                    cbolts.append(washer_axis("x", yy, zz, 0.0, 1.6, 8.0))
                    cbolts.append(nyloc_axis("x", yy, zz, 1.6, 9.6, 8.0))
                else:
                    # Tapped into 10 mm steel side plate (tip at X=-0.5 -> 9.5 mm = 7.6 threads, flush inside!)
                    cbolts.append(socket_screw("x", yy, zz, -16.0, +1, 8.0, 15.5))
            for xx, yy in all_vbolts:
                cbolts.append(socket_screw("z", xx, yy, 96.0, -1, 8.0, 28.0))
                cbolts.append(washer_axis("z", xx, yy, 78.4, 80.0, 8.0))
                cbolts.append(nyloc_axis("z", xx, yy, 70.4, 78.4, 8.0, flip=True))

            fb = []
            for yc in (yb_front_c, yb_rear_c):
                for sx in (-16.0, 16.0):
                    for sy in (-18.0, 18.0):
                        if yc == yb_front_c:
                            fb.append(socket_screw("z", YRAIL_C["left"] + sx, yc + sy, 90.0, -1, 5.0, 16.0))
                        else:
                            fb.append(socket_screw("z", YRAIL_C["left"] + sx, yc + sy, 84.5, -1, 5.0, 10.5, head_d=8.5, head_h=4.5))
            db = [socket_screw("z", xx, yy, 85.0, -1, 5.0, 41.0) for xx, yy in nh_holes_l]

            if not is_l:
                foot = mirror_x(foot); sp = mirror_x(sp); fc = mirror_x(fc); rc = mirror_x(rc)
                cbolts = [mirror_x(m) for m in cbolts]; fb = [mirror_x(m) for m in fb]; db = [mirror_x(m) for m in db]

            add(f"gantry_foot_plate_{side}_10mm_steel", foot, COL["plate_steel"], "gantry", "steel")
            add(f"gantry_deep_side_plate_{side}_10mm_steel", sp, COL["steel"], "gantry", "steel")
            add(f"gantry_front_cleat_{side}_100x75x6_angle", fc, COL["angle"], "gantry", "steel")
            add(f"gantry_rear_cleat_{side}_100x75x6_angle", rc, COL["corner_p2"], "gantry", "steel")
            add(f"gantry_cleats_12x_M8_bolts_{side}", union(cbolts), COL["bolt"], "gantry", "steel")
            add(f"gantry_Y_block_8x_M5_bolts_{side}", union(fb), COL["bolt"], "gantry", "steel")
            add(f"Y_nut_drive_4x_M5_bolts_{side}", union(db), COL["bolt"], "gantry", "steel")

    # -------------------------------------------------------------- 5. X AXIS & X CARRIAGE
    XB_FRONT = GF - 30.0           # 561.5
    X_SPACER_T = 15.0
    XC_BACK = XB_FRONT - X_SPACER_T  # 546.5
    XH_T, XV_T, ZT = 6.0, 6.0, 10.0  # v6.1: own 100x75x6 angle faces (6 mm) replace 100x10 horizontal bars; owned 75x6 vertical bars
    XH_FRONT = XC_BACK - XH_T
    XC_FRONT = XH_FRONT - XV_T       # front mounting plane for the Z axis
    XS_Y = GF - 25.0                 # 566.5

    for nm, zc in XRAIL_Z.items():
        add(f"X_HGR20_rail_{nm}_1000mm", x_rail_meshes[nm], COL["rail"], "gantry", "bearing_steel")
        add(f"X_HGR20_rail_{nm}_M5x18_bolts", x_rail_bolts[nm], COL["bolt"], "gantry", "steel")
        for i, xc in enumerate((P["XHOME"] - P["XB_DX"], P["XHOME"] + P["XB_DX"])):
            tag = "left" if i == 0 else "right"
            blk = block_mesh(20, "x", zc, GF, xc, "-y")
            add(f"X_HGH20CA_block_{nm}_{tag}", blk, COL["block"], "xcar", "bearing_steel")
            # v6.1: four 15 mm sleeves per block cut from bought 19x2.0 tube (OD 19.05, ID 15.05), one per M5 bolt.
            # Keeps the 15 mm stand-off: X ballscrew projects 2.85 mm and the X nut housing 15 mm in front of the block faces.
            sl = [sleeve_axis("y", xc + sx, zc + sz, XC_BACK, XB_FRONT)
                  for sx in (-18.0, 18.0) for sz in (-16.0, 16.0)]
            add(f"X_carriage_spacer_sleeves_{nm}_{tag}_4x_19x2_tube", union(sl), COL["sleeve"], "xcar", "steel")

    # X SFU1605 ballscrew & centred nut housing (housing X=485..525, flange X=525..535 -> clears left block nipple at 482.75!)
    tip_fixed = 1026.0
    x_nut_c = P["XHOME"] + 4.0     # 514.0 -> housing 485..525, flange 525..535
    s_nut = tip_fixed - x_nut_c
    bs = ballscrew("x", XS_Y, GCZ, tip_fixed, True, P["SCREW_LEN"], s_nut, "", "gantry", COL, base_dir="-y")
    add("X_SFU1605_ballscrew_1000mm", bs["shaft"], COL["screw"], "gantry", "steel")
    rot_xnut = trimesh.transformations.rotation_matrix(-math.pi / 2.0, [0, 1, 0], [P["XHOME"], XS_Y, GCZ])
    bs["nut"].apply_transform(rot_xnut)
    add("X_SFU1605_ballnut", bs["nut"], COL["nut"], "xcar", "steel")
    nh = nut_housing("x", XS_Y, GCZ, x_nut_c - 29.0, False, "-y", 20.0)
    nh.apply_transform(rot_xnut)
    add("X_SFU16_nut_housing", nh, COL["alu"], "xcar", "alu", 2700)
    shoulder = tip_fixed - 39.0   # 987.0
    im = integrated_mount("x", XS_Y, GCZ, shoulder, +1, "+y", 25.0)
    add("X_NEMA23_integrated_BK12_mount", im, COL["black"], "gantry", "steel")
    motor_face = shoulder + 100.0
    body, shaft = nema23("x", XS_Y, GCZ, motor_face, +1)
    add("X_NEMA23_motor_57x112", body, COL["motor"], "gantry", "motor", mass=1.63)
    add("X_NEMA23_shaft", shaft, COL["rail"], "gantry", "steel")
    h1, sp, h2 = plum_coupler("x", XS_Y, GCZ, shoulder + 38.0, shoulder + 78.0)
    add("X_coupler_hub_motor", h1, COL["coupler"], "gantry", "alu", 2700)
    add("X_coupler_spider", sp, COL["spider"], "gantry", "pu", 1200)
    add("X_coupler_hub_screw", h2, COL["coupler"], "gantry", "alu", 2700)
    tip_float = tip_fixed - P["SCREW_LEN"]   # 26.0
    bf = bf_block_topmount("x", XS_Y, GCZ, tip_float - 20.0, "+y", 20.0, 25.0)
    add("X_BF12_floating_support", bf, COL["black"], "gantry", "steel")

    # X BF12 & BK12 M6 mounting bolts into the internal 6 mm steel backing plates!
    x_brg_bolts = []
    for sz in (-23.0, 23.0):
        x_brg_bolts.append(socket_screw("y", 16.0, GCZ + sz, GF - 32.5, +1, 6.0, 40.0))
        x_brg_bolts.append(socket_screw("y", 999.5, GCZ + sz, GF - 30.0, +1, 6.0, 38.0))
    add("X_BF12_BK12_4x_M6_bolts", union(x_brg_bolts), COL["bolt"], "gantry", "steel")

    # -------------------------------------------------------------- 6. Z AXIS + COMPLETE X-CARRIAGE PLATE
    ZS_Y = XC_FRONT - 25.0           # 505.5
    Z_NUT_PACK = 0.0                 # ZERO packing needed: owned 75x15 + 75x6 = 21.0 mm exact backing stack!
    ZS_BACK = ZS_Y - 20.0            # 485.5
    ZS_FRONT = ZS_BACK - ZT          # 475.5
    Z_BAR_T = 21.0                   # 15 mm (owned 75x15) + 6 mm (owned 75x6)
    Z_RAIL_BASE = XC_FRONT - 30.0    # 504.5 (HGR20 + HGH20CA = 30 mm)
    ZRAIL_X = {"left": P["XHOME"] - 74.0, "right": P["XHOME"] + 74.0}   # 436, 584 (148 mm spacing, directly over X blocks!)
    dz_g = GZ0 - 88.0                # -2.0 (Option A) or 2.0 (Options B & C)
    ZB_Z = (148.75 + dz_g, 243.25 + dz_g) # 94.5 mm c/c (146.75, 241.25 for Opt A) -> lower block on angle at full plunge
    ZR0, ZR1 = 104.5 + dz_g, 404.5 + dz_g # 300 mm rails -> lowered 100 mm to Z = 2.5..302.5 (Opt A)
    ZBAR_X = {"left": (404.5, 479.5), "right": (540.5, 615.5)}        # 75 mm wide owned bars — ZERO ripping, ZERO notching!
    ZS_X = (404.5, 615.5)            # 211 mm wide Z slide (fits inside 230 mm X carriage, clears flipped corner M10 heads!)

    # Two 100x10 horizontal steel flat bars, tied by three owned 75x6 vertical steel members on the front.
    x0_c, x1_c = P["XHOME"] - 115.0, P["XHOME"] + 115.0   # 395..625
    d = dz_g
    xc_lower = (53.0 + d, 153.0 + d)       # 100 mm wide (from bought 100x10)
    xc_upper = (155.0 + d, 255.0 + d)      # 100 mm wide (from bought 100x10)
    zside = (53.0 + d, 308.0 + d)         # 255 mm long (owned 75x6, Z 51..306 Opt A) to fully back 300 mm Z rail (top 302.5); lower extension Z 2..51
    XV_BOUNDS = {"left": (395.0, 470.0), "center": (472.5, 547.5), "right": (550.0, 625.0)}
    hcuts, vcuts = [], {"left": [], "center": [], "right": []}
    xc_xblock_bolts = []

    def through_y(x, z, y0, y1, radius, sections=16):
        return cyl("y", x, z, y0 - 1.0, y1 + 1.0, radius, sections)

    def front_counterbore(cuts, x, z, face, depth, radius):
        cuts.append(cyl("y", x, z, face - 0.5, face + depth, radius, 18))

    def layer_at(x):
        for nm, (xa, xb) in XV_BOUNDS.items():
            if xa < x < xb:
                return nm
        return None

    # 16x M5 -> X blocks and 15 mm spacers. Low-head screws are recessed only
    # where another part covers the front face.
    for zc in XRAIL_Z.values():
        for xc in (P["XHOME"] - P["XB_DX"], P["XHOME"] + P["XB_DX"]):
            for sx in (-18.0, 18.0):
                for sz in (-16.0, 16.0):
                    hx, hz = xc + sx, zc + sz
                    hcuts.append(through_y(hx, hz, XH_FRONT, XC_BACK, 2.75))
                    layer = layer_at(hx)
                    if layer:
                        vcuts[layer].append(through_y(hx, hz, XC_FRONT, XH_FRONT, 2.75))
                        front_counterbore(vcuts[layer], hx, hz, XC_FRONT, 3.5, 4.6)
                        seat = XC_FRONT + 3.5
                        # Design engagement 8 mm into HGH20 block; select standard length below.
                        length = seat and (XB_FRONT + 8.0 - seat)
                        length = float(math.floor(length / 5.0) * 5.0) if length % 5.0 else float(length)
                        xc_xblock_bolts.append(socket_screw("y", hx, hz, seat, +1, 5.0, length, head_h=3.5))
                    else:
                        length = XB_FRONT + 8.0 - XH_FRONT
                        length = float(math.floor(length / 5.0) * 5.0)
                        xc_xblock_bolts.append(socket_screw("y", hx, hz, XH_FRONT, +1, 5.0, length))

    # X nut housing rotated -90 degrees: bolt rows at GCZ-17 and GCZ+7.
    x_nh_bolts = []
    X_NUT_HOLES = [(P["XHOME"] + sx, GCZ + sz) for sx in (-20.0, 20.0) for sz in (-17.0, 7.0)]
    for hx, hz in X_NUT_HOLES:
        hcuts.append(through_y(hx, hz, XH_FRONT, XC_BACK, 2.75))
        vcuts["center"].append(through_y(hx, hz, XC_FRONT, XH_FRONT, 2.75))
        front_counterbore(vcuts["center"], hx, hz, XC_FRONT, 3.5, 4.6)
        seat = XC_FRONT + 3.5
        length = float(round((XC_BACK + 7.5 - seat) / 1.0))   # 7.5 mm into the housing (v6.1: M5x16)
        x_nh_bolts.append(socket_screw("y", hx, hz, seat, +1, 5.0, length, head_h=3.5))

    # Z blocks no longer bolt to the carriage: they ride with the Z slide (variant B) and bolt to the angle back legs.
    # The former 16 M4 holes and head pockets in the carriage verticals / horizontal bars are therefore omitted.

    # 4x M6 through-bolts + nuts -> Z BF12 (Z=106) and Z BK12 (Z=373.5)
    z_brg_bolts = []
    for bz, step_h in ((106.0 + d, 32.5), (373.5 + d, 30.0)):
        for sx in (-23.0, 23.0):
            bx = P["XHOME"] + sx
            layers = XH_T if bz < 260.0 else 0.0
            if layers:
                hcuts.append(through_y(bx, bz, XH_FRONT, XC_BACK, 3.25))
            else:
                # The central spine extends above the horizontal bars; fill nothing.
                pass
            vcuts["center"].append(through_y(bx, bz, XC_FRONT, XH_FRONT, 3.25))
            rear = XH_FRONT + layers
            z_brg_bolts.append(socket_screw("y", bx, bz, XC_FRONT - step_h, +1, 6.0,
                                            step_h + XV_T + layers + 8.0))
            z_brg_bolts.append(washer_axis("y", bx, bz, rear, rear + 1.6, 6.0))
            z_brg_bolts.append(nyloc_axis("y", bx, bz, rear + 1.6, rear + 7.6, 6.0))

    # Additional M5 low-head through-bolts tying the 75x6 vertical members to both 100x10 horizontal bars.
    tie_bolts = []
    tie_holes = []
    # Side tie bolts clear of Z rails (426..446 / 574..594) and X-block bolts (418, 454 / 566, 602): X = 410 / 610.
    for nm, hx in (("left", 410.0), ("right", 610.0)):
        for hz in (138.0 + d, 216.0 + d):
            tie_holes.append((nm, hx, hz))
    for sx in (-20.0, 20.0):
        for hz in (180.0 + d, 234.0 + d):   # v6.1: upper centre ties lowered 4 mm so the rear nut + washer clear the angle root fillet (r1 = 10)
            tie_holes.append(("center", P["XHOME"] + sx, hz))
    for nm, hx, hz in tie_holes:
        hcuts.append(through_y(hx, hz, XH_FRONT, XC_BACK, 2.75))
        vcuts[nm].append(through_y(hx, hz, XC_FRONT, XH_FRONT, 2.75))
        front_counterbore(vcuts[nm], hx, hz, XC_FRONT, 3.5, 4.6)
        seat = XC_FRONT + 3.5
        length = float(math.ceil((XC_BACK + 7.5 - seat) / 5.0) * 5.0)
        tie_bolts += [
            socket_screw("y", hx, hz, seat, +1, 5.0, length, head_d=8.5, head_h=3.5),
            washer_axis("y", hx, hz, XC_BACK, XC_BACK + 1.0, 5.0),
            nyloc_axis("y", hx, hz, XC_BACK + 1.0, XC_BACK + 6.0, 5.0),
        ]

    # Z HGR20 rails (300 mm, 5 holes/rail) bolt onto front of 75x6 verticals (M5 tapped, 4.2 mm pilot).
    # Holes shifted 4 mm down (28.5, 88.5, 148.5, 208.5, 268.5 Opt A) so Z=148.5 misses the 151..153 gap between horizontal angles.
    _zr_lo, _zr_hi = ZR0 - 100.0, ZR1 - 100.0
    _r = RAIL[20]
    _n = int(math.floor(((_zr_hi - _zr_lo) - 2 * _r["end"]) / _r["pitch"])) + 1
    _st = _zr_lo + ((_zr_hi - _zr_lo) - (_n - 1) * _r["pitch"]) / 2
    Z_RAIL_HOLES = [_st + i * _r["pitch"] - 4.0 for i in range(_n)]
    for nm, xr in ZRAIL_X.items():
        for hz in Z_RAIL_HOLES:
            vcuts[nm].append(through_y(xr, hz, XC_FRONT, XH_FRONT, 2.1, 14))
            hcuts.append(cyl("y", xr, hz, XH_FRONT - 0.5, XH_FRONT + 3.0, 2.1, 14))

    # v6.1 Layout A: two own 100x75x6 angles, 230 mm long. 100 mm faces at the old bar positions (Z 51..151, 153..253),
    # back face at XC_BACK (546.5). 75 mm return legs point back toward the gantry (to Y 615.5): lower angle leg at
    # Z 51..57 (below the beam, Z 86), upper angle leg at Z 247..253 (above the beam, Z 186). Root fillet r1 = 10.
    ANG_RET = 75.0
    for nm, (za, zb), upper in (("lower_100", xc_lower, False), ("upper_100", xc_upper, True)):
        if not upper:
            bar = angle_along_x(XH_FRONT, za, +1.0, +1.0, ANG_RET, zb - za, XH_T, 10.0, x0_c, x1_c)
        else:
            bar = angle_along_x(XH_FRONT, zb, +1.0, -1.0, ANG_RET, zb - za, XH_T, 10.0, x0_c, x1_c)
        add(f"X_carriage_horizontal_{nm.replace('_100', '')}_100x75x6_angle", diff(bar, hcuts), COL["plate_steel"], "xcar", "steel")
    for nm in ("left", "right"):
        xa, xb = XV_BOUNDS[nm]
        bar = box(xa, xb, XC_FRONT, XH_FRONT, *zside)
        add(f"X_carriage_vertical_{nm}_75x{XV_T:g}_steel", diff(bar, vcuts[nm]), COL["steel"], "xcar", "steel")
        # Lower extension (Z 2..51 for option A) as a separate bolted piece, 6 mm narrower at the outer edge:
        # the outer bottom corner would otherwise touch the front/rear hold-down M10 bolt heads at the X travel ends.
        exa, exb = (xa + 6.0, xb) if nm == "left" else (xa, xb - 6.0)
        ext = box(exa, exb, XC_FRONT, XH_FRONT, 4.0 + d, zside[0])
        ext_cuts = [c for c in vcuts[nm]]
        ext = diff(ext, ext_cuts) if ext_cuts else ext
        add(f"X_carriage_vertical_{nm}_75x6_lower_extension", ext, COL["steel"], "xcar", "steel")
    xa, xb = XV_BOUNDS["center"]
    spine = box(xa, xb, XC_FRONT, XH_FRONT, xc_lower[0], 460.0 + d)
    add(f"X_carriage_vertical_center_75x{XV_T:g}_steel", diff(spine, vcuts["center"]), COL["steel"], "xcar", "steel")
    add("X_carriage_plate_16x_M5_bolts", union(xc_xblock_bolts), COL["bolt"], "xcar", "steel")
    add("X_nut_housing_4x_M5_bolts", union(x_nh_bolts), COL["bolt"], "xcar", "steel")
    add("Z_BF12_BK12_4x_M6_bolts", union(z_brg_bolts), COL["bolt"], "xcar", "steel")
    add("X_carriage_tie_8x_M5_bolts", union(tie_bolts), COL["bolt"], "xcar", "steel")

    # -------------------------------------------------------------- Z SLIDE B: two vertical 100x75x6 angles carried by the Z blocks
    # Z rails (250 mm, 120 mm apart) fixed on the front of the X-carriage verticals, lowered 100 mm (Z 2.5..252.5 for option A).
    # The 4 HGH15 blocks are flipped so their mounting faces point forward, and they ride with the slide.
    # Two own 100x75x6 angles, 250 mm long: 75 mm back legs bolted onto the block faces, running outward;
    # 100 mm legs point forward, one on each side of the router (65 mm apart). Front strap clamps the router;
    # lower tie behind the router; upper tie = bridge for the Z nut housing. All bolted.
    ANG_YB = XC_FRONT - 30.0                  # 504.5 = HGH20CA block mounting face (6 mm further forward than HGH15)
    ANG_YF = ANG_YB - 6.0                    # 498.5 = front face of the back legs
    ANG_Z0, ANG_Z1 = 102.0 + d, 302.0 + d    # 200 mm (Z 100..300 Opt A); bottom at Z = 0 at 100 mm plunge
    FWD_LEN = 100.0                          # full 100 mm forward legs, no trimming
    TOE_Y = ANG_YB - FWD_LEN                 # 406.5; strap ears span the 1.5 mm gap to the front strap at Y = 405
    ZR_LO, ZR_HI = ZR0 - 100.0, ZR1 - 100.0
    RAIL_HOLE_SHIFT = -4.0                   # rail holes 4 mm lower than the centred pattern: clears the X-block M5 bolts and block end seals
    SIDE_IN = {"left": 477.5, "right": 542.5}
    SIDE_OUT = {"left": 471.5, "right": 548.5}

    def mirror_y(mesh, yc):
        m = mesh.copy()
        V = m.vertices.copy()
        V[:, 1] = 2.0 * yc - V[:, 1]
        m.vertices = V
        m.invert()
        return m

    def z_angle(xc, side):
        pts = angle_profile_2d(FWD_LEN, 75.0, 6.0, 10.0, n_arc=12)
        bx = -side
        pts2 = [(xc + bx * b, ANG_YB - a) for a, b in pts]
        return extrude_poly(pts2, ANG_Z0, ANG_Z1, "xy")

    # rails on the carriage, blocks flipped onto the slide (v6.2: HGR20 300 mm + HGH20CA)
    z_rail_bolts = []
    z_rail_holes = {}
    for nm, xr in ZRAIL_X.items():
        for j, zc in enumerate(ZB_Z):
            blk = mirror_y(block_mesh(20, "z", xr, Z_RAIL_BASE, zc, "+y"), Z_RAIL_BASE + 15.0)
            add(f"Z_HGH20CA_block_{nm}_{'lower' if j == 0 else 'upper'}", blk, COL["block"], "zslide", "bearing_steel")
        m, b, hp = rail_mesh(20, "z", xr, XC_FRONT, ZR_LO, ZR_HI, "-y", shank_len=15.0, hole_shift=RAIL_HOLE_SHIFT)
        z_rail_holes[nm] = hp
        add(f"Z_HGR20_rail_{nm}_300mm", m, COL["rail"], "xcar", "bearing_steel")
        # M5x15 (or M5x16 w/ washer) from rail counterbore (cb_bottom 9 mm from base -> 6.0 mm full thread in 6 mm vertical, flush rear)
        z_rail_bolts.append(b)
    add("Z_rail_10x_M5x16_bolts", union(z_rail_bolts), COL["bolt"], "xcar", "steel")

    # centred Z SFU1605 ballscrew (300 mm) -- unchanged
    zx = P["XHOME"]
    tip_fixed_z = 400.0 + d
    nut_c_z = 280.0 + d
    bs_z = ballscrew("z", zx, ZS_Y, tip_fixed_z, True, P["Z_SCREW_LEN"], tip_fixed_z - nut_c_z, "", "xcar", COL, base_dir="-y")
    add("Z_SFU1605_ballscrew_300mm", bs_z["shaft"], COL["screw"], "xcar", "steel")
    add("Z_SFU1605_ballnut", bs_z["nut"], COL["nut"], "zslide", "steel")
    nh_z = nut_housing("z", zx, ZS_Y, nut_c_z - 29.0, False, "-y", 20.0)
    add("Z_SFU16_nut_housing", nh_z, COL["alu"], "zslide", "alu", 2700)
    shoulder_z = tip_fixed_z - 39.0
    im_z = integrated_mount("z", zx, ZS_Y, shoulder_z, +1, "+y", 25.0)
    add("Z_NEMA23_integrated_BK12_mount", im_z, COL["black"], "xcar", "steel")
    motor_face_z = shoulder_z + 100.0
    body_z, shaft_z = nema23("z", zx, ZS_Y, motor_face_z, +1)
    add("Z_NEMA23_motor_57x112", body_z, COL["motor"], "xcar", "motor", mass=1.63)
    add("Z_NEMA23_shaft", shaft_z, COL["rail"], "xcar", "steel")
    h1z, spz, h2z = plum_coupler("z", zx, ZS_Y, shoulder_z + 38.0, shoulder_z + 78.0)
    add("Z_coupler_hub_screw", h1z, COL["coupler"], "xcar", "alu", 2700)
    add("Z_coupler_spider", spz, COL["spider"], "xcar", "pu", 1200)
    add("Z_coupler_hub_motor", h2z, COL["coupler"], "xcar", "alu", 2700)
    bf_z = bf_block_topmount("z", zx, ZS_Y, tip_fixed_z - P["Z_SCREW_LEN"] - 4.0, "+y", 20.0, 25.0)
    add("Z_BF12_floating_support", bf_z, COL["black"], "xcar", "steel")

    # -------------------------------------------------------------- router (v6.2: HGH20CA shifts Z slide 6 mm forward vs v6.1, bit Y = 435.5)
    ZDY = -2.0
    RT_X = P["XHOME"]
    RT_Y = 437.5 + ZDY
    tip = P["BIT_TIP_AT_Z0"]
    bit = union([cyl("z", RT_X, RT_Y, tip, tip + 22.0, 3.0, 24),
                 cyl("z", RT_X, RT_Y, tip + 22.0, tip + 40.0, 3.17, 24)])
    add("router_endmill_6mm", bit, COL["bit"], "zslide", "carbide", 15000)
    add("router_collet_nut_ER11", cyl("z", RT_X, RT_Y, tip + 40.0, tip + 56.0, 9.5, 6), COL["rail"], "zslide", "steel")
    add("router_spindle_nose", cyl("z", RT_X, RT_Y, tip + 56.0, tip + 70.0, 21.0, 40), COL["alu"], "zslide", "alu", 2700)
    rbody = cyl("z", RT_X, RT_Y, tip + 70.0, tip + 215.0, 32.5, 64)
    grooves = [tube("z", RT_X, RT_Y, tip + 150.0 + k * 6.0, tip + 152.0 + k * 6.0, 32.6, 31.6, 64) for k in range(6)]
    add("router_body_65mm_palm_router", diff(rbody, grooves), COL["router"], "zslide", "router", mass=1.8)
    add("router_top_cap", cyl("z", RT_X, RT_Y, tip + 215.0, tip + 230.0, 29.0, 64), COL["router_dark"], "zslide", "plastic", 1200)
    add("router_power_cord_stub", cyl("z", RT_X, RT_Y, tip + 230.0, tip + 262.0, 4.0, 16), COL["router_dark"], "zslide", "plastic", 1200)

    # -------------------------------------------------------------- angles, strap, ties
    STRAP_Z = (158.0 + d, 196.0 + d)   # between the lower-block and upper-block M4 bolt heads
    LOW_TIE_Z = (106.0 + d, 126.0 + d)
    UP_TIE_Z = (248.0 + d, 294.0 + d)
    angles = {"left": z_angle(477.5, +1), "right": z_angle(542.5, -1)}
    angle_cuts = {"left": [], "right": []}

    # 16x M5x14 block bolts through the 75 mm back legs into tapped HGH20CA holes (4 per block; 8 mm thread engagement).
    # With rails at X=436/584, inner bolts sit at X=452/568 (head edge 456.25/563.75 -> 5.25 mm clear of r1=10 root fillet!).
    zblk_bolts = []
    for nm, xr in ZRAIL_X.items():
        for zc in ZB_Z:
            for sx in (-16.0, 16.0):
                for sz in (-18.0, 18.0):
                    hx, hz = xr + sx, zc + sz
                    angle_cuts[nm].append(cyl("y", hx, hz, ANG_YF - 1.0, ANG_YB + 1.0, 2.75, 14))
                    zblk_bolts.append(socket_screw("y", hx, hz, ANG_YF, +1, 5.0, 14.0))
    add("Z_blocks_16x_M5x14_bolts", union(zblk_bolts), COL["bolt"], "zslide", "steel")

    # front strap 75x6 (trimmed to 45 wide) across the toes, with ends bent back 90 deg along the outside of the side legs
    strap = box(465.5, 554.5, 399.0 + ZDY, 405.0 + ZDY, *STRAP_Z)
    ear_l = box(465.5, 471.5, 405.0 + ZDY, 445.0 + ZDY, *STRAP_Z)
    ear_r = box(548.5, 554.5, 405.0 + ZDY, 445.0 + ZDY, *STRAP_Z)
    strap = union([strap, ear_l, ear_r])
    strap_cuts = []
    strap_bolts = []
    for nm, sgn in (("left", +1), ("right", -1)):
        for hz in (STRAP_Z[0] + 11.0, STRAP_Z[1] - 11.0):
            xo = SIDE_OUT[nm]
            strap_cuts.append(cyl("x", 425.0 + ZDY, hz, xo - sgn * 6.0 - sgn * 1.0, xo + sgn * 0.5, 2.75, 14))
            angle_cuts[nm].append(cyl("x", 425.0 + ZDY, hz, xo - sgn * 0.5, xo + sgn * 6.5, 2.1, 14))   # M5 tapped in side leg
            strap_bolts.append(socket_screw("x", 425.0 + ZDY, hz, xo - sgn * 6.0, sgn, 5.0, 12.0))
    strap = diff(strap, strap_cuts)
    add("Z_router_strap_75x6_front_bent_ears", strap, COL["brass"], "zslide", "steel")
    add("Z_router_strap_4x_M5x12_bolts", union(strap_bolts), COL["bolt"], "zslide", "steel")

    # lower tie 75x6 behind the router, between the side legs; 2x M5 from outside through each side leg into tapped ends
    lower = box(477.5, 542.5, 476.0 + ZDY, 482.0 + ZDY, *LOW_TIE_Z)
    lower_cuts, lower_bolts = [], []
    for nm, sgn in (("left", +1), ("right", -1)):
        hz = (LOW_TIE_Z[0] + LOW_TIE_Z[1]) / 2.0
        xo = SIDE_OUT[nm]
        angle_cuts[nm].append(cyl("x", 479.0 + ZDY, hz, xo - sgn * 1.0, xo + sgn * 6.5, 2.75, 14))
        lower_cuts.append(cyl("x", 479.0 + ZDY, hz, SIDE_IN[nm] - sgn * 0.5, SIDE_IN[nm] + sgn * 12.0, 2.1, 14))
        lower_bolts.append(socket_screw("x", 479.0 + ZDY, hz, xo, sgn, 5.0, 16.0, head_h=3.0))
    add("Z_lower_tie_75x6_behind_router", diff(lower, lower_cuts), COL["brass"], "zslide", "steel")
    add("Z_lower_tie_2x_M5x16_bolts", union(lower_bolts), COL["bolt"], "zslide", "steel")

    # upper tie / nut bridge 75x6 between the side-leg inner faces; 2x M5 per side from outside, tapped into the tie ends
    upper = box(477.5, 542.5, 479.5 + ZDY, 485.5 + ZDY, *UP_TIE_Z)
    upper_cuts, upper_bolts = [], []
    for nm, sgn in (("left", +1), ("right", -1)):
        xo = SIDE_OUT[nm]
        for hz in (250.0 + d, 290.0 + d):
            angle_cuts[nm].append(cyl("x", 482.5 + ZDY, hz, xo - sgn * 1.0, xo + sgn * 6.5, 2.75, 14))
            upper_cuts.append(cyl("x", 482.5 + ZDY, hz, SIDE_IN[nm] - sgn * 0.5, SIDE_IN[nm] + sgn * 12.0, 2.1, 14))
            upper_bolts.append(socket_screw("x", 482.5 + ZDY, hz, xo, sgn, 5.0, 16.0))
    # 6 mm packer (owned 75x6 flat bar, 52x46 mm) bridges the 6 mm forward shift from HGH20CA (Y = 483.5..489.5)
    packer = box(484.0, 536.0, 485.5 + ZDY, 485.5 + ZDY + 6.0, *UP_TIE_Z)
    packer_cuts = []
    # Z nut housing: 4x M5x22 low-head through bridge + 6 mm packer into the housing base (Y = 489.5, 13.5 mm thread engagement)
    z_nh_bolts = []
    for sx in (-20.0, 20.0):
        for sz in (8.0, 32.0):
            hx, hz = zx + sx, (nut_c_z - 29.0) + sz
            upper_cuts.append(cyl("y", hx, hz, 479.5 + ZDY - 1.0, 485.5 + ZDY + 1.0, 2.75, 14))
            upper_cuts.append(cyl("y", hx, hz, 479.5 + ZDY - 0.5, 479.5 + ZDY + 3.5, 4.6, 16))
            packer_cuts.append(cyl("y", hx, hz, 485.5 + ZDY - 1.0, 485.5 + ZDY + 7.0, 2.75, 14))
            z_nh_bolts.append(socket_screw("y", hx, hz, 479.5 + ZDY + 3.5, +1, 5.0, 22.0, head_h=3.5))
    add("Z_upper_tie_nut_bridge_75x6", diff(upper, upper_cuts), COL["brass"], "zslide", "steel")
    add("Z_nut_bridge_6mm_packer_75x6", diff(packer, packer_cuts), COL["steel"], "zslide", "steel")
    add("Z_upper_tie_4x_M5x16_bolts", union(upper_bolts), COL["bolt"], "zslide", "steel")
    add("Z_nut_housing_4x_M5_bolts", union(z_nh_bolts), COL["bolt"], "zslide", "steel")

    # -------------------------------------------------------------- v6.2: low, slotted (±15 mm), removable laser bracket
    # One 100 mm piece of own 100x75x6 angle bolted to the lower left Z-angle back leg via 3x M5 at X=424 (accessible
    # with laser fitted -> unbolt 3x M5 to remove laser+bracket as one unit for routing; bit out for lasering).
    # Nominal mid-slot lens bottom at Z=80.0 (home Opt A): at 30 mm focus on Z=0 (dZ=-50 mm), collet nut clears by 15.0 mm.
    lx0, lx1 = 427.5, 467.5
    ly1 = 489.5                       # 3.0 mm clear in front of bracket mounting leg (Y=492.5); ly0=449.5 -> 6.5 mm behind strap ears (443.0)
    ly0 = ly1 - 40.0                  # 449.5
    lz0, lz1 = 92.0 + d, 212.0 + d    # 90..210 (Opt A) -> lens housing Z=80..90 (nominal mid-slot)
    LASER_SIDE_GAP = 12.0             # forward leg at X=409.5..415.5 -> M4 bolt head at X=405.7 clears corner M10 bolts by 2.3 mm at full X-
    lb_x0 = lx0 - LASER_SIDE_GAP - 6.0       # 409.5
    LB_Z = (102.0 + d, 212.0 + d)            # 100..210 (110 mm tall piece of own 100x75x6 angle)
    # profile: outer corner at (lb_x0, ANG_YF); mounting leg along +X (51 mm to X=460.5, stops 1 mm short of angle fillet 461.5)
    br = extrude_poly(
        [(lb_x0 + u, ANG_YF - v) for u, v in angle_profile_2d(51.0, 75.0, 6.0, 10.0, n_arc=16)],
        LB_Z[0], LB_Z[1], "xy")
    lb_bolts, lb_holes = [], []
    # 3x M5 at X=424.0 (clear of laser at X=427.5 and clear of lower Z-block bolts at X=420, Z=128.75/164.75)
    # Counterbored 2 mm so M5x10 sits flush with ANG_YB (504.5) and never touches the HGH20CA block behind.
    LB_BOLTS = [(424.0, 110.0 + d), (424.0, 157.0 + d), (424.0, 198.0 + d)]
    for hx, hz in LB_BOLTS:
        lb_holes.append(cyl("y", hx, hz, ANG_YF - 7.0, ANG_YF + 1.0, 2.75, 14))
        lb_holes.append(cyl("y", hx, hz, ANG_YF - 16.0, ANG_YF - 4.0, 4.6, 16))
        angle_cuts["left"].append(cyl("y", hx, hz, ANG_YF - 0.5, ANG_YB + 0.5, 2.1, 14))   # M5 tapped in back leg
        lb_bolts.append(socket_screw("y", hx, hz, ANG_YF - 4.0, +1, 5.0, 10.0, head_d=8.5, head_h=3.2))
    # Ø10.5 mm access windows over the 4 lower-left Z-block M5 bolts (X=420, 452; Z=128.75, 164.75 Opt A)
    for hx in (ZRAIL_X["left"] - 16.0, ZRAIL_X["left"] + 16.0):
        for hz in (ZB_Z[0] - 18.0, ZB_Z[0] + 18.0):
            lb_holes.append(cyl("y", hx, hz, ANG_YF - 17.0, ANG_YF + 1.0, 5.25, 24))

    # ±15 mm vertical focus slots on the forward leg (2x M4 low-head bolts + washers + 12 mm sleeves)
    side_inner = lb_x0 + 6.0
    laser_side_y = (ly0 + ly1) / 2.0
    laser_side_zs = (146.0 + d, 186.0 + d)    # 144, 184 (Opt A); ±15 mm slots span 129..159 and 169..199 inside 100..210
    SLOT_HALF = 15.0
    laser_sleeves, laser_screws, laser_module_cuts = [], [], []
    for hz in laser_side_zs:
        # 4.5 mm wide pill slot spanning hz - 15 .. hz + 15
        lb_holes.append(box(lb_x0 - 1.0, side_inner + 1.0, laser_side_y - 2.25, laser_side_y + 2.25, hz - SLOT_HALF, hz + SLOT_HALF))
        lb_holes.append(cyl("x", laser_side_y, hz - SLOT_HALF, lb_x0 - 1.0, side_inner + 1.0, 2.25, 16))
        lb_holes.append(cyl("x", laser_side_y, hz + SLOT_HALF, lb_x0 - 1.0, side_inner + 1.0, 2.25, 16))
        laser_sleeves.append(diff(
            cyl("x", laser_side_y, hz, side_inner, lx0, 4.0, 24),
            cyl("x", laser_side_y, hz, side_inner - 1.0, lx0 + 1.0, 2.25, 16)))
        laser_screws.append(washer_axis("x", laser_side_y, hz, lb_x0 - 0.8, lb_x0, 4.0, od=9.0))
        laser_screws.append(socket_screw("x", laser_side_y, hz, lb_x0 - 0.8, +1, 4.0, 25.0, head_d=7.0, head_h=3.0))
        laser_module_cuts.append(cyl("x", laser_side_y, hz, lx0 - 1.0, lx0 + 8.0, 1.65, 16))
    br = diff(br, lb_holes)
    add("laser_bracket_slotted_L_mount_100x75x6_angle", br, COL["plate_steel"], "zslide", "steel")
    add("laser_bracket_3x_M5_bolts", union(lb_bolts), COL["bolt"], "zslide", "steel")
    add("laser_module_2x_12mm_spacer_sleeves", union(laser_sleeves), COL["sleeve"], "zslide", "steel")
    add("laser_module_2x_M4_bolts", union(laser_screws), COL["bolt"], "zslide", "steel")

    fins = [box(lx0 + 6.0, lx1 - 6.0, ly0 + 6.0, ly1 - 6.0, lz0, lz1),
            box(lx0, lx0 + 8.0, ly0 + 6.0, ly1, lz0, lz1),
            box(lx0, lx1, ly1 - 6.0, ly1, lz0, lz1)]
    fins += [box(lx0 + k * 8.5, lx0 + k * 8.5 + 3.0, ly0, ly1, lz0 + 6.0, lz1 - 6.0) for k in range(5)]
    fins += [box(lx1 - 3.0, lx1, ly0 + 6.0, ly1, lz0 + 6.0, lz1 - 6.0)]
    laser_mod = union(fins)
    laser_mod = diff(laser_mod, laser_module_cuts)
    add("laser_module_5W_diode_40x40x120", laser_mod, COL["laser"], "zslide", "alu", 2700, mass=0.35)
    add("laser_focus_lens_housing", cyl("z", (lx0 + lx1) / 2, (ly0 + ly1) / 2, lz0 - 10.0, lz0, 8.0, 24), COL["laser_accent"], "zslide", "alu", 2700)

    for nm, col in (("left", COL["angle"]), ("right", COL["plate_steel"])):
        add(f"Z_slide_angle_{nm}_100x75x6_200mm", diff(angles[nm], angle_cuts[nm]), col, "zslide", "steel")

    # Reference 18 mm workpiece board under frame
    add("REFERENCE_workpiece_18mm_board", box(-150.0, FX + 150.0, -150.0, FY + 150.0, -18.0, 0.0), COL["work"], "reference", "wood", 700)

    ctx = dict(GY0=GY0, GY1=GY1, GZ0=GZ0, GZ1=GZ1, GCZ=GCZ, GF=GF,
               XC_FRONT=XC_FRONT, XC_BACK=XC_BACK, ZS_FRONT=ZS_FRONT, ZS_BACK=ZS_BACK,
               ZS_Y=ZS_Y, RT_Y=RT_Y, ZB_Z=ZB_Z, ZR0=ZR0, ZR1=ZR1, YAX=YAX, YS_Z=YS_Z)
    return dict(PARTS=PARTS, P=P, ctx=ctx)

# Default module-level build (Option A) for drop-in compatibility with existing scripts
_DEF = build_router("A")
PARTS = _DEF["PARTS"]
P = _DEF["P"]
GY0 = _DEF["ctx"]["GY0"]; GY1 = _DEF["ctx"]["GY1"]; GF = _DEF["ctx"]["GF"]
GZ0 = _DEF["ctx"]["GZ0"]; GZ1 = _DEF["ctx"]["GZ1"]; GCZ = _DEF["ctx"]["GCZ"]
XC_FRONT = _DEF["ctx"]["XC_FRONT"]; XC_BACK = _DEF["ctx"]["XC_BACK"]
ZS_FRONT = _DEF["ctx"]["ZS_FRONT"]; ZS_BACK = _DEF["ctx"]["ZS_BACK"]
ZS_Y = _DEF["ctx"]["ZS_Y"]; RT_Y = _DEF["ctx"]["RT_Y"]
ZB_Z = _DEF["ctx"]["ZB_Z"]; ZR0 = _DEF["ctx"]["ZR0"]; ZR1 = _DEF["ctx"]["ZR1"]

if __name__ == "__main__":
    opt = sys.argv[1] if len(sys.argv) > 1 else "A"
    res = _DEF if opt == "A" else build_router(opt)
    print(f"v6.3 Option {opt} built: {len(res['PARTS'])} parts | GZ=[{res['ctx']['GZ0']}, {res['ctx']['GZ1']}] | YS_Z={res['ctx']['YS_Z']}")
