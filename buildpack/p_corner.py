import sys; sys.path.insert(0,'..'); sys.path.insert(0,'.')
from pages_common import *
from views import *
from dim import *

def page_corner(num, total):
    fig = new_page('Bolted Frame Corners — 4 Corners', 'Front-left corner drawn. P1 inside cleat (100×75×6 angle, 48 tall) + P3 outer cheek on the cross tube (75×50×6, own 75×6). Combined angle is the outer cheek on the Y tube.', num, total)

    # plan of corner
    ax = fig.add_axes([0.02, 0.46, 0.46, 0.43]); clean(ax)
    viewlabel(ax, 'PLAN — front-left corner from above')
    tubes = ['frame_Y_side_tube_left_50x50x3_L1120', 'frame_front_cross_tube_50x50x3_L920']
    fill(ax, outline(tubes, 'x', 'y'), fc='#e3e6ea')
    fill(ax, outline(['corner_front_left_P1_inside_cleat_100x75x6_angle_48mm'], 'x', 'y'), fc='#9fb4d8')
    fill(ax, outline(['corner_front_left_P3_X_tube_outer_cheek_6x50x75'], 'x', 'y'), fc='#8fb3a0')
    fill(ax, outline(['Y_screw_bracket_and_hold_down_left_front_100x75x6_angle'], 'x', 'y'), fc='#c9b28a')
    for nm in [n for n in PM if n.startswith('corner_front_left') and ('bolt' in n or 'sleeve' in n or 'washer' in n or 'nyloc' in n)]:
        fill(ax, outline([nm], 'x', 'y'), fc='#6b7078' if 'bolt' in nm else ('#d8b24a' if 'sleeve' in nm else '#a0a4aa'), lw=0.4)
    ax.set_xlim(-145, 225); ax.set_ylim(-60, 300)
    dh(ax, 50, 150, 200, '100', ext_from=150, fs=6.5)
    dh(ax, 54, 129, -40, '75', ext_from=-6, fs=6.5, above=False)
    dv(ax, 50, 150, 175, '100', ext_from=150, right=True)
    dv(ax, 0, 282, -113, '282', ext_from=-100, right=False)
    ld(ax, (90, 53), (90, 120), 'P1 inside cleat\n100×75×6 angle', fs=6.3, ha='left')
    ld(ax, (60, -8), (-60, -35), 'P3 cheek 6×50×75 (own 75×6)', fs=6.8, ha='center')
    ld(ax, (-40, 20), (-115, 60), 'Combined angle\n(outer cheek)', fs=6.3)
    ax.text(25, 205, 'Y tube', ha='center', va='center', fontsize=7.3, zorder=7)
    ld(ax, (170, 45), (170, -25), 'cross tube', fs=6.3, ha='center')

    # iso
    names = [n for n in PM if n.startswith('corner_front_left')] + ['Y_screw_bracket_and_hold_down_left_front_100x75x6_angle', 'hold_down_sleeves_left_front_19x2', 'hold_down_M10_fasteners_left_front']
    ps = [PM[n] for n in names]
    import trimesh
    for tn, bx in (('frame_Y_side_tube_left_50x50x3_L1120', (-1, 51, -1, 300, -1, 51)), ('frame_front_cross_tube_50x50x3_L920', (49, 200, -1, 51, -1, 51))):
        m = PM[tn]['mesh']
        # clip by intersecting with box
        b = trimesh.creation.box(extents=(bx[1]-bx[0], bx[3]-bx[2], bx[5]-bx[4]))
        b.apply_translation(((bx[0]+bx[1])/2, (bx[2]+bx[3])/2, (bx[4]+bx[5])/2))
        c = trimesh.boolean.intersection([m, b], engine='manifold')
        ps.append(dict(name=tn, mesh=c, color=PM[tn]['color']))
    img, pr = render(ps, elev=28, azim=-125, width=1400)
    a2 = fig.add_axes([0.50, 0.50, 0.48, 0.42]); show_img(a2, img, pr)
    a2.set_title('ISOMETRIC — front-left corner assembled', fontsize=8.2, fontweight='bold', loc='left', color=NAVY)

    # P1 drawings: two legs
    ax = fig.add_axes([0.02, 0.05, 0.30, 0.38]); clean(ax)
    viewlabel(ax, 'P1 INSIDE CLEAT — leg on Y tube (4 off)')
    fill(ax, outline(['corner_front_left_P1_inside_cleat_100x75x6_angle_48mm'], 'y', 'z', (50, 56), 'x'), fc='#9fb4d8')
    ax.set_xlim(20, 190); ax.set_ylim(-40, 90)
    chain_h(ax, [50, 104, 132, 150], -18, ext_from=1, fs=6, above=False)
    dh(ax, 50, 150, -34, '100', ext_from=1, fs=6.5, above=False)
    dv(ax, 1, 49, 35, '48', ext_from=50)
    dv(ax, 1, 25, 165, '24', ext_from=150, right=True)
    ld(ax, (104, 25), (60, 72), '2× Ø10.5', fs=6.3)

    ax = fig.add_axes([0.33, 0.05, 0.30, 0.38]); clean(ax)
    viewlabel(ax, 'P1 INSIDE CLEAT — leg on cross tube')
    fill(ax, outline(['corner_front_left_P1_inside_cleat_100x75x6_angle_48mm'], 'x', 'z', (50, 56), 'y'), fc='#9fb4d8')
    ax.set_xlim(25, 165); ax.set_ylim(-40, 90)
    chain_h(ax, [50, 76, 108, 125], -18, ext_from=1, fs=6, above=False)
    dh(ax, 50, 125, -34, '75', ext_from=1, fs=6.5, above=False)
    dv(ax, 1, 49, 38, '48', ext_from=50)
    ld(ax, (108, 25), (112, 72), '2× Ø10.5', fs=6.3)

    ax = fig.add_axes([0.64, 0.05, 0.34, 0.38]); clean(ax)
    viewlabel(ax, 'P3 OUTER CHEEK on cross tube (4 off)')
    fill(ax, outline(['corner_front_left_P3_X_tube_outer_cheek_6x50x75'], 'x', 'z'), fc='#8fb3a0')
    ax.set_xlim(20, 175); ax.set_ylim(-40, 90)
    chain_h(ax, [54, 76, 108, 129], -18, ext_from=0, fs=6, above=False)
    dh(ax, 54, 129, -34, '75', ext_from=0, fs=6.5, above=False)
    dv(ax, 0, 50, 40, '50', ext_from=54)
    dv(ax, 0, 25, 140, '25', ext_from=129, right=True)
    ld(ax, (76, 25), (60, 72), '2× Ø10.5', fs=6.3)
    note(ax, 150, 80, '6 thick', fs=6.5, ha='right')
    return fig
