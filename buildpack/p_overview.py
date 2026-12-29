import sys; sys.path.insert(0,'..'); sys.path.insert(0,'.')
from pages_common import *
from views import *
from dim import *
import trimesh

def clipbox(name, bx):
    m = PM[name]['mesh']
    b = trimesh.creation.box(extents=(bx[1]-bx[0], bx[3]-bx[2], bx[5]-bx[4]))
    b.apply_translation(((bx[0]+bx[1])/2, (bx[2]+bx[3])/2, (bx[4]+bx[5])/2))
    c = trimesh.boolean.intersection([m, b], engine='manifold')
    return dict(name=name, mesh=c, color=PM[name]['color'])

def balloon(ax, P, n, pt, lab, W, H):
    x, y = P(pt)
    lx, ly = lab[0]*W, lab[1]*H
    ax.annotate('', xy=(x, y), xytext=(lx, ly), arrowprops=dict(arrowstyle='-', color='#222', lw=0.6), annotation_clip=False)
    ax.add_patch(plt.Circle((lx, ly), 0.017*W, fc=NAVY, ec='white', lw=0.8, zorder=8))
    ax.text(lx, ly, str(n), color='white', fontsize=7.5, ha='center', va='center', fontweight='bold', zorder=9)

def page_overview(num, total):
    fig = new_page('Overview — Main Assemblies', 'Numbered isometric view. The key on the right names each assembly; close-ups show both gantry ends.', num, total)
    parts = [p for p in PARTS if p['group'] != 'reference']
    img, proj = render(parts, elev=30, azim=-125, width=2200)
    ax = fig.add_axes([0.0, 0.05, 0.66, 0.86])
    P = show_img(ax, img, proj)
    W, H = img.shape[1], img.shape[0]
    items = [
        (1, 'Frame: 50×50×3 SHS side and cross tubes', (250, 560, 25), (-0.0, 0.55)),
        (2, 'Bolted frame corner (P1 cleat + P3 cheek)', (90, 0, 25), (0.36, -0.05)),
        (3, 'Y HGR20 rail, 1000 long, on side tube', (25, 300, 62), (-0.0, 0.30)),
        (4, 'Combined angle 100×75×6, 282 long, with BF12', (-45, 70, 30), (-0.0, 0.04)),
        (5, 'M10 hold-down slot in the same combined angle', (-89, 252, 6), (0.10, 0.98)),
        (6, 'Gantry A upright, 100×100×8 angle', (-4, 470, 150), (0.22, 1.02)),
        (7, 'Y-nut outrigger 100×75×6', (-45, 520, 125), (0.30, 0.90)),
        (8, 'Gantry beam 100×50×2 with 2× X HGR20 rails', (300, 580, 185), (0.52, 1.02)),
        (9, 'X carriage plate, Z slide, router, 5 W laser', (440, 450, 250), (0.66, 1.02)),
        (10, 'Right gantry end with X motor, BK12 window', (1024, 560, 140), (1.0, 0.80)),
        (11, 'Y motor at rear of Y ballscrew', (1068, 1190, 35), (1.0, 0.55)),
        (12, 'Front cross tube', (760, 25, 25), (0.78, -0.04)),
    ]
    for n, t, pt, lab in items:
        balloon(ax, P, n, pt, lab, W, H)
    ax.set_xlim(-0.04*W, 1.05*W); ax.set_ylim(1.04*H, -0.08*H)

    key = fig.add_axes([0.665, 0.60, 0.325, 0.32]); key.axis('off')
    key.add_patch(plt.Rectangle((0, 0), 1, 1, fc='#f4f6f9', ec='#c5ccd6', lw=0.6, transform=key.transAxes))
    y = 0.95
    for n, t, pt, lab in items:
        col = 0.03
        yy = y - (n-1) * 0.078
        key.add_patch(plt.Circle((col+0.02, yy-0.02), 0.018, fc=NAVY, ec='none', transform=key.transAxes))
        key.text(col+0.02, yy-0.02, str(n), color='white', fontsize=6, ha='center', va='center', fontweight='bold', transform=key.transAxes)
        key.text(col+0.05, yy-0.02, t, fontsize=7.0, va='center', transform=key.transAxes)

    gan = [p for p in PARTS if p['group'] == 'gantry' or p['name'].startswith('frame_Y_side') or p['name'].startswith('Y_HGR20')]
    def crop_parts(ps, box):
        out = []
        for p in ps:
            b = p['mesh'].bounds
            c = (b[0]+b[1])/2
            if box[0] <= c[0] <= box[1] and box[2] <= c[1] <= box[3]:
                out.append(p)
        return out
    left = crop_parts(gan, (-200, 130, 380, 700))
    img2, pr2 = render(left, elev=22, azim=-140, width=1200)
    a2 = fig.add_axes([0.665, 0.32, 0.325, 0.26]); show_img(a2, img2, pr2)
    a2.set_title('Left gantry end: angle upright, outrigger, tie-rod nuts', fontsize=7.4, loc='left', color=NAVY)
    right = crop_parts(gan, (890, 1250, 380, 700))
    img3, pr3 = render(right, elev=22, azim=-40, width=1200)
    a3 = fig.add_axes([0.665, 0.04, 0.325, 0.26]); show_img(a3, img3, pr3)
    a3.set_title('Right gantry end: BK12 window in the upright, X motor', fontsize=7.4, loc='left', color=NAVY)
    return fig
