import sys; sys.path.insert(0,'..'); sys.path.insert(0,'.')
from pages_common import *
from views import *
from dim import *

def sec(ax, name, y, fc='#aeb6c2'):
    m = PM[name]['mesh']
    s = m.section(plane_origin=[0, y, 0], plane_normal=[0, 1, 0])
    for e in s.entities:
        pts = s.vertices[e.points]
        ax.plot(pts[:, 0], pts[:, 2], color='k', lw=0.8, zorder=3)
    return s

def page_upright(num, total):
    fig = new_page('Gantry A Uprights — 100×100×8 Angle (2 off)', 'Left upright drawn. Right upright is mirrored and has the BK12 window. Length 270 (Y = 395 … 665).', num, total)

    # plan of foot
    ax = fig.add_axes([0.02, 0.50, 0.47, 0.42]); clean(ax)
    viewlabel(ax, 'PLAN — left upright from above (foot holes)')
    fill(ax, outline(['gantry_monolithic_upright_left_100x100x8_angle'], 'y', 'x'), fc='#aeb6c2')
    ax.set_xlim(320, 770); ax.set_ylim(-70, 140)
    dh(ax, 395, 665, 118, '270', ext_from=92)
    for i, y in enumerate([395, 425.5, 443.5, 461.5, 598.5, 616.5, 634.5, 654, 665]):
        ax.plot([y, y], [-8, -16 if i % 2 == 0 else -32], color=DIM, lw=0.35, zorder=5)
        ax.text(y, -17 if i % 2 == 0 else -33, f'{y:g}', rotation=90, ha='center', va='top', fontsize=5.6, color=DIM, zorder=6)
    dv(ax, -8, 52, 345, '60', ext_from=395)
    dv(ax, -8, 92, 735, '100', ext_from=665, right=True)
    dv(ax, 9, 41, 700, '32', ext_from=665, right=True, fs=6)
    note(ax, 322, 128, '8× Ø5.5 Y-block holes, X = 9 and 41', fs=6.2, va='center')
    ld(ax, (654, 58), (690, 105), '2× Ø8.5 M8\nshear stop', fs=6.2)
    note(ax, 322, -66, 'Front part of foot trimmed to X = 52 (Y = 395 … 591.5) for X travel. Numbers below: machine Y.', fs=5.8, va='bottom')
    note(ax, 560, 70, 'rear 4 holes counterbored Ø9.4 × 4.5 deep from top', fs=5.8, ha='center')

    # outside elevation
    ax = fig.add_axes([0.51, 0.50, 0.47, 0.42]); clean(ax)
    viewlabel(ax, 'OUTSIDE ELEVATION — left upright vertical leg')
    fill(ax, outline(['gantry_monolithic_upright_left_100x100x8_angle'], 'y', 'z', (-8, 0), 'x'), fc='#aeb6c2')
    ax.set_xlim(340, 760); ax.set_ylim(40, 225)
    dh(ax, 395, 665, 200, '270', ext_from=180)
    chain_h(ax, [395, 506, 532, 608.5, 630.5, 665], 62, ext_from=80, fs=5.4, above=False)
    dv(ax, 80, 180, 365, '100', ext_from=395)
    dv(ax, 108, 138, 700, '30', ext_from=665, right=True, fs=6)
    dv(ax, 114, 162, 730, '48', ext_from=665, right=True, fs=6)
    ld(ax, (506, 138), (420, 190), '4× Ø8.5 M8 outrigger bolts', fs=6.2)
    ld(ax, (630.5, 162), (640, 190), '4× Ø10.5 M10 tie rods\nY = 608.5, 630.5; Z = 114, 162', fs=6.2)

    # right outside with window
    ax = fig.add_axes([0.02, 0.06, 0.40, 0.38]); clean(ax)
    viewlabel(ax, 'RIGHT UPRIGHT — outside elevation, BK12 window')
    g = outline(['gantry_monolithic_upright_right_100x100x8_angle'], 'y', 'z', (1020, 1028), 'x')
    fill(ax, g, fc='#aeb6c2')
    ax.set_xlim(370, 700); ax.set_ylim(60, 205)
    dh(ax, 546.5, 593.5, 190, '47', ext_from=170, fs=6)
    dv(ax, 106, 170, 385, '64', ext_from=546.5, fs=6)
    ld(ax, (570, 138), (600, 100), 'window Y = 546.5 … 593.5\nZ = 106 … 170\n(right side only)', fs=6.2)
    chain_h(ax, [395, 546.5, 593.5, 665], 68, ext_from=80, fs=5.6, above=False)

    # sections
    ax = fig.add_axes([0.44, 0.06, 0.26, 0.38]); clean(ax)
    viewlabel(ax, 'SECTION at Y = 450 (front)')
    sec(ax, 'gantry_monolithic_upright_left_100x100x8_angle', 450)
    ax.set_aspect('equal')
    ax.set_xlim(-30, 80); ax.set_ylim(60, 200)
    dh(ax, -8, 52, 70, '60', ext_from=80, above=False)
    dv(ax, 80, 180, -22, '100', ext_from=-8)
    ld(ax, (12, 92), (30, 120), 'r12 root fillet', fs=6.0)
    note(ax, 25, 84, '8 thick', fs=6)

    ax = fig.add_axes([0.71, 0.06, 0.27, 0.38]); clean(ax)
    viewlabel(ax, 'SECTION at Y = 600 (beam seat)')
    sec(ax, 'gantry_monolithic_upright_left_100x100x8_angle', 600)
    ax.set_aspect('equal')
    ax.set_xlim(-30, 115); ax.set_ylim(60, 200)
    dh(ax, -8, 92, 70, '100', ext_from=80, above=False)
    ld(ax, (6, 94), (30, 125), 'root fillet relieved square\nX = 0 … 13, Z = 88 … 101\nY = 571.5 … 643 (71.5 long)', fs=6.0)
    ld(ax, (41, 85), (60, 100), 'rear Y-block hole\ncounterbore', fs=5.8)
    return fig
