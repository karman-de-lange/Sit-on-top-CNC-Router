"""Open-bottom sit-on-top CNC router — v4 Audited Bolted Rebuild (1:1 mm).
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

def sleeve_axis(axis, c1, c2, a0, a1, ro=8.55, ri=5.35):
    a0, a1 = min(a0, a1), max(a0, a1)
    return diff(cyl(axis, c1, c2, a0, a1, ro, 28), [cyl(axis, c1, c2, a0 - 1, a1 + 1, ri, 20)])

def rail_mesh(size, axis, c_lat, base, a0, a1, normal="+z", shank_len=None):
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
    hole_pos = [start + i * r["pitch"] for i in range(n)]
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
    chan = box(-rw / 2 - 0.6, rw / 2 + 0.6, c_along - L / 2 - 1, c_along + L / 2 + 1, zl, zh)
    body = diff(body, chan)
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
    m = union([body] + extras)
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
    foot_t = 8.0 if gantry_option == "A" else 10.0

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
        ZRAIL_LEN=250.0,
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

    # Internal 25x6x1020 mm tapped mild steel backing strips inside Y tubes (Z=41..47, 8 mm above 16x3 sleeves!)
    for side in ("left", "right"):
        xc = YRAIL_C[side]
        strip = box(xc - 12.5, xc + 12.5, 50.0, FY - 50.0, 41.0, 47.0)
        strip = diff(strip, [cyl("z", xc, hp, 40.0, 48.0, 2.1, 14) for hp in y_rail_hp])
        add(f"Y_rail_internal_backing_strip_{side}_25x6_steel", strip, COL["backing"], "frame", "steel")

    # Bolted corner brackets (4 corners, exact corner_geom.py)
    CORNERS = [("front_left", False, False), ("front_right", True, False),
               ("rear_left", False, True), ("rear_right", True, True)]
    for nm, mx, my in CORNERS:
        tag = f"corner_{nm}"
        add(f"{tag}_P1_inside_cleat_100x75x6_angle_48mm", place_corner(CG.p1_cleat(), mx, my), COL["corner_p1"])
        add(f"{tag}_P3_X_tube_outer_cheek_8x50x74", place_corner(CG.p3_cheek(), mx, my), COL["corner_p3"])
        for v in (104, 132):
            add(f"{tag}_sleeve_17.1x3.2_Y_tube_v{v}", place_corner(CG.sleeve_y(v), mx, my), COL["sleeve"])
            f = CG.fasteners_y(v)
            add(f"{tag}_M10x85_hex_bolt_Y_tube_v{v}", place_corner(f["bolt"], mx, my), COL["bolt"])
            add(f"{tag}_DIN7349_washer_outer_Y_tube_v{v}", place_corner(f["washer_out"], mx, my), COL["washer"])
            add(f"{tag}_DIN7349_washer_inner_Y_tube_v{v}", place_corner(f["washer_in"], mx, my), COL["washer"])
            add(f"{tag}_M10_nyloc_nut_Y_tube_v{v}", place_corner(f["nut"], mx, my), COL["nyloc"])
        for u in (76, 108):
            add(f"{tag}_sleeve_17.1x3.2_X_tube_u{u}", place_corner(CG.sleeve_x(u), mx, my), COL["sleeve"])
            f = CG.fasteners_x(u)
            add(f"{tag}_M10x90_hex_bolt_X_tube_u{u}", place_corner(f["bolt"], mx, my), COL["bolt"])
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
            hd_fast.append(washer_axis("x", v, 25.0, -8.0, -6.0, 10.0, od=20.0))
            hd_fast.append(hex_bolt("x", v, 25.0, -8.0, +1, 10.0, 78.0))
            hd_slv.append(sleeve_axis("x", v, 25.0, 3.0, 47.0))
            hd_fast.append(washer_axis("x", v, 25.0, 50.0, 52.0, 10.0, od=20.0))
            hd_fast.append(nyloc_axis("x", v, 25.0, 52.0, 62.0, 10.0))
        add(f"hold_down_sleeves_left_{end}_17.1x3.2", union(hd_slv), COL["sleeve"])
        add(f"hold_down_sleeves_right_{end}_17.1x3.2", mirror_x(union(hd_slv)), COL["sleeve"])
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
        add(f"X_{tag}_internal_backing_plate_60x6_steel", bp, COL["backing"], "gantry", "steel")

    # -------------------------------------------------------------- 4. GANTRY UPRIGHTS (OPTIONS A, B, C)
    yf_foot, yr_foot = P["YHOME"] - 135.0, P["YHOME"] + 135.0   # 395..665
    yb_front_c = P["YHOME"] - P["YB_SPAN"] / 2.0                # 443.5
    yb_rear_c = P["YHOME"] + P["YB_SPAN"] / 2.0                 # 616.5
    nh_holes_l = [(YAX["left"] + sx, P["YHOME"] - 29.0 + sy) for sx in (-20.0, 20.0) for sy in (8.0, 32.0)]

    # Y nut drive spacer (same for all 3 options: spans Z=51.0..80.0, 29 mm tall)
    for side in ("left", "right"):
        xa = YAX[side]
        hls = [(xa + sx, P["YHOME"] - 29.0 + sy) for sx in (-20.0, 20.0) for sy in (8.0, 32.0)]
        # Two pieces of owned 75x15 flat: lower 15 mm, upper milled to 14 mm = 29 mm.
        for layer, za, zb in (("lower_15mm", YS_Z + 20.0, YS_Z + 35.0), ("upper_14mm", YS_Z + 35.0, 80.0)):
            dp = box(xa - 26.0, xa + 26.0, P["YHOME"] - 29.0, P["YHOME"] + 11.0, za, zb)
            dp = diff(dp, [cyl("z", xx, yy, 50.0, 81.0, 2.75, 16) for xx, yy in hls])
            add(f"Y_nut_drive_spacer_{side}_{layer}_steel", dp, COL["plate_steel"], "gantry", "steel")

    def add_tie_rods(x_outer_face_l, x_outer_face_r):
        """4x full-length M10 Class 8.8 threaded rods through hollow 100x50x2 beam + washers + nylocs outside uprights."""
        rod_ys = (GY0 + 17.0, GY1 - 11.0)     # 608.5, 630.5 (22 mm c/c -> 2 mm gap between 20 mm OD washers, 4 mm clear of strips/wall)
        rod_zs = (GZ0 + 26.0, GZ1 - 26.0)     # 114, 162 (Option A) or 116, 164 (Option C)
        rods, hw = [], []
        for yy in rod_ys:
            for zz in rod_zs:
                rods.append(cyl("x", yy, zz, x_outer_face_l - 15.0, x_outer_face_r + 15.0, 5.0, 20))
                hw.append(washer_axis("x", yy, zz, x_outer_face_l - 3.0, x_outer_face_l, 10.0, od=20.0))
                hw.append(nyloc_axis("x", yy, zz, x_outer_face_l - 13.0, x_outer_face_l - 3.0, 10.0, flip=True))
                hw.append(washer_axis("x", yy, zz, x_outer_face_r, x_outer_face_r + 3.0, 10.0, od=20.0))
                hw.append(nyloc_axis("x", yy, zz, x_outer_face_r + 3.0, x_outer_face_r + 13.0, 10.0, flip=False))
        add("gantry_4x_M10_full_length_tie_rods", union(rods), COL["rod"], "gantry", "steel")
        add("gantry_tie_rod_washers_and_nylocs", union(hw), COL["nyloc"], "gantry", "steel")
        return [(yy, zz) for yy in rod_ys for zz in rod_zs]

    if gantry_option == "A":
        # OPTION A: Monolithic 100x100x8 SAISC equal angle uprights (real r1=12 mm root fillet, relieved at beam seat)
        # + 4x M10 tie rods + rear shear stop cleat + bolted 100x75x6 Y-nut outrigger.
        rod_pts = add_tie_rods(-8.0, FX + 8.0)
        outrig_y0, outrig_y1 = 493.0, 545.0   # 52 mm long -> clears right X BK12 neck (Y=548.5) by 3.5 mm!
        outrig_bolts_yz = [(506.0, 108.0), (506.0, 138.0), (532.0, 108.0), (532.0, 138.0)]
        stop_bolts_xy = [(58.0, 654.0), (80.0, 654.0)]

        for side in ("left", "right"):
            is_l = (side == "left")
            # Build left canonical angle then mirror if right
            ang = angle_along_y(-8.0, 80.0, +1.0, +1.0, 100.0, 100.0, 8.0, 12.0, yf_foot, yr_foot)
            cuts = []
            # 1) Trim front horizontal leg to X=52 (Y=395..590) for full X-carriage travel (682 mm)
            cuts.append(box(52.0, 95.0, yf_foot - 1.0, GY0, 79.0, 90.0))
            # 1b) Local root-fillet relief in beam + lower X-rail seat zone (Y=572..643) so beam & rail sit dead square
            cuts.append(box(0.0, 13.0, GF - 20.0, GY1 + 1.5, 88.0, 101.0))
            # 1c) Spot-face front outer Y-block bolt seats (X=9) clear of the 12 mm root fillet
            for sy in (-18.0, 18.0):
                cuts.append(cyl("z", YRAIL_C["left"] - 16.0, yb_front_c + sy, 88.0, 101.0, 5.2, 18))
            # 2) All 8 Y-block M5 through-holes drilled cleanly through Z=80..88 (rear 4 counterbored flush Z=83.5..88)
            for yc in (yb_front_c, yb_rear_c):
                for sx in (-16.0, 16.0):
                    for sy in (-18.0, 18.0):
                        cuts.append(cyl("z", YRAIL_C["left"] + sx, yc + sy, 79.0, 89.0, 2.75, 16))
                        if yc == yb_rear_c:
                            cuts.append(cyl("z", YRAIL_C["left"] + sx, yc + sy, 83.5, 89.0, 4.7, 18))
            # 3) 4x M10 tie-rod clearance holes in vertical leg
            for yy, zz in rod_pts:
                cuts.append(cyl("x", yy, zz, -9.0, 1.0, 5.25, 24))
            # 4) 4x M8 outrigger mounting holes in vertical leg
            for yy, zz in outrig_bolts_yz:
                cuts.append(cyl("x", yy, zz, -9.0, 1.0, 4.25, 20))
            # 5) 2x M8 rear shear-stop holes in horizontal leg (Y=654, clear of rear Y block bolts at 634.5)
            for xx, yy in stop_bolts_xy:
                cuts.append(cyl("z", xx, yy, 79.0, 89.0, 4.25, 20))
            # 6) Right-side X BK12 coupler neck cutout window (Y=546.5..593.5, Z=106..170)
            if not is_l:
                cuts.append(box(-9.0, 1.0, GF - 45.0, GF + 2.0, GCZ - 32.0, GCZ + 32.0))
            ang = diff(ang, cuts)
            if not is_l:
                ang = mirror_x(ang)
            add(f"gantry_monolithic_upright_{side}_100x100x8_angle", ang, COL["angle"], "gantry", "steel")

            # Y-block M5 bolts (front: M5x14 from Z=88; rear: M5x10 low-head counterbored from Z=83.5 -> both 6 mm into block!)
            fb = []
            for yc in (yb_front_c, yb_rear_c):
                for sx in (-16.0, 16.0):
                    for sy in (-18.0, 18.0):
                        if yc == yb_front_c:
                            fb.append(socket_screw("z", YRAIL_C[side] + sx, yc + sy, 88.0, -1, 5.0, 14.0))
                        else:
                            fb.append(socket_screw("z", YRAIL_C[side] + sx, yc + sy, 83.5, -1, 5.0, 9.5, head_d=8.5, head_h=4.0))
            add(f"gantry_Y_block_8x_M5_bolts_{side}", union(fb), COL["bolt"], "gantry", "steel")

            # Bolted Y-nut outrigger (100x75x6 angle, r1=10 mm, horiz leg X=-80..-8 Z=80..86, vert leg X=-14..-8 Z=80..155)
            out = angle_along_y(-8.0, 80.0, -1.0, +1.0, 72.0, 75.0, 6.0, 10.0, outrig_y0, outrig_y1)
            ocuts = [cyl("x", yy, zz, -15.0, -7.0, 4.25, 20) for yy, zz in outrig_bolts_yz]
            ocuts += [cyl("z", xx, yy, 79.0, 87.0, 2.75, 16) for xx, yy in nh_holes_l]
            out = diff(out, ocuts)
            # Outrigger -> upright 4x M8x25 SHCS + washers + nylocs inside (X=0..10, open in front of beam!)
            ob = []
            for yy, zz in outrig_bolts_yz:
                ob.append(socket_screw("x", yy, zz, -14.0, +1, 8.0, 26.0))
                ob.append(washer_axis("x", yy, zz, 0.0, 1.6, 8.0))
                ob.append(nyloc_axis("x", yy, zz, 1.6, 9.6, 8.0))
            # Outrigger -> spacer -> Y DSG16H nut housing: 4x M5x42 SHCS from Z=86 down to Z=44 (7 mm into DSG16H)
            db = [socket_screw("z", xx, yy, 86.0, -1, 5.0, 42.0) for xx, yy in nh_holes_l]
            # Rear shear stop cleat (40x23.5x6 block from 75x6 flat or angle, positively locates beam in Y)
            st_blk = box(16.0, 88.0, GY1, GY1 + 22.0, 88.0, 96.0)
            st_blk = diff(st_blk, [cyl("z", xx, yy, 87.0, 97.0, 4.25, 20) for xx, yy in stop_bolts_xy])
            st_bolts = []
            for xx, yy in stop_bolts_xy:
                st_bolts.append(socket_screw("z", xx, yy, 96.0, -1, 8.0, 26.0))
                st_bolts.append(washer_axis("z", xx, yy, 78.4, 80.0, 8.0))
                st_bolts.append(nyloc_axis("z", xx, yy, 70.4, 78.4, 8.0, flip=True))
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
            add(f"gantry_rear_shear_stop_M8_bolts_{side}", union(st_bolts), COL["bolt"], "gantry", "steel")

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
            scuts = [cyl("x", yy, zz, -11.0, 1.0, 5.25, 24) for yy, zz in rod_pts]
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
    XH_T, XV_T, ZT = 8.0, 8.0, 10.0   # horizontal carriage bars, vertical ties, Z-slide bars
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
            # Solid 75 x 38 x 15 mm steel spacer from owned 75x15 flat (40 mm tall -> leaves 40 mm clear gap between upper & lower spacers for Z-block M4 bolts!)
            sb = box(xc - 37.5, xc + 37.5, XC_BACK, XB_FRONT, zc - 19.0, zc + 19.0)
            sh = [cyl("y", xc + sx, zc + sz, XC_BACK - 1, XB_FRONT + 1, 2.75, 14)
                  for sx in (-18.0, 18.0) for sz in (-16.0, 16.0)]
            sb = diff(sb, sh)
            add(f"X_carriage_solid_spacer_{nm}_{tag}_75x15_steel", sb, COL["plate_steel"], "xcar", "steel")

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
    ZS_Y = XC_FRONT - 25.0           # 511.5
    Z_NUT_PACK = 4.0                 # packing between Z slide and Z nut for 25 mm backing bars
    ZS_BACK = ZS_Y - 20.0 - Z_NUT_PACK
    ZS_FRONT = ZS_BACK - ZT
    Z_BAR_T = 25.0
    Z_RAIL_BASE = ZS_BACK + Z_BAR_T  # 512.5
    ZRAIL_X = {"left": P["XHOME"] - 55.0, "right": P["XHOME"] + 55.0}   # 455, 565
    dz_g = GZ0 - 88.0                # 0.0 (Option A) or 2.0 (Options B & C)
    ZB_Z = (138.0 + dz_g, 216.0 + dz_g)   # 78 mm c/c -> 100.0 mm Z travel & all 16 M4 bolts clear of 38 mm X spacers!
    ZR0, ZR1 = 104.5 + dz_g, 354.5 + dz_g  # 250 mm rails -> 100.0 mm exact Z travel!
    ZS_X = (P["XHOME"] - 72.5, P["XHOME"] + 72.5)   # 437.5..582.5

    # Two horizontal steel flat bars, tied by three vertical steel members on the front.
    x0_c, x1_c = P["XHOME"] - 115.0, P["XHOME"] + 115.0
    d = dz_g
    xc_lower = (73.0 + d, 153.0 + d)       # 80 mm wide
    xc_upper = (155.0 + d, 255.0 + d)      # 100 mm wide
    zside = (73.0 + d, 255.0 + d)
    hcuts, vcuts = [], {"left": [], "center": [], "right": []}
    xc_xblock_bolts = []

    def through_y(x, z, y0, y1, radius, sections=16):
        return cyl("y", x, z, y0 - 1.0, y1 + 1.0, radius, sections)

    def front_counterbore(cuts, x, z, face, depth, radius):
        cuts.append(cyl("y", x, z, face - 0.5, face + depth, radius, 18))

    def layer_at(x):
        if abs(x - P["XHOME"]) < 35.0:
            return "center"
        if abs(x - (P["XHOME"] - 55.0)) < 20.0:
            return "left"
        if abs(x - (P["XHOME"] + 55.0)) < 20.0:
            return "right"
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
        length = float(math.floor((XC_BACK + 9.0 - seat) / 5.0) * 5.0)
        x_nh_bolts.append(socket_screw("y", hx, hz, seat, +1, 5.0, length, head_h=3.5))

    # 16x M4 -> Z blocks, inserted into the back of the two vertical side members
    # before those members are bolted to the horizontal bars. Relief pockets in
    # the horizontal bars clear the M4 heads.
    z_blk_bolts = []
    for nm, xr in ZRAIL_X.items():
        for zc in ZB_Z:
            for sx in (-13.0, 13.0):
                for sz in (-15.0, 15.0):
                    hx, hz = xr + sx, zc + sz
                    vcuts[nm].append(through_y(hx, hz, XC_FRONT, XH_FRONT, 2.25, 14))
                    hcuts.append(cyl("y", hx, hz, XH_FRONT - 0.5, XH_FRONT + 4.2, 3.6, 16))
                    z_blk_bolts.append(socket_screw("y", hx, hz, XH_FRONT, -1, 4.0, XV_T + 6.0))

    # 4x M6 through-bolts + nuts -> Z BF12 (Z=106) and Z BK12 (Z=373.5)
    z_brg_bolts = []
    for bz, step_h in ((106.0, 32.5), (373.5, 30.0)):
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

    # Additional M6 through-bolts tying the vertical members to both horizontal bars.
    tie_bolts = []
    tie_holes = []
    for nm, xr in ZRAIL_X.items():
        for hz in (138.0 + d, 216.0 + d):
            tie_holes.append((nm, xr, hz))
    for sx in (-20.0, 20.0):
        for hz in (180.0 + d, 238.0 + d):
            tie_holes.append(("center", P["XHOME"] + sx, hz))
    for nm, hx, hz in tie_holes:
        hcuts.append(through_y(hx, hz, XH_FRONT, XC_BACK, 3.3))
        vcuts[nm].append(through_y(hx, hz, XC_FRONT, XH_FRONT, 3.3))
        front_counterbore(vcuts[nm], hx, hz, XC_FRONT, 4.0, 5.4)
        seat = XC_FRONT + 4.0
        length = float(math.ceil((XC_BACK + 8.0 - seat) / 5.0) * 5.0)
        tie_bolts += [
            socket_screw("y", hx, hz, seat, +1, 6.0, length, head_d=10.0, head_h=4.0),
            washer_axis("y", hx, hz, XC_BACK, XC_BACK + 1.6, 6.0),
            nyloc_axis("y", hx, hz, XC_BACK + 1.6, XC_BACK + 7.6, 6.0),
        ]

    for nm, (za, zb) in (("lower_80", xc_lower), ("upper_100", xc_upper)):
        bar = box(x0_c, x1_c, XH_FRONT, XC_BACK, za, zb)
        add(f"X_carriage_horizontal_{nm}x{XH_T:g}_steel", diff(bar, hcuts), COL["plate_steel"], "xcar", "steel")
    for nm, xr in ZRAIL_X.items():
        bar = box(xr - 20.0, xr + 20.0, XC_FRONT, XH_FRONT, *zside)
        add(f"X_carriage_vertical_{nm}_40x{XV_T:g}_steel", diff(bar, vcuts[nm]), COL["steel"], "xcar", "steel")
    spine = box(P["XHOME"] - 35.0, P["XHOME"] + 35.0, XC_FRONT, XH_FRONT, xc_lower[0], 460.0)
    add(f"X_carriage_vertical_center_70x{XV_T:g}_steel", diff(spine, vcuts["center"]), COL["steel"], "xcar", "steel")
    add("X_carriage_plate_16x_M5_bolts", union(xc_xblock_bolts), COL["bolt"], "xcar", "steel")
    add("X_nut_housing_4x_M5_bolts", union(x_nh_bolts), COL["bolt"], "xcar", "steel")
    add("Z_blocks_16x_M4_bolts", union(z_blk_bolts), COL["bolt"], "xcar", "steel")
    add("Z_BF12_BK12_4x_M6_bolts", union(z_brg_bolts), COL["bolt"], "xcar", "steel")
    add("X_carriage_tie_8x_M6_bolts", union(tie_bolts), COL["bolt"], "xcar", "steel")

    # Z rails, stationary blocks, drilled backing bars, and drilled Z-slide plate
    z_bar_bolt_zs = [120.5, 174.5, 190.0, 284.5, 300.0, 338.5]  # staggered clear of rail holes!
    zs_lower = (108.0, 208.0)
    zs_upper = (248.0, 348.0)
    zsp_cuts = []
    z_bar_bolts = []

    for nm, xr in ZRAIL_X.items():
        for j, zc in enumerate(ZB_Z):
            blk = block_mesh(15, "z", xr, Z_RAIL_BASE, zc, "+y")
            add(f"Z_HGH15CA_block_{nm}_{'lower' if j == 0 else 'upper'}", blk, COL["block"], "xcar", "bearing_steel")
        m, b, hp = rail_mesh(15, "z", xr, Z_RAIL_BASE, ZR0, ZR1, "+y", shank_len=18.0)
        add(f"Z_HGR15_rail_{nm}_250mm", m, COL["rail"], "zslide", "bearing_steel")
        add(f"Z_HGR15_rail_{nm}_M4x18_bolts", b, COL["bolt"], "zslide", "steel")

        bar = box(xr - 12.5, xr + 12.5, ZS_BACK, Z_RAIL_BASE, ZR0, ZR1)
        bcuts = [cyl("y", xr, h, Z_RAIL_BASE - 10.0, Z_RAIL_BASE + 1.0, 1.65, 14) for h in hp]  # M4 tapped holes
        for bz in z_bar_bolt_zs:
            bcuts.append(cyl("y", xr, bz, ZS_BACK - 1.0, ZS_BACK + 14.0, 2.1, 14))              # M5 tapped holes
            zsp_cuts.append(cyl("y", xr, bz, ZS_FRONT - 1.0, ZS_BACK + 1.0, 2.75, 14))
            zsp_cuts.append(cyl("y", xr, bz, ZS_FRONT - 0.5, ZS_FRONT + 3.5, 4.6, 16))
            z_bar_bolts.append(socket_screw("y", xr, bz, ZS_FRONT + 3.5, +1, 5.0,
                                            float(math.floor((ZT - 3.5 + 10.0) / 5.0) * 5.0), head_h=3.5))
        bar = diff(bar, bcuts)
        add(f"Z_rail_backing_bar_{nm}_25x25x250_steel", bar, COL["plate_steel"], "zslide", "steel")

    # Centred Z SFU1605 ballscrew (300 mm)
    zx = P["XHOME"]
    tip_fixed_z = 400.0
    nut_c_z = 280.0
    bs_z = ballscrew("z", zx, ZS_Y, tip_fixed_z, True, P["Z_SCREW_LEN"], tip_fixed_z - nut_c_z, "", "xcar", COL, base_dir="-y")
    add("Z_SFU1605_ballscrew_300mm", bs_z["shaft"], COL["screw"], "xcar", "steel")
    add("Z_SFU1605_ballnut", bs_z["nut"], COL["nut"], "zslide", "steel")
    nh_z = nut_housing("z", zx, ZS_Y, nut_c_z - 29.0, False, "-y", 20.0)
    add("Z_SFU16_nut_housing", nh_z, COL["alu"], "zslide", "alu", 2700)
    shoulder_z = tip_fixed_z - 39.0   # 361.0
    im_z = integrated_mount("z", zx, ZS_Y, shoulder_z, +1, "+y", 25.0)
    add("Z_NEMA23_integrated_BK12_mount", im_z, COL["black"], "xcar", "steel")
    motor_face_z = shoulder_z + 100.0  # 461.0 (1.0 mm clear above X-carriage spine top at 460.0!)
    body_z, shaft_z = nema23("z", zx, ZS_Y, motor_face_z, +1)
    add("Z_NEMA23_motor_57x112", body_z, COL["motor"], "xcar", "motor", mass=1.63)
    add("Z_NEMA23_shaft", shaft_z, COL["rail"], "xcar", "steel")
    h1z, spz, h2z = plum_coupler("z", zx, ZS_Y, shoulder_z + 38.0, shoulder_z + 78.0)
    add("Z_coupler_hub_screw", h1z, COL["coupler"], "xcar", "alu", 2700)
    add("Z_coupler_spider", spz, COL["spider"], "xcar", "pu", 1200)
    add("Z_coupler_hub_motor", h2z, COL["coupler"], "xcar", "alu", 2700)
    bf_z = bf_block_topmount("z", zx, ZS_Y, tip_fixed_z - P["Z_SCREW_LEN"] - 4.0, "+y", 20.0, 25.0)
    add("Z_BF12_floating_support", bf_z, COL["black"], "xcar", "steel")

    # Z nut housing 4x M5 bolts through Z slide plate (counterbored on ZS_FRONT)
    z_nh_bolts = []
    for sx in (-20.0, 20.0):
        for sz in (8.0, 32.0):
            hx, hz = zx + sx, (nut_c_z - 29.0) + sz
            zsp_cuts.append(cyl("y", hx, hz, ZS_FRONT - 1.0, ZS_BACK + 1.0, 2.75, 14))
            zsp_cuts.append(cyl("y", hx, hz, ZS_FRONT - 0.5, ZS_FRONT + 3.5, 4.6, 16))
            z_nh_bolts.append(socket_screw("y", hx, hz, ZS_FRONT + 3.5, +1, 5.0,
                                            18.0, head_h=3.5))
    zn_pack = box(zx - 26.0, zx + 26.0, ZS_BACK, ZS_BACK + Z_NUT_PACK, nut_c_z - 29.0, nut_c_z + 11.0)
    zn_cuts = [cyl("y", zx + sx, nut_c_z - 29.0 + sz, ZS_BACK - 1, ZS_BACK + Z_NUT_PACK + 1, 2.75, 16)
               for sx in (-20.0, 20.0) for sz in (8.0, 32.0)]
    add("Z_nut_packing_4mm_steel", diff(zn_pack, zn_cuts), COL["plate_steel"], "zslide", "steel")

    # -------------------------------------------------------------- 7. ROUTER + COMPACT TUCKED LASER + FASTENERS
    RT_X = P["XHOME"]
    RT_Y = ZS_FRONT - 38.0   # 443.5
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

    # Purchased standard 65 mm router mount + 4x M6 bolts from ZS_BACK (open channel between Z backing bars!)
    cz0, cz1 = tip + 100.0, tip + 140.0   # 125..165
    clamp = tube("z", RT_X, RT_Y, cz0, cz1, 34.5, 32.6, 64)
    lug = box(RT_X - 25.0, RT_X + 25.0, RT_Y + 30.0, ZS_FRONT, cz0, cz1)
    clamp = union([clamp, lug])
    clamp = diff(clamp, [box(RT_X - 1.0, RT_X + 1.0, RT_Y - 45.0, RT_Y - 30.0, cz0 - 1, cz1 + 1)])
    clamp = union([clamp, cyl("x", RT_Y - 38.0, (cz0 + cz1) / 2, RT_X - 14.0, RT_X + 14.0, 2.5, 12)])
    rc_bolts = []
    rc_holes = []
    for sx in (-18.0, 18.0):
        for sz in (135.0, 155.0):
            hx = RT_X + sx
            zsp_cuts.append(cyl("y", hx, sz, ZS_FRONT - 1.0, ZS_BACK + 1.0, 3.25, 16))
            zsp_cuts.append(cyl("y", hx, sz, ZS_BACK - 4.5, ZS_BACK + 0.5, 5.4, 18))
            rc_holes.append(cyl("y", hx, sz, ZS_FRONT - 9.0, ZS_FRONT + 1.0, 2.5, 14))
            rc_bolts.append(socket_screw("y", hx, sz, ZS_BACK - 4.5, -1, 6.0, 13.5, head_d=10.0, head_h=4.0))
    clamp = diff(clamp, rc_holes)
    add("router_clamp_65mm_purchased_mount", clamp, COL["alu_dark"], "zslide", "alu", 2700)
    add("router_clamp_4x_M6_bolts", union(rc_bolts), COL["bolt"], "zslide", "steel")

    # Compact laser bracket: one 100 mm piece of own 100x75x6 angle, legs trimmed to suit.
    # Keep the factory 10 mm root fillet. The laser sits flat on the back leg;
    # two 12 mm spacer sleeves hold its side clear of the fillet.
    lx0, lx1 = 427.5, 467.5
    ly1 = ZS_FRONT - 6.0
    ly0 = ly1 - 40.0
    lz0, lz1 = 175.0, 295.0
    LASER_SIDE_GAP = 12.0
    lb_x0 = lx0 - LASER_SIDE_GAP - 6.0       # 409.5
    lb_back_leg = 62.0                       # trimmed from the 100 mm leg -> X = 471.5
    lb_side_leg = 46.0                       # trimmed from the 75 mm leg -> full laser depth
    br = extrude_poly(
        [(lb_x0 + u, ZS_FRONT - v) for u, v in angle_profile_2d(lb_back_leg, lb_side_leg, 6.0, 10.0, n_arc=16)],
        185.0, 285.0, "xy")
    lb_bolts = []
    lb_holes = []
    for hx in (447.0, 463.0):
        for hz in (198.0, 272.0):
            lb_holes.append(cyl("y", hx, hz, ZS_FRONT - 7.0, ZS_FRONT + 1.0, 2.75, 14))
            lb_holes.append(cyl("y", hx, hz, ZS_FRONT - 6.5, ZS_FRONT - 2.5, 4.5, 16))
            zsp_cuts.append(cyl("y", hx, hz, ZS_FRONT - 1.0, ZS_BACK + 1.0, 2.75, 14))  # M5 clearance through Z slide
            lb_bolts.append(socket_screw("y", hx, hz, ZS_FRONT - 2.5, +1, 5.0, ZT + 10.0, head_d=8.5, head_h=3.2))

    # Two M4x22 screws from the open left side, through 12 mm steel spacer sleeves,
    # into the side of the laser. Drill to suit the purchased module.
    side_inner = lb_x0 + 6.0
    laser_side_y = 440.0
    laser_side_zs = (215.0, 255.0)
    laser_sleeves, laser_screws, laser_module_cuts = [], [], []
    for hz in laser_side_zs:
        lb_holes.append(cyl("x", laser_side_y, hz, lb_x0 - 1.0, side_inner + 1.0, 2.25, 16))
        laser_sleeves.append(diff(
            cyl("x", laser_side_y, hz, side_inner, lx0, 4.0, 24),
            cyl("x", laser_side_y, hz, side_inner - 1.0, lx0 + 1.0, 2.25, 16)))
        laser_screws.append(socket_screw("x", laser_side_y, hz, lb_x0, +1, 4.0, 22.0, head_d=7.0, head_h=4.0))
        laser_module_cuts.append(cyl("x", laser_side_y, hz, lx0 - 1.0, lx0 + 8.0, 1.65, 16))
    br = diff(br, lb_holes)
    add("laser_bracket_compact_L_mount_100x75x6_angle", br, COL["plate_steel"], "zslide", "steel")
    add("laser_bracket_4x_M5_bolts", union(lb_bolts), COL["bolt"], "zslide", "steel")
    add("laser_module_2x_12mm_spacer_sleeves", union(laser_sleeves), COL["sleeve"], "zslide", "steel")
    add("laser_module_2x_M4_bolts", union(laser_screws), COL["bolt"], "zslide", "steel")

    # Simplified 40x40x120 laser: continuous outer housing on the left and rear mounting faces.
    fins = [box(lx0 + 6.0, lx1 - 6.0, ly0 + 6.0, ly1 - 6.0, lz0, lz1),
            box(lx0, lx0 + 8.0, ly0 + 6.0, ly1, lz0, lz1),
            box(lx0, lx1, ly1 - 6.0, ly1, lz0, lz1)]
    fins += [box(lx0 + k * 8.5, lx0 + k * 8.5 + 3.0, ly0, ly1, lz0 + 6.0, lz1 - 6.0) for k in range(5)]
    fins += [box(lx1 - 3.0, lx1, ly0 + 6.0, ly1, lz0 + 6.0, lz1 - 6.0)]
    laser_mod = union(fins)
    # Only the mounting holes are cut; the housing envelope remains 40 x 40 x 120.
    laser_mod = diff(laser_mod, laser_module_cuts)
    add("laser_module_5W_diode_40x40x120", laser_mod, COL["laser"], "zslide", "alu", 2700, mass=0.35)
    add("laser_focus_lens_housing", cyl("z", (lx0 + lx1) / 2, (ly0 + ly1) / 2, lz0 - 10.0, lz0, 8.0, 24), COL["laser_accent"], "zslide", "alu", 2700)

    # Finalize two horizontal Z-slide bars. Laser screws pass through the slide
    # and thread into the left Z backing bar.
    laser_taps = [cyl("y", hx, hz, ZS_BACK - 1.0, ZS_BACK + 10.0, 2.1, 14)
                  for hx in (447.0, 463.0) for hz in (198.0, 272.0)]
    for part in PARTS:
        if part["name"].startswith("Z_rail_backing_bar_left_"):
            part["mesh"] = diff(part["mesh"], laser_taps)
    for nm, (za, zb) in (("lower", zs_lower), ("upper", zs_upper)):
        zbar = box(ZS_X[0], ZS_X[1], ZS_FRONT, ZS_BACK, za, zb)
        add(f"Z_slide_{nm}_100x{ZT:g}_steel", diff(zbar, zsp_cuts), COL["plate_steel"], "zslide", "steel")
    add("Z_backing_bars_12x_M5_bolts", union(z_bar_bolts), COL["bolt"], "zslide", "steel")
    add("Z_nut_housing_4x_M5_bolts", union(z_nh_bolts), COL["bolt"], "zslide", "steel")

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
    print(f"v4 Option {opt} built: {len(res['PARTS'])} parts | GZ=[{res['ctx']['GZ0']}, {res['ctx']['GZ1']}] | YS_Z={res['ctx']['YS_Z']}")
