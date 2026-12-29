"""Ballscrew, bearing-support, coupler and motor geometry (exact CNC Online SA drawings)."""
import numpy as np
import trimesh
from cad_lib import *

AX = {"x": 0, "y": 1, "z": 2}

def _place(mesh, axis, lat1, lat2, reverse=False):
    """Canonical mesh built along +Z (lateral coords x,y). Map to axis; reverse -> along -axis."""
    V = mesh.vertices.copy()
    s = -1.0 if reverse else 1.0
    if axis == "z":
        Vw = np.c_[V[:, 0] + lat1, V[:, 1] + lat2, s * V[:, 2]]
    elif axis == "y":
        Vw = np.c_[V[:, 0] + lat1, s * V[:, 2], V[:, 1] + lat2]
    elif axis == "x":
        Vw = np.c_[s * V[:, 2], V[:, 0] + lat1, V[:, 1] + lat2]
    mesh.vertices = Vw
    if mesh.volume < 0:
        mesh.invert()
    return mesh

def _rot_for_base(axis, base_dir):
    """Rotation angle (deg about canonical Z) so canonical -y base faces world base_dir."""
    if axis == "z":
        return {"-y": 0, "+x": 90, "+y": 180, "-x": 270}[base_dir]
    if axis == "y":
        return {"-z": 0, "+x": 90, "+z": 180, "-x": 270}[base_dir]
    if axis == "x":
        return {"-z": 0, "+y": 90, "+z": 180, "-y": 270}[base_dir]
    raise ValueError((axis, base_dir))

def ballscrew(axis, lat1, lat2, s_fixed_bearing_start, reverse, length, nut_center_s, prefix, group, colors, base_dir=None):
    """SFU1605 with BK/BF12 machined ends (CNC Online drawing):
    fixed end: tip..15: dia10, 15..27: M12x1, 27..39: dia12 journal, thread starts at 39.
    floating end: last 11 mm dia10.
    Ballnut flange: dia 48 trimmed to H1=40 mm across flats (aligned with nut housing base_dir)."""
    L = length
    def A(s):
        return s_fixed_bearing_start + (s if not reverse else -s)
    segs = [
        (0, 15, 5.0), (15, 27, 6.0), (27, 39, 6.0), (39, L - 11, 7.85), (L - 11, L, 5.0),
    ]
    shaft = union([cyl("z", 0, 0, a, b, r, 32) for a, b, r in segs])
    rings = []
    s = 44.0
    while s < L - 16:
        rings.append(tube("z", 0, 0, s, s + 1.4, 8.0, 7.3, 32))
        s += 5.0
    if rings:
        shaft = diff(shaft, rings)
    # ball nut: 10 mm flange (trimmed to 40 mm across flats in canonical y) + 32 mm body (dia 28)
    nc = nut_center_s
    n0, n1 = nc - 21.0, nc + 21.0
    nut_body = cyl("z", 0, 0, n0 + 10.0, n1, 14.0, 40)
    nut_fl = cyl("z", 0, 0, n0, n0 + 10.0, 24.0, 48)
    # trim flats at y = +-20.0 mm (H1 = 40 mm per SFU1605 drawing)
    nut_fl = diff(nut_fl, [box(-30, 30, 20.0, 30.0, n0 - 1, n0 + 11),
                           box(-30, 30, -30.0, -20.0, n0 - 1, n0 + 11)])
    nut = union([nut_body, nut_fl])
    nut = diff(nut, cyl("z", 0, 0, n0 - 1, n1 + 1, 8.2, 32))
    hb = []
    for k in range(6):
        ang = np.radians(30 + 60 * k)
        hb.append(cyl("z", 19 * np.cos(ang), 19 * np.sin(ang), n0 - 1, n0 + 11, 2.75, 12))
    nut = diff(nut, hb)
    if base_dir is not None:
        ang = _rot_for_base(axis, base_dir)
        if ang:
            nut.apply_transform(trimesh.transformations.rotation_matrix(np.radians(ang), [0, 0, 1]))
    out = {}
    out["shaft"] = _place(shaft, axis, lat1, lat2, reverse)
    out["nut"] = _place(nut, axis, lat1, lat2, reverse)
    sh = [0, 0, 0]; sh[AX[axis]] = s_fixed_bearing_start
    out["shaft"].apply_translation(sh); out["nut"].apply_translation(sh)
    out["A"] = A
    out["flange_s"] = (n0, n0 + 10.0)
    return out

