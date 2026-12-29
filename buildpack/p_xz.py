import sys; sys.path.insert(0,'..'); sys.path.insert(0,'.')
from pages_common import *
from views import *
from dim import *

def page_carriage(num, total):
    fig = new_page('Steel X Carriage Angles, Tube Sleeves and Y-Nut Drive Sleeves', 'Two own 100×75×6 angles (230 long) replace the 100×10 bars; three own 75×6 vertical bars on the front. All dimensions at the X home position.', num, total)

    ax = fig.add_axes([0.02, 0.06, 0.46, 0.85]); clean(ax)
    viewlabel(ax, 'X CARRIAGE — front face')
    for n in ('X_carriage_horizontal_lower_100x75x6_angle', 'X_carriage_horizontal_upper_100x75x6_angle'):
        fill(ax, outline([n], 'x', 'z'), fc='#dfe3e8', zorder=2)
    for n in ('X_carriage_vertical_left_75x6_steel', 'X_carriage_vertical_right_75x6_steel', 'X_carriage_vertical_center_75x6_steel',
              'X_carriage_vertical_left_75x6_lower_extension', 'X_carriage_vertical_right_75x6_lower_extension'):
        fill(ax, outline([n], 'x', 'z'), fc='#c4cdd8', zorder=3)
    ax.set_xlim(300, 745); ax.set_ylim(-5, 500)
    dh(ax, 395, 625, -1, '230', ext_from=2, above=False)
    ld(ax, (585, 25), (635, 25), '75×6×49 lower extensions\n69 wide; outer 6 mm removed\nZ = 2 … 51', fs=6.0)
    dv(ax, 2, 51, 378, '49', ext_from=401)
    dh(ax, 472.5, 547.5, 474, '75', ext_from=458)
    dv(ax, 51, 151, 378, '100', ext_from=395)
    dv(ax, 153, 253, 378, '100', ext_from=395)
    dv(ax, 51, 458, 344, '407')
    note(ax, 510, 440, '70×8 spine', fs=6.5, ha='center', color='#333', zorder=6) if False else None
    ld(ax, (510, 430), (565, 445), 'centre spine 75×6×407 (own)', fs=6.2)
    ld(ax, (418, 192), (352, 350), 'X blocks: 16× Ø5.5\nall 16 M5×30 low-head\nthrough 75×6 + 6 angle + 15 sleeve\ncbore Ø9.2 × 3.5', fs=6.2, ha='left')
    ld(ax, (570, 213.5), (632, 330), 'Z rails on front of\n75×6 verticals: 8× M4×16\ntapped, holes 4 mm lower\nZ = 33.5, 93.5, 153.5, 213.5', fs=6.2)
    ld(ax, (530, 145), (585, 118), '', fs=6) if False else None
    ld(ax, (530, 119), (640, 116), 'X nut rotated 90°\n4× Ø5.5\nX=490, 530\nZ=119, 143', fs=5.8)
    ld(ax, (533, 371.5), (565, 390), '4× Ø6.5 for M6\nZ BF12 / BK12', fs=6.2)
    ld(ax, (594, 214), (632, 265), '8× M5 tie bolts\nØ5.5, cbore 3.5 deep', fs=6.2)
    ld(ax, (610, 154), (635, 185), '2 mm gap\nZ=151 … 153', fs=6.2)
    note(ax, 407, 80, '', fs=6)

    ax = fig.add_axes([0.485, 0.55, 0.20, 0.36]); clean(ax)
    viewlabel(ax, 'SECTION — angle, side view')
    for n in ('X_carriage_horizontal_lower_100x75x6_angle', 'X_carriage_horizontal_upper_100x75x6_angle'):
        m = PM[n]['mesh']
        s = m.section(plane_origin=[436, 0, 0], plane_normal=[1, 0, 0])
        if s is not None:
            for e in s.discrete:
                ax.fill(e[:, 1], e[:, 2], fc='#e8a050', ec='black', lw=0.7, zorder=2)
    for n in ('X_carriage_vertical_left_75x6_steel',):
        m = PM[n]['mesh']
        s = m.section(plane_origin=[436, 0, 0], plane_normal=[1, 0, 0])
        if s is not None:
            for e in s.discrete:
                ax.fill(e[:, 1], e[:, 2], fc='#7fa0c8', ec='black', lw=0.7, zorder=3)
    for n in ('gantry_beam_100x50x2_L1020_existing_stock',):
        m = PM[n]['mesh']
        s = m.section(plane_origin=[436, 0, 0], plane_normal=[1, 0, 0])
        if s is not None:
            for e in s.discrete:
                ax.plot(e[:, 1], e[:, 2], color='#555', lw=0.7, zorder=2)
    ax.set_aspect('equal')
    ax.set_xlim(525, 650); ax.set_ylim(35, 270)
    note(ax, 585, 225, '75 return legs\npoint back', fs=5.6, va='top', ha='center')
    note(ax, 600, 136, 'beam', fs=6, ha='center')
    note(ax, 527, 40, 'orange: own 100×75×6 angle, 6 thick', fs=5.6, va='bottom')

    ax = fig.add_axes([0.75, 0.55, 0.23, 0.36]); clean(ax)
    viewlabel(ax, 'Y-NUT DRIVE SLEEVES — 8 off, 19×2 tube × 29')
    fill(ax, outline(['Y_nut_drive_spacer_left_4x_29mm_sleeves_19x2_tube'], 'y', 'x'), fc='#d8c27a')
    ax.set_xlim(480, 565); ax.set_ylim(-95, -5)
    dh(ax, 501, 541, -12, '40', ext_from=-22)
    dv(ax, -74, -22, 490, '52', ext_from=501)
    note(ax, 521, -48, '4 sleeves per side\nØ19.05 × Ø15.05 × 29\nbolt pattern unchanged', fs=6.0, ha='center')

    prefixes=('X_carriage_horizontal','X_carriage_vertical','X_carriage_spacer_sleeves')
    colors={}
    ps=[]
    for n,p in PM.items():
        if n.startswith(prefixes):
            ps.append(p)
            if 'vertical' in n: colors[n]=[70,120,170,255]
            elif 'horizontal' in n: colors[n]=[155,163,174,255]
            else: colors[n]=[205,145,65,255]
    img, pr = render(ps, elev=20, azim=-55, width=1400, colors=colors)
    a = fig.add_axes([0.50, 0.06, 0.48, 0.44]); show_img(a, img, pr)
    a.set_title('ISOMETRIC — steel X carriage only (angles + 16 sleeves)', fontsize=8, fontweight='bold', loc='left', color=NAVY)
    return fig

