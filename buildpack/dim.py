import numpy as np
from matplotlib.patches import Polygon as MPoly
from dlib import proj_outline, AX

DIM = '#0b3d91'

def outline(names, h, v, depth=None, dax=None, shift=(0, 0), mirror_h=None, mirror_v=None):
    ms = []
    for n in names:
        from dlib import PM
        ms.append(PM[n]['mesh'] if isinstance(n, str) else n)
    g = proj_outline(ms, h, v, depth, dax)
    if g is None: return None
    from shapely import affinity
    if mirror_h is not None:
        g = affinity.scale(g, xfact=-1, yfact=1, origin=(mirror_h, 0))
    if mirror_v is not None:
        g = affinity.scale(g, xfact=1, yfact=-1, origin=(0, mirror_v))
    if shift != (0, 0):
        g = affinity.translate(g, shift[0], shift[1])
    return g

def fill(ax, geom, fc='#d5dae1', ec='black', lw=0.7, zorder=2, hatch=None):
    if geom is None or geom.is_empty: return
    gs = [geom] if geom.geom_type == 'Polygon' else [g for g in geom.geoms if g.geom_type == 'Polygon']
    for g in gs:
        ax.add_patch(MPoly(np.array(g.exterior.coords), closed=True, fc=fc, ec=ec, lw=lw, zorder=zorder, hatch=hatch))
        for it in g.interiors:
            ax.add_patch(MPoly(np.array(it.coords), closed=True, fc='white', ec=ec, lw=lw*0.85, zorder=zorder+0.1))

def cl(ax, x, y, r=3, color='#c0392b'):
    ax.plot([x-r, x+r], [y, y], color=color, lw=0.35, zorder=4)
    ax.plot([x, x], [y-r, y+r], color=color, lw=0.35, zorder=4)

def dh(ax, x0, x1, y, text, ext_from=None, fs=6.8, color=DIM, above=True, txt_off=0.8):
    """Horizontal dimension line at height y. ext_from: y of the feature (draws extension lines)."""
    if ext_from is not None:
        s = 1 if y > ext_from else -1
        for x in (x0, x1):
            ax.plot([x, x], [ext_from + s*1.0, y + s*2.0], color=color, lw=0.35, zorder=5)
    ax.annotate('', xy=(x0, y), xytext=(x1, y), arrowprops=dict(arrowstyle='<|-|>', color=color, lw=0.55, mutation_scale=5.5, shrinkA=0, shrinkB=0), zorder=5)
    import matplotlib.pyplot as plt
    ax.annotate(text, xy=((x0+x1)/2, y), xytext=(0, 1.8 if above else -1.8), textcoords='offset points',
                ha='center', va='bottom' if above else 'top', fontsize=fs, color=color, zorder=6, annotation_clip=False,
                bbox=dict(fc='white', ec='none', pad=0.2, alpha=0.9))

def dv(ax, y0, y1, x, text, ext_from=None, fs=6.8, color=DIM, right=False, txt_off=0.8):
    if ext_from is not None:
        s = 1 if x > ext_from else -1
        for y in (y0, y1):
            ax.plot([ext_from + s*1.0, x + s*2.0], [y, y], color=color, lw=0.35, zorder=5)
    ax.annotate('', xy=(x, y0), xytext=(x, y1), arrowprops=dict(arrowstyle='<|-|>', color=color, lw=0.55, mutation_scale=5.5, shrinkA=0, shrinkB=0), zorder=5)
    ax.annotate(text, xy=(x, (y0+y1)/2), xytext=(1.8 if right else -1.8, 0), textcoords='offset points',
                ha='left' if right else 'right', va='center', rotation=90, fontsize=fs, color=color, zorder=6, annotation_clip=False,
                bbox=dict(fc='white', ec='none', pad=0.2, alpha=0.9))

def ld(ax, xy, xytext, text, fs=6.8, color='#1a1a1a', ha=None):
    if ha is None:
        ha = 'left' if xytext[0] >= xy[0] else 'right'
    ax.annotate(text, xy=xy, xytext=xytext, fontsize=fs, color=color, ha=ha, va='center',
                arrowprops=dict(arrowstyle='-', color=color, lw=0.45, shrinkA=1, shrinkB=1), zorder=7,
                bbox=dict(fc='white', ec='none', pad=0.25, alpha=0.9))

def note(ax, x, y, text, fs=6.8, ha='left', va='top', color='#1a1a1a', weight='normal'):
    ax.text(x, y, text, fontsize=fs, ha=ha, va=va, color=color, fontweight=weight, zorder=7,
            bbox=dict(fc='white', ec='none', pad=0.2, alpha=0.85), linespacing=1.25)

def viewlabel(ax, text):
    ax.set_title(text, fontsize=8.2, fontweight='bold', loc='left', color='#16243d', pad=3)

def clean(ax):
    ax.set_aspect('equal'); ax.axis('off')

def chain_h(ax, xs, y, ext_from=None, fs=6.5, fmt=lambda d: f'{d:g}', above=True):
    for a, b in zip(xs[:-1], xs[1:]):
        dh(ax, a, b, y, fmt(round(b-a, 2)), ext_from=ext_from if a == xs[0] or True else None, fs=fs, above=above)

def chain_v(ax, ys, x, ext_from=None, fs=6.5, fmt=lambda d: f'{d:g}', right=False):
    for a, b in zip(ys[:-1], ys[1:]):
        dv(ax, a, b, x, fmt(round(b-a, 2)), ext_from=ext_from, fs=fs, right=right)