def nut_housing(axis, lat1, lat2, a_start, reverse, base_dir, screw_to_base=20.0):
    """DSG16H / SFU16 nut housing (exact CNC Online drawing):
    B = 52 mm wide (parallel to mounting base), H = 40 mm tall (perpendicular to base),
    h = 20 mm (screw centreline to mounting base), L = 40 mm long, bore D = 28 mm.
    a_start: world axis coordinate of the housing start face (extends +40 if not reverse, -40 if reverse)."""
    W, Hh, Ld = 52.0, 40.0, 40.0
    yb = -screw_to_base           # -20.0
    yt = yb + Hh                  # +20.0
    ch = 10.0
    prof = [(-W / 2, yb), (W / 2, yb), (W / 2, yt - ch), (W / 2 - ch, yt),
            (-W / 2 + ch, yt), (-W / 2, yt - ch)]
    body = extrude_poly(prof, 0, Ld, "xy")
    body = diff(body, cyl("z", 0, 0, -1, Ld + 1, 14.0, 40))
    # 4x M5 mounting holes on P=40, C1=8, C2=24
    mh = []
    for sx in (-20.0, 20.0):
        for sz in (8.0, 32.0):
            mh.append(cyl("y", sx, sz, yb - 1, yb + 12, 2.5, 12))
    body = diff(body, mh)
    ang = _rot_for_base(axis, base_dir)
    if ang:
        body.apply_transform(trimesh.transformations.rotation_matrix(np.radians(ang), [0, 0, 1]))
    m = _place(body, axis, lat1, lat2, reverse)
    sh = [0, 0, 0]; sh[AX[axis]] = a_start
    m.apply_translation(sh)
    return m

def bf_block_topmount(axis, lat1, lat2, a0, base_dir, length=20.0, axis_height=25.0):
    """BF12 floating support (60 wide x 43 tall x 20 long, h = 25 mm screw centre to base)."""
    W, Hh, step_h, step_b = 60.0, 43.0, 32.5, 34.0
    yb = -axis_height
    prof = [(-W / 2, yb), (W / 2, yb), (W / 2, yb + step_h), (step_b / 2, yb + step_h),
            (step_b / 2, yb + Hh), (-step_b / 2, yb + Hh), (-step_b / 2, yb + step_h), (-W / 2, yb + step_h)]
    body = extrude_poly(prof, 0, length, "xy")
    body = diff(body, [cyl("z", 0, 0, -1, length + 1, 9.0, 32),
                       cyl("y", 23.0, length / 2, yb - 1, yb + step_h + 1, 3.3, 14),
                       cyl("y", -23.0, length / 2, yb - 1, yb + step_h + 1, 3.3, 14)])
    brg = tube("z", 0, 0, -0.2, 1.2, 10.0, 5.0, 32)
    m = union([body, brg])
    ang = _rot_for_base(axis, base_dir)
    if ang:
        m.apply_transform(trimesh.transformations.rotation_matrix(np.radians(ang), [0, 0, 1]))
    m.apply_translation([0, 0, a0])
    return _place(m, axis, lat1, lat2, False)

