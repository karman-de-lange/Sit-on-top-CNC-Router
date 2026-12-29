import sys; sys.path.insert(0,'..'); sys.path.insert(0,'.')
from pages_common import *
from views import *
from dim import *
import trimesh

def msec(ax, name, x, fc):
    from matplotlib.patches import Rectangle, Circle
    m = PM[name]['mesh']
    b = m.bounds
    y0, y1 = b[0][1], b[1][1]
    ax.add_patch(Rectangle((y0, 0), y1-y0, 48, fc=fc, ec='k', lw=0.7, zorder=2))
    sec = m.section(plane_origin=[x, 0, 0], plane_normal=[1, 0, 0])
    for e in sec.discrete:
        pts = np.array(e)
        # hole loops: closed and small
        if np.linalg.norm(pts[0]-pts[-1]) < 1e-6:
            w = pts[:,1].max()-pts[:,1].min(); h = pts[:,2].max()-pts[:,2].min()
            if 5 < w < 15 and 5 < h < 15:
                ax.add_patch(Circle(((pts[:,1].max()+pts[:,1].min())/2, (pts[:,2].max()+pts[:,2].min())/2), w/2, fc='white', ec='k', lw=0.6, zorder=3))

def page_ybrk(num, total):
    fig = new_page('Combined Y Screw and Hold-Down Angles — 4 off',
                   'One continuous 282 mm piece of 100×75×6 angle per corner. Keep the full 100 mm horizontal leg; trim only the vertical leg to 48 mm. Left side drawn; right side is mirrored.', num, total)
    C = '#c9b28a'
    F = 'Y_screw_bracket_and_hold_down_left_front_100x75x6_angle'
    R = 'Y_screw_bracket_and_hold_down_left_rear_100x75x6_angle'

    for name, rect, y0, y1, end, by, sy, bolts, title in [
        (F, [0.025, 0.625, 0.47, 0.275], 0, 282, 0, 66, 252, [104, 132, 237, 267], 'FRONT LEFT — plan (BF12)'),
        (R, [0.515, 0.625, 0.47, 0.275], 838, 1120, 1120, 1049.5, 868, [853, 883, 988, 1016], 'REAR LEFT — plan (BK12)'),
    ]:
        ax = fig.add_axes(rect); clean(ax); viewlabel(ax, title)
        fill(ax, outline([name], 'y', 'x'), fc=C)
        ax.plot([y0, y1], [-6, -6], color='k', lw=0.45, zorder=2.2)
        ax.plot([y0, y1], [-16, -16], color='#555', lw=0.4, ls=(0, (4, 2)), zorder=2.2)
        ax.set_xlim(y0-48, y1+48); ax.set_ylim(-153, 35)
        dh(ax, y0, y1, 17, f'282   (Y = {y0} … {y1})', ext_from=0, fs=7.5)
        dv(ax, -100, 0, y0-23 if end == 0 else y1+23, '100', ext_from=y0 if end == 0 else y1, right=end != 0, fs=7.5)
        if end == 0:
            dv(ax, -89, 0, y1+19, '89', ext_from=y1, right=True, fs=7.3)
            dh(ax, 0, by, -116, '66', ext_from=-100, above=False, fs=7.3)
            dh(ax, 0, sy, -132, '252', ext_from=-100, above=False, fs=7.3)
        else:
            dv(ax, -89, 0, y0-19, '89', ext_from=y0, right=False, fs=7.3)
            dh(ax, by, 1120, -116, '70.5', ext_from=-100, above=False, fs=7.3)
            dh(ax, sy, 1120, -132, '252', ext_from=-100, above=False, fs=7.3)
        outer = end == 0
        tx = by + 14 if outer else by - 14
        ax.text(tx, -48, f'2× M6 tapped (Ø5.0 tap drill)\nX = −71, −25;  Y = {by:g}', ha='left' if outer else 'right', va='center', fontsize=7.3, zorder=7)
        ax.text(sy + (8 if outer else -8), -76, 'M10 slot 11 × 24', ha='right' if outer else 'left', va='center', fontsize=7.0, zorder=7)
        lx = y0 + 32 if outer else y1 - 32
        ax.text(lx, -48, 'top edge:\nvertical leg', ha='center', va='center', fontsize=6.7, color='#333', zorder=7)

    for name, rect, y0, y1, bolts, title in [
        (F, [0.025, 0.355, 0.47, 0.225], 0, 282, [104, 132, 237, 267], 'FRONT LEFT — vertical leg, outside face'),
        (R, [0.515, 0.355, 0.47, 0.225], 838, 1120, [853, 883, 988, 1016], 'REAR LEFT — vertical leg, outside face'),
    ]:
        ax = fig.add_axes(rect); clean(ax); viewlabel(ax, title)
        msec(ax, name, -3, C)
        ax.plot([y0, y1], [25, 25], color='#c0392b', lw=0.4, ls=(0,(8,3,2,3)), zorder=2.5)
        ax.set_xlim(y0-48, y1+48); ax.set_ylim(-43, 72)
        for v in bolts:
            ax.plot([v, v], [-2, -15], color=DIM, lw=0.5, zorder=5)
            ax.text(v, -18, f'{v}', ha='center', va='top', fontsize=7.5, color=DIM)
        note(ax, (y0+y1)/2, -34, '4× Ø10.5 through — hole positions are machine Y coordinates, centre line Z = 25', fs=7.2, ha='center')
        dv(ax, 0, 48, y0-23, '48', ext_from=y0, fs=7.3)
        dv(ax, 0, 25, y1+20, '25', ext_from=y1, right=True, fs=7.3)
        pairs = [
            (bolts[:2], 'M10×85 — frame corner' if y0 == 0 else 'M10×80 — hold-down end'),
            (bolts[2:], 'M10×80 — hold-down end' if y0 == 0 else 'M10×85 — frame corner'),
        ]
        for pair, label in pairs:
            mid = (pair[0] + pair[1]) / 2
            # Centre the label over its bolt pair, keeping it inside the length of the part.
            lx = min(max(mid, y0 + 48), y1 - 48)
            ax.plot([lx, lx], [49, 53], color='#333', lw=0.5)
            ax.text(lx, 57, label, ha='center', va='center', fontsize=7.5)

    ax = fig.add_axes([0.025, 0.045, 0.25, 0.27]); clean(ax)
    viewlabel(ax, 'SECTION at Y = 40')
    m = PM[F]['mesh']
    sec = m.section(plane_origin=[0, 40, 0], plane_normal=[0, 1, 0])
    for e in sec.entities:
        pts = sec.vertices[e.points]
        ax.fill(pts[:, 0], pts[:, 2], fc=C, ec='k', lw=0.7)
    ax.set_xlim(-122, 30); ax.set_ylim(-23, 72)
    dh(ax, -100, 0, -13, '100 (full leg)', ext_from=0, above=False, fs=7.3)
    dv(ax, 0, 48, 14, '48', ext_from=0, right=True, fs=7.3)
    ld(ax, (-9, 9), (-78, 58), 'r10 root fillet', fs=7.3)
    note(ax, -70, -1+11, '6 thick', fs=7.0, ha='center', va='bottom')

    img, pr = render([{**PM[F], 'color': [190, 160, 110, 255]}], elev=34, azim=-125, width=1200)
    a2 = fig.add_axes([0.285, 0.045, 0.32, 0.27]); show_img(a2, img, pr)
    a2.set_title('ISOMETRIC — front-left combined angle', fontsize=8.2, fontweight='bold', loc='left', color=NAVY)

    tb = fig.add_axes([0.615, 0.05, 0.37, 0.28]); tb.axis('off')
    tb.add_patch(plt.Rectangle((0, 0), 1, 1, fc='#f4f6f9', ec='#c5ccd6', lw=0.6, transform=tb.transAxes))
    lines = [
        ('Making and fitting', True),
        ('• Cut 4 × 282. Grind only the 75 mm leg down to 48 mm.', False),
        ('• Drill 4 × Ø10.5 at Z = 25. Relieve the fillet toe locally', False),
        ('   so each washer sits flat (r13 at M10×85, r10.5 at M10×80).', False),
        ('• Tap 2 × M6 in the foot. BF12/BK12 sit directly on the foot,', False),
        ('   2 mm clear of the fillet; bottom stays flush at Z = 0.', False),
        ('• Cut M10 clamp slot 11 wide × 24 long along Y,', False),
        ('   centred at X = −89 (Y = 252 front, Y = 868 rear).', False),
        ('• Fit 4 × 44 mm 17.1×3.2 crush sleeves inside the Y tube', False),
        ('   per angle, one on every M10 bolt.', False),
    ]
    y = 0.95
    for t, bld in lines:
        tb.text(0.03, y, t, fontsize=8.5 if bld else 7.3, fontweight='bold' if bld else 'normal',
                color=NAVY if bld else '#111', va='top', transform=tb.transAxes)
        y -= 0.088
    return fig
