import numpy as np, pickle
from shapely.geometry import Polygon
from shapely.ops import unary_union
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MPoly, FancyArrowPatch
from matplotlib.collections import PatchCollection

import os
_here = os.path.dirname(os.path.abspath(__file__))
_cache = os.path.join(_here, 'parts_A.pkl')
_root = os.path.dirname(_here)
_sources = [os.path.join(_root, n) for n in ('build_model.py', 'cad_lib.py', 'parts_drive.py', 'corner3d/corner_geom.py')]
if not os.path.exists(_cache) or any(os.path.exists(n) and os.path.getmtime(n) > os.path.getmtime(_cache) for n in _sources):
    import sys
    if _root not in sys.path:
        sys.path.insert(0, _root)
    from build_model import build_router
    PARTS = build_router('A')['PARTS']
    with open(_cache, 'wb') as _f:
        pickle.dump(PARTS, _f)
else:
    with open(_cache, 'rb') as _f:
        PARTS = pickle.load(_f)
PM = {p['name']: p for p in PARTS}

AX = {'x':0,'y':1,'z':2}

def proj_outline(meshes, h, v, depth_range=None, depth_axis=None):
    """Union of projected triangles onto (h, v). Optionally keep only triangles whose centroid lies in depth_range along depth_axis."""
    polys = []
    for m in meshes:
        T = m.triangles
        if depth_range is not None:
            c = T[:, :, AX[depth_axis]].mean(1)
            T = T[(c >= depth_range[0]) & (c <= depth_range[1])]
        for t in T:
            p = Polygon(t[:, [AX[h], AX[v]]])
            if p.area > 1e-7:
                polys.append(p if p.is_valid else p.buffer(0))
    if not polys:
        return None
    u = unary_union(polys)
    return u.buffer(0)

def draw_geom(ax, geom, fc='#d9dde3', ec='black', lw=0.8, hatch=None, alpha=1.0, zorder=2, ls='-'):
    if geom is None or geom.is_empty:
        return
    gs = [geom] if geom.geom_type == 'Polygon' else [g for g in geom.geoms if g.geom_type == 'Polygon']
    for g in gs:
        ax.add_patch(MPoly(np.array(g.exterior.coords), closed=True, fc=fc, ec=ec, lw=lw, hatch=hatch, alpha=alpha, zorder=zorder, ls=ls))
        for it in g.interiors:
            ax.add_patch(MPoly(np.array(it.coords), closed=True, fc='white', ec=ec, lw=lw*0.8, zorder=zorder+0.1))

def section(mesh, origin, normal):
    s = mesh.section(plane_origin=origin, plane_normal=normal)
    return s

DIM = '#0b3d91'
def dim_h(ax, x0, x1, y, text, off=0, fs=7, color=DIM, toff=None):
    """Horizontal dimension between x0 and x1 at height y (offset off along v)."""
    yy = y + off
    if off:
        for x in (x0, x1):
            ax.plot([x, x], [y, yy + np.sign(off)*abs(off)*0.15], color=color, lw=0.4, zorder=5)
    ax.annotate('', xy=(x0, yy), xytext=(x1, yy), arrowprops=dict(arrowstyle='<|-|>', color=color, lw=0.6, mutation_scale=6, shrinkA=0, shrinkB=0), zorder=5)
    t = toff if toff is not None else 0
    ax.text((x0+x1)/2, yy + t, text, ha='center', va='bottom' if t >= 0 else 'top', fontsize=fs, color=color, zorder=6,
            bbox=dict(fc='white', ec='none', pad=0.3, alpha=0.85))

def dim_v(ax, y0, y1, x, text, off=0, fs=7, color=DIM, toff=None):
    xx = x + off
    if off:
        for y in (y0, y1):
            ax.plot([x, xx + np.sign(off)*abs(off)*0.15], [y, y], color=color, lw=0.4, zorder=5)
    ax.annotate('', xy=(xx, y0), xytext=(xx, y1), arrowprops=dict(arrowstyle='<|-|>', color=color, lw=0.6, mutation_scale=6, shrinkA=0, shrinkB=0), zorder=5)
    t = toff if toff is not None else 0
    ax.text(xx + t, (y0+y1)/2, text, ha='left' if t >= 0 else 'right', va='center', fontsize=fs, color=color, rotation=90, zorder=6,
            bbox=dict(fc='white', ec='none', pad=0.3, alpha=0.85))

def leader(ax, xy, xytext, text, fs=7, color='#222', ha=None):
    ax.annotate(text, xy=xy, xytext=xytext, fontsize=fs, color=color, ha=ha or ('left' if xytext[0] >= xy[0] else 'right'), va='center',
                arrowprops=dict(arrowstyle='-', color=color, lw=0.5, shrinkA=0, shrinkB=1), zorder=7,
                bbox=dict(fc='white', ec='none', pad=0.4, alpha=0.85))

def setup(ax, title=None, equal=True):
    ax.set_aspect('equal')
    ax.axis('off')
    if title:
        ax.set_title(title, fontsize=8.5, fontweight='bold', loc='left')
