"""Geometry helpers for the open-bottom CNC router model. Units: mm."""
import numpy as np
import trimesh
from trimesh.creation import box as _box, cylinder as _cyl, extrude_polygon as _extrude
from shapely.geometry import Polygon
import numpy as np

ENGINE = "manifold"

def box(x0, x1, y0, y1, z0, z1):
    x0, x1 = min(x0, x1), max(x0, x1)
    y0, y1 = min(y0, y1), max(y0, y1)
    z0, z1 = min(z0, z1), max(z0, z1)
    b = _box(extents=(x1 - x0, y1 - y0, z1 - z0))
    b.apply_translation(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))
    return b

def _rot_to_axis(mesh, axis):
    if axis == "z":
        return mesh
    if axis == "x":
        mesh.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [0, 1, 0]))
    elif axis == "y":
        mesh.apply_transform(trimesh.transformations.rotation_matrix(-np.pi / 2, [1, 0, 0]))
    return mesh

def cyl(axis, c1, c2, a0, a1, r, sections=48):
    """Cylinder along axis from a0 to a1, centred at (c1, c2) in the other two coords.
    axis 'x': (c1,c2) = (y,z); 'y': (c1,c2) = (x,z); 'z': (c1,c2) = (x,y)."""
    a0, a1 = min(a0, a1), max(a0, a1)
    m = _cyl(radius=r, height=a1 - a0, sections=sections)
    m = _rot_to_axis(m, axis)
    if axis == "x":
        m.apply_translation(((a0 + a1) / 2, c1, c2))
    elif axis == "y":
        m.apply_translation((c1, (a0 + a1) / 2, c2))
    else:
        m.apply_translation((c1, c2, (a0 + a1) / 2))
    return m

def tube(axis, c1, c2, a0, a1, r_out, r_in, sections=48):
    return diff(cyl(axis, c1, c2, a0 - 0.01, a1 + 0.01, r_out, sections),
                cyl(axis, c1, c2, a0 - 1, a1 + 1, r_in, sections))

def union(meshes):
    meshes = [m for m in meshes if m is not None]
    if len(meshes) == 1:
        return meshes[0]
    return trimesh.boolean.union(meshes, engine=ENGINE)

def diff(a, cutters):
    if not isinstance(cutters, (list, tuple)):
        cutters = [cutters]
    cutters = [c for c in cutters if c is not None]
    if not cutters:
        return a
    return trimesh.boolean.difference([a] + list(cutters), engine=ENGINE)

def inter(a, b):
    return trimesh.boolean.intersection([a, b], engine=ENGINE)

def prism_xy(points, z0, z1):
    """Extrude a polygon given in XY from z0 to z1."""
    p = _extrude(Polygon(points), height=abs(z1 - z0))
    p.apply_translation((0, 0, min(z0, z1)))
    return p

def reorient_prism(mesh, mapping):
    """mapping: permutation of axes, e.g. apply transform."""
    mesh.apply_transform(mapping)
    return mesh

def translate(mesh, v):
    mesh.apply_translation(v)
    return mesh

def rot(mesh, angle_deg, axis, point=(0, 0, 0)):
    mesh.apply_transform(trimesh.transformations.rotation_matrix(np.radians(angle_deg), axis, point))
    return mesh

# ---------------- fasteners ----------------
def socket_screw(axis, c1, c2, head_base, direction, d, shank_len, head_d=None, head_h=None):
    """Socket head cap screw. head_base: coordinate along axis where the head underside sits.
    direction: +1 if the shank goes in +axis direction from head_base, -1 otherwise."""
    head_d = head_d or d * 1.5
    head_h = head_h or d
    h0, h1 = sorted([head_base, head_base - direction * head_h])
    s0, s1 = sorted([head_base, head_base + direction * shank_len])
    head = cyl(axis, c1, c2, h0, h1, head_d / 2, 24)
    # hex socket
    hexr = d * 0.45
    sock = cyl(axis, c1, c2, h0 - 0.1 if direction > 0 else h1 - head_h * 0.6,
               h0 + head_h * 0.6 if direction > 0 else h1 + 0.1, hexr, 6)
    head = diff(head, sock)
    shank = cyl(axis, c1, c2, s0, s1, d / 2, 16)
    return union([head, shank])

def hex_nut(axis, c1, c2, a0, a1, across_flats):
    return cyl(axis, c1, c2, a0, a1, across_flats / 2 / np.cos(np.pi / 6), 6)


def extrude_poly(points2d, a0, a1, plane):
    """Extrude polygon in a plane along the third axis. plane 'xz': points (x,z) extruded along Y;
    'yz': points (y,z) extruded along X; 'xy': points (x,y) extruded along Z."""
    m = prism_xy(points2d, a0, a1)
    if plane == "xy":
        return m
    if plane == "xz":
        # (u,v,w) -> (x=u, z=v, y=w): swap y and z
        T = np.array([[1, 0, 0, 0], [0, 0, 1, min(a0, a1) - min(a0, a1)], [0, 1, 0, 0], [0, 0, 0, 1.0]])
        # prism w in [a0,a1] along z; want it along y, and v -> z
        m2 = m.copy()
        V = m2.vertices.copy()
        m2.vertices = np.c_[V[:, 0], V[:, 2], V[:, 1]]
        if m2.volume < 0:
            m2.invert()
        return m2
    if plane == "yz":
        m2 = m.copy()
        V = m2.vertices.copy()
        # (u,v,w) -> (y=u, z=v, x=w)
        m2.vertices = np.c_[V[:, 2], V[:, 0], V[:, 1]]
        if m2.volume < 0:
            m2.invert()
        return m2

def circle_pts(c1, c2, r, n=48):
    a = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return [(c1 + r * np.cos(t), c2 + r * np.sin(t)) for t in a]

