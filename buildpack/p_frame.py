import sys; sys.path.insert(0,'..'); sys.path.insert(0,'.')
from pages_common import *
from views import *
from dim import *

YRAIL = [80 + 60*i for i in range(17)]
YSIDE = [104, 132, 237, 267, 853, 883, 988, 1016]

def page_frame(num, total):
    fig = new_page('Frame — 50×50×3 SHS Tubes and Hole Positions', 'Plan of the bolted frame, side view of a Y tube, front view of a cross tube. Hole positions are the same on left/right and front/rear.', num, total)

    # ---- plan
    ax = fig.add_axes([0.03, 0.40, 0.50, 0.51]); clean(ax)
    viewlabel(ax, 'PLAN — frame from above (X →, Y ↑)')
    names = ['frame_Y_side_tube_left_50x50x3_L1120','frame_Y_side_tube_right_50x50x3_L1120','frame_front_cross_tube_50x50x3_L920','frame_rear_cross_tube_50x50x3_L920']
    fill(ax, outline(names, 'x', 'y'), fc='#c9ced6')
    fill(ax, outline(['Y_rail_internal_backing_strip_left_25x6_steel','Y_rail_internal_backing_strip_right_25x6_steel'], 'x', 'y'), fc='#d9c39a')
    for x in (25, 995):
        for y in YRAIL:
            ax.add_patch(plt.Circle((x, y), 2.75, fc='white', ec='k', lw=0.4, zorder=3))
    # side holes shown as hidden marks on plan
    for y in YSIDE:
        for x in (25, 995):
            ax.plot([x-5.25, x+5.25], [y, y], color='#0b3d91', lw=0.6, zorder=4)
    for x in (76, 108, 912, 944):
        for y in (25, 1095):
            ax.plot([x, x], [y-5.25, y+5.25], color='#0b3d91', lw=0.6, zorder=4)
    ax.set_xlim(-420, 1210); ax.set_ylim(-150, 1290)
    dh(ax, 0, 1020, -95, '1020', ext_from=0)
    dh(ax, 50, 970, 560, '920 inside', fs=6.5)
    dv(ax, 0, 1120, -120, '1120', ext_from=0)
    dv(ax, 50, 1070, 1100, '1020 inside', ext_from=1020, right=True)
    ld(ax, (25, 500), (-185, 560), 'Y rail holes Ø5.5\n17× per side, pitch 60\nfrom Y = 80', fs=6.3)
    ld(ax, (25, 300), (-185, 250), 'Backing strip 25×6\ninside tube (tan)', fs=6.3)
    ld(ax, (995, 883), (1040, 760), 'Blue ticks: Ø10.5 M10\nthrough-holes in side walls', fs=6.3)
    ld(ax, (76, 25), (-185, -20), 'Cross tube: Ø10.5 at\nX = 76, 108, 912, 944', fs=6.3)
    note(ax, 510, 1180, 'REAR', fs=7, ha='center', weight='bold', color='#555')
    note(ax, 510, -30, 'FRONT', fs=7, ha='center', weight='bold', color='#555')

    # ---- Y tube side view (outside face)
    ax = fig.add_axes([0.55, 0.66, 0.43, 0.25]); clean(ax)
    viewlabel(ax, 'Y SIDE TUBE — outside face. Numbers below = from front end')
    fill(ax, outline(['frame_Y_side_tube_left_50x50x3_L1120'], 'y', 'z', (-1, 3), 'x'), fc='#c9ced6')
    ax.set_xlim(-60, 1300); ax.set_ylim(-150, 150)
    for i, y in enumerate(YSIDE):
        ax.plot([y, y], [0, -22 if i % 2 == 0 else -62], color=DIM, lw=0.35, zorder=5)
        ax.text(y, -26 if i % 2 == 0 else -66, str(y), rotation=90, ha='center', va='top', fontsize=6, color=DIM, zorder=6)
    dh(ax, 0, 1120, -112, '1120', ext_from=0, fs=6.5, above=False)
    dv(ax, 0, 50, -35, '50', ext_from=0)
    dv(ax, 0, 25, 1150, '25', ext_from=1120, right=True)
    ld(ax, (237, 30), (420, 80), '8× Ø10.5 through both side walls, Z = 25 (M10 bolts + 17.1×3.2 sleeves)', fs=6.3)

    # ---- Y tube top view
    ax = fig.add_axes([0.55, 0.37, 0.43, 0.24]); clean(ax)
    viewlabel(ax, 'Y SIDE TUBE — top face, rail holes')
    fill(ax, outline(['frame_Y_side_tube_left_50x50x3_L1120'], 'y', 'x', (47, 50), 'z'), fc='#c9ced6')
    ax.set_xlim(-60, 1300); ax.set_ylim(-110, 140)
    chain_h(ax, [0, 80, 1040, 1120], -40, ext_from=0, fs=6, above=False)
    dh(ax, 80, 140, 95, '60 pitch', ext_from=50, fs=6)
    ld(ax, (500, 25), (520, 100), '17× Ø5.5 clearance, X = 25 (rail centre), Y = 80, 140 … 1040', fs=6.3)
    dv(ax, 0, 50, -35, '50', ext_from=0)

    # ---- cross tube front
    ax = fig.add_axes([0.55, 0.06, 0.43, 0.25]); clean(ax)
    viewlabel(ax, 'FRONT CROSS TUBE — front face (rear tube same)')
    fill(ax, outline(['frame_front_cross_tube_50x50x3_L920'], 'x', 'z', (-1, 3), 'y'), fc='#c9ced6')
    ax.set_xlim(-60, 1300); ax.set_ylim(-110, 140)
    for x, lab in ((50, '50'), (76, '76'), (108, '108'), (912, '912'), (944, '944'), (970, '970')):
        ax.plot([x, x], [0, -30], color=DIM, lw=0.35, zorder=5)
        ax.text(x, -34, lab, rotation=90, ha='center', va='top', fontsize=6, color=DIM, zorder=6)
    note(ax, 510, -40, 'positions from X = 0 (left outer face)', fs=5.8, ha='center', va='top')
    dh(ax, 50, 970, -92, '920', ext_from=0, fs=6.5, above=False)
    dv(ax, 0, 50, 15, '50', ext_from=50)
    ld(ax, (108, 25), (200, 110), '4× Ø10.5 through both walls, Z = 25. Tube sits between the Y tubes (X = 50 … 970)', fs=6.3)

    # notes bottom left
    tb = fig.add_axes([0.03, 0.05, 0.50, 0.32]); tb.axis('off')
    tb.add_patch(plt.Rectangle((0, 0), 1, 1, fc='#f4f6f9', ec='#c5ccd6', lw=0.6, transform=tb.transAxes))
    lines = [
        ('Drilling notes', True),
        ('• Cut 2× Y tubes 1120 and 2× cross tubes 920. Cut ends square — the corners', False),
        ('   are located by the tube ends butting against each other.', False),
        ('• Side-wall holes Ø10.5 go right through both walls of the tube, on the', False),
        ('   centre line Z = 25. Put a 17.1×3.2 sleeve (44 long) inside at each hole.', False),
        ('• Y tube side holes, from the front end. Front combined angle: 104, 132, 237,', False),
        ('   267. Rear combined angle: 853, 883, 988, 1016.', False),
        ('• Top-face rail holes Ø5.5 are clearance only; the M5 thread is in the', False),
        ('   25×6 backing strip inside the tube.', False),
        ('• Drill the strips and tubes together or from one template so the 17 holes', False),
        ('   line up (see backing-strip page).', False),
    ]
    y = 0.95
    for t, b in lines:
        tb.text(0.025, y, t, fontsize=7.2, va='top', fontweight='bold' if b else 'normal', color=NAVY if b else '#111', transform=tb.transAxes)
        y -= 0.088
    return fig