def integrated_mount(axis, lat1, lat2, face_axis_coord, direction, base_dir, screw_to_base=25.0):
    """NEMA 23 integrated BK12 motor mount (HM12-57 style, 100 mm long, h = 25 mm to base).
    face_axis_coord: axis coord of the bearing face that touches the screw shoulder.
    direction: +1 if the mount and motor extend in +axis direction from that face, -1 otherwise."""
    yb = -screw_to_base
    prof = [(-30, yb), (30, yb), (30, yb + 30), (17, yb + 30), (17, yb + 43),
            (-17, yb + 43), (-17, yb + 30), (-30, yb + 30)]
    bk = extrude_poly(prof, 0, 25, "xy")
    bk = diff(bk, [cyl("z", 0, 0, -1, 26, 10.0, 32),
                   cyl("y", 23.0, 12.5, yb - 1, yb + 31, 3.25, 14),
                   cyl("y", -23.0, 12.5, yb - 1, yb + 31, 3.25, 14)])
    brg = tube("z", 0, 0, -0.2, 1.2, 11.0, 6.0, 32)
    mid = box(-30, 30, yb, yb + 43, 25, 88)
    window = box(-22, 22, yb + 8, yb + 50, 34, 80)
    side_open_a = box(-40, -24, yb + 10, yb + 36, 36, 78)
    side_open_b = box(24, 40, yb + 10, yb + 36, 36, 78)
    mid = diff(mid, [window, side_open_a, side_open_b])
    pw, ptop, pch = 70.0, 70.0, 10.0
    pprof = [(-pw / 2, yb), (pw / 2, yb), (pw / 2, yb + ptop - pch), (pw / 2 - pch, yb + ptop),
             (-pw / 2 + pch, yb + ptop), (-pw / 2, yb + ptop - pch)]
    plate = extrude_poly(pprof, 88, 100, "xy")
    plate = diff(plate, cyl("z", 0, 0, 87, 101, 19.25, 40))
    nh = [cyl("z", sx * 23.57, sy * 23.57, 87, 101, 2.6, 12) for sx in (-1, 1) for sy in (-1, 1)]
    plate = diff(plate, nh)
    m = union([bk, brg, mid, plate])
    if direction < 0:
        m.apply_transform(trimesh.transformations.rotation_matrix(np.pi, [0, 1, 0]))
    ang = _rot_for_base(axis, base_dir)
    if ang:
        m.apply_transform(trimesh.transformations.rotation_matrix(np.radians(ang), [0, 0, 1]))
    m.apply_translation([0, 0, face_axis_coord])
    return _place(m, axis, lat1, lat2, False)

def plum_coupler(axis, lat1, lat2, a0, a1):
    L = abs(a1 - a0)
    a0, a1 = min(a0, a1), max(a0, a1)
    h1 = cyl(axis, lat1, lat2, a0, a0 + L * 0.36, 15.0, 40)
    h2 = cyl(axis, lat1, lat2, a1 - L * 0.36, a1, 15.0, 40)
    sp = cyl(axis, lat1, lat2, a0 + L * 0.36, a1 - L * 0.36, 14.2, 40)
    bore = cyl(axis, lat1, lat2, a0 - 1, a1 + 1, 4.0, 20)
    h1 = diff(h1, bore); h2 = diff(h2, bore); sp = diff(sp, bore)
    return h1, sp, h2

def nema23(axis, lat1, lat2, face_axis_coord, direction, body_len=112.0):
    """NEMA 23 body 57x57, pilot dia 38.1, shaft dia 8 x 21."""
    f = face_axis_coord
    b0, b1 = sorted([f, f + direction * body_len])
    p0, p1 = sorted([f, f + direction * 1.6])
    s0, s1 = sorted([f, f + direction * 22.6])
    body = box_axis(axis, lat1, lat2, b0, b1, 57.0)
    pilot = cyl(axis, lat1, lat2, p0, p1, 19.05, 40)
    shaft = cyl(axis, lat1, lat2, s0, s1, 4.0, 24)
    r0, r1 = sorted([f + direction * body_len, f + direction * (body_len + 3)])
    rear = cyl(axis, lat1, lat2, r0, r1, 12.0, 32)
    return union([body, pilot, rear]), shaft

def box_axis(axis, lat1, lat2, a0, a1, side):
    h = side / 2
    if axis == "x":
        return box(a0, a1, lat1 - h, lat1 + h, lat2 - h, lat2 + h)
    if axis == "y":
        return box(lat1 - h, lat1 + h, a0, a1, lat2 - h, lat2 + h)
    return box(lat1 - h, lat1 + h, lat2 - h, lat2 + h, a0, a1)
