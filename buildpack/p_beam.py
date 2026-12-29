import sys; sys.path.insert(0,'..'); sys.path.insert(0,'.')
from pages_common import *
from views import *
from dim import *

def page_outrig(num, total):
    fig = new_page('Y-Nut Outriggers, Rear Shear Stops and Gantry Beam', 'Outrigger: 100×75×6 angle, 52 long, 2 off. Shear stop: 72 × 22 × 8 block, 2 off. Beam: 100×50×2 RHS, 1020 long.', num, total)

    ax = fig.add_axes([0.02, 0.52, 0.30, 0.40]); clean(ax)
    viewlabel(ax, 'OUTRIGGER — plan of horizontal leg')
    fill(ax, outline(['gantry_Y_nut_outrigger_left_100x75x6_angle'], 'y', 'x'), fc='#c9a36a')
    ax.set_xlim(455, 585); ax.set_ylim(-110, 30)
    dh(ax, 493, 545, 12, '52', ext_from=-8)
    chain_h(ax, [493, 509, 533, 545], -98, ext_from=-80, fs=6, above=False)
    dv(ax, -80, -8, 470, '72', ext_from=493)
    dv(ax, -68, -28, 565, '40', ext_from=545, right=True, fs=6)
    ld(ax, (509, -68), (520, -90), '4× Ø5.5 for M5×42\nY-nut drive bolts', fs=6.0)

    ax = fig.add_axes([0.34, 0.52, 0.30, 0.40]); clean(ax)
    viewlabel(ax, 'OUTRIGGER — vertical leg, outside face')
    fill(ax, outline(['gantry_Y_nut_outrigger_left_100x75x6_angle'], 'y', 'z', (-14, -8), 'x'), fc='#c9a36a')
    ax.set_xlim(470, 575); ax.set_ylim(55, 185)
    chain_h(ax, [493, 506, 532, 545], 66, ext_from=80, fs=6, above=False)
    dv(ax, 80, 155, 480, '75', ext_from=493)
    dv(ax, 108, 138, 558, '30', ext_from=545, right=True, fs=6)
    ld(ax, (532, 138), (540, 168), '4× Ø8.5', fs=6.2)

    # iso outrigger + upright
    ps = [PM[n] for n in PM if n.startswith('gantry_monolithic_upright_left') or n.startswith('gantry_Y_nut_outrigger_left') or n.startswith('gantry_rear_shear_stop_left') or n.startswith('gantry_outrigger_4x_M8_bolts_left') or n.startswith('gantry_rear_shear_stop_M8_bolts_left')]
    img, pr = render(ps, elev=24, azim=-140, width=1200)
    a = fig.add_axes([0.66, 0.52, 0.32, 0.40]); show_img(a, img, pr)
    a.set_title('ISOMETRIC — left upright + outrigger + shear stop', fontsize=8, fontweight='bold', loc='left', color=NAVY)

    # shear stop
    ax = fig.add_axes([0.02, 0.07, 0.28, 0.38]); clean(ax)
    viewlabel(ax, 'REAR SHEAR STOP — top view (2 off)')
    fill(ax, outline(['gantry_rear_shear_stop_left_steel'], 'x', 'y'), fc='#b7bcc4')
    ax.set_xlim(-5, 115); ax.set_ylim(625, 690)
    dh(ax, 16, 88, 675, '72', ext_from=663.5)
    dv(ax, 641.5, 663.5, 100, '22', ext_from=88, right=True)
    chain_h(ax, [16, 58, 80, 88], 632, ext_from=641.5, fs=6, above=False)
    ld(ax, (58, 654), (5, 684), '2× Ø8.5', fs=6.2)
    note(ax, 55, 628, '8 thick (model). Sits on the foot behind the beam, Y = 641.5 … 663.5', fs=5.8, ha='center', va='top')

    # beam front
    ax = fig.add_axes([0.32, 0.25, 0.66, 0.22]); clean(ax)
    viewlabel(ax, 'GANTRY BEAM — front face (rails side)')
    fill(ax, outline(['gantry_beam_100x50x2_L1020_existing_stock'], 'x', 'z', (591.5, 593.5), 'y'), fc='#8d939c')
    ax.set_xlim(-60, 1100); ax.set_ylim(40, 240)
    dh(ax, 0, 1020, 60, '1020', ext_from=88, above=False)
    dv(ax, 88, 188, -35, '100', ext_from=0)
    ld(ax, (30, 178), (60, 222), '34× Ø5.5 X-rail holes: X = 30, 90 … 990, Z = 98 and 178', fs=6.2)
    ld(ax, (16, 115), (150, 222), '4× Ø6.5: X = 16 (BF12) and 999.5 (BK12), Z = 115 and 161', fs=6.2)

    # beam end section showing tie rods
    ax = fig.add_axes([0.34, 0.05, 0.30, 0.18]); clean(ax)
    viewlabel(ax, 'BEAM END — tie-rod positions (rods pass through, no wall holes)')
    m = PM['gantry_beam_100x50x2_L1020_existing_stock']['mesh']
    s = m.section(plane_origin=[510, 0, 0], plane_normal=[1, 0, 0])
    for e in s.entities:
        pts = s.vertices[e.points]
        ax.plot(pts[:, 1], pts[:, 2], 'k-', lw=0.8)
    for yy in (608.5, 630.5):
        for zz in (114, 162):
            ax.add_patch(plt.Circle((yy, zz), 5.0, fc='#cfc9a0', ec='k', lw=0.5))
    ax.set_xlim(560, 700); ax.set_ylim(60, 215)
    ax.set_aspect('equal')
    dh(ax, 591.5, 641.5, 196, '50', ext_from=188, fs=6)
    dv(ax, 88, 188, 572, '100', ext_from=591.5, fs=6)
    note(ax, 652, 150, '4 rods Ø10 at\nY = 608.5, 630.5\nZ = 114, 162\n(22 apart, 48 apart)', fs=5.6, va='center')
    note(ax, 616.5, 80, 'beam wall 2 thick', fs=5.6, ha='center')
    return fig