def page_z(num, total):
    fig = new_page('Z Slide B — Two 100×75×6 Angles on the Z Blocks, Router Strap and Laser Bracket',
                   'Z rails fixed on the X carriage and lowered 100 mm; the 4 Z blocks ride with the slide. Two own 100×75×6 angles, 250 mm long, bolted to the blocks. No purchased router mount.', num, total)
    from matplotlib.patches import Polygon as MPoly
    import trimesh

    # ---------- isometric of the X carriage + Z slide
    keep = ('X_carriage_', 'Z_', 'router_', 'laser_')
    ps = [p for n, p in PM.items() if n.startswith(keep)]
    colors = {}
    for p in ps:
        n = p['name']
        if n.startswith('Z_slide_angle'): colors[n] = [222, 184, 60, 255]
        elif n.startswith(('Z_router_strap_75', 'Z_lower_tie_75', 'Z_upper_tie_nut')): colors[n] = [190, 140, 50, 255]
        elif n.startswith('laser_bracket_compact'): colors[n] = [75, 125, 180, 255]
    img, pr = render(ps, elev=20, azim=-125, width=1600, colors=colors)
    ax = fig.add_axes([0.02, 0.10, 0.39, 0.78]); show_img(ax, img, pr)
    ax.set_title('ISOMETRIC — X carriage, Z slide B, router and laser', fontsize=8.2, fontweight='bold', loc='left', color=NAVY)

    # ---------- top section through the router body (Z = 170)
    ax = fig.add_axes([0.42, 0.50, 0.56, 0.40]); clean(ax)
    viewlabel(ax, 'TOP SECTION at Z = 190 (looking down)')
    style = [
        (('X_carriage_horizontal', 'X_carriage_vertical'), '#c4cdd8'),
        (('Z_HGR15_rail',), '#e8eaee'),
        (('Z_HGH15CA_block',), '#8d97a5'),
        (('Z_slide_angle',), '#e6c34a'),
        (('Z_router_strap_75',), '#c89a3c'),
        (('router_body',), '#3d7fbf'),
        (('Z_SFU1605_ballscrew',), '#cfd3d8'),
        (('laser_bracket_compact',), '#5a86b8'),
        (('laser_module_5W',), '#555560'),
    ]
    for prefixes, fc in style:
        for n, p in PM.items():
            if not n.startswith(prefixes) or 'bolt' in n:
                continue
            sec = p['mesh'].section(plane_origin=[0, 0, 190.0], plane_normal=[0, 0, 1])
            if sec is None:
                continue
            for loop in sec.discrete:
                ax.add_patch(MPoly(loop[:, :2], closed=True, fc=fc, ec='black', lw=0.5, zorder=3))
    ax.set_aspect('equal')
    ax.set_xlim(330, 700); ax.set_ylim(375, 585)
    dh(ax, 450, 570, 560, '120', ext_from=546.5)
    dh(ax, 477.5, 542.5, 388, '65', ext_from=399, above=False)
    ld(ax, (440, 503.5), (420, 480), '75 back leg\non Z blocks', fs=6.0, ha='right')
    ld(ax, (474.5, 450), (410, 435), 'forward leg\n(100 nom.)', fs=6.0, ha='right')
    ld(ax, (551, 435), (565, 435), '75×6 front strap\n+ bent ears', fs=6.0)
    ld(ax, (570, 528.5), (600, 575), 'Z rail on carriage vertical', fs=6.0)
    ax.text(510, 437.5, 'router Ø65', fontsize=6.5, ha='center', va='center', color='white', zorder=8)

    # ---------- front view
    ax = fig.add_axes([0.42, 0.045, 0.27, 0.42]); clean(ax)
    viewlabel(ax, 'FRONT VIEW (home; upper spine omitted)')
    for n in ('X_carriage_vertical_left_75x6_steel', 'X_carriage_vertical_right_75x6_steel', 'X_carriage_vertical_center_75x6_steel',
              'X_carriage_vertical_left_75x6_lower_extension', 'X_carriage_vertical_right_75x6_lower_extension'):
        fill(ax, outline([n], 'x', 'z'), fc='#c4cdd8', zorder=2)
    for n in ('Z_slide_angle_left_100x75x6_250mm', 'Z_slide_angle_right_100x75x6_250mm'):
        fill(ax, outline([n], 'x', 'z'), fc='#e6c34a', zorder=3)
    for n in ('Z_router_strap_75x6_front_bent_ears',):
        fill(ax, outline([n], 'x', 'z'), fc='#c89a3c', zorder=4)
    for n in ('router_body_65mm_palm_router',):
        fill(ax, outline([n], 'x', 'z'), fc='#3d7fbf', zorder=3)
    ax.set_xlim(365, 665); ax.set_ylim(-15, 365)
    # The carriage spine (page 9) continues above this view; mask it cleanly.
    for patch in list(ax.patches):
        patch.set_clip_on(True)
        patch.set_clip_path(plt.Rectangle((365, -15), 300, 380, transform=ax.transData))

    dv(ax, 100, 350, 380, '250', ext_from=402.5)
    dv(ax, 2, 51, 640, '49', ext_from=625)
    ld(ax, (435, 20), (478, 25), 'lower extensions', fs=5.8)

    txt = [
        'Two own 100×75×6 angles, 250 mm long',
        '(Z 100…350 at home; Z 0 at full plunge).',
        '75 mm back legs run outward, bolted to the\n4 front-facing HGH15CA Z blocks:',
        '8× M4×12 outer + 8× M4×10 low-head inner.',
        '100 mm legs point forward, one each side',
        'of the router, 65 mm apart; full 100 mm long.',
        '75×6 front strap (38 wide), 90° bent ears,',
        'clamps the router: 4× M5×12 from outside.',
        'Lower tie 75×6 (20 wide) behind the router;',
        'upper tie 75×6 (46 wide) holds the Z nut housing.',
        'Z rails 250 mm, 120 mm apart, on the carriage',
        'verticals: 8× M4×16 tapped, holes 4 mm lower',
        'than centred so they clear the X-block M5 bolts.',
        'Two 75×6 lower extensions (49 long, 69 wide)',
        'back the rails down to Z 2; outer 6 mm removed',
        'to clear the hold-down bolts.',
        'Laser bracket: one 100 mm piece of own',
        '100×75×6, bolted to the left back leg (3× M5×10).',
        'Bit at Y 441.5 (v6.1, +4). At the bit, 100 N:',
        'X 0.0027, Y 0.037, Z 0.0111 mm.',
    ]
    txt = [line for t in txt for line in t.split('\n')]
    txt[-1] = 'X 0.0031, Y 0.0340, Z 0.0105 mm.'
    fig.text(0.705, 0.465, 'NOTES', fontsize=8, fontweight='bold', color=NAVY, va='top')
    for i, t in enumerate(txt):
        fig.text(0.705, 0.440 - i * 0.0178, t, fontsize=6.4, va='top')
    return fig
