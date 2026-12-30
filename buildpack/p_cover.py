import sys, json, os; sys.path.insert(0,'..'); sys.path.insert(0,'.')
from pages_common import *
from views import *
from dim import *
from raster import render_ortho, project_point

def page_cover(num, total):
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'geometry-check-report.json')) as fh:
        report = json.load(fh)
    fig = new_page('Open-Bottom Sit-on-Top CNC Router — Build Pack', 'v6.3 audited bolted rebuild · lowered Y-nut outriggers · 200 mm Z slide B on HGR20/HGH20CA · low slotted removable laser · gantry option A: 100×75×6 uprights + 4× M8 tie rods', num, total)
    parts = [p for p in PARTS if p['group'] != 'reference']
    img, proj = render(parts, elev=27, azim=-125, width=2200)
    ax = fig.add_axes([0.01, 0.20, 0.70, 0.72])
    P = show_img(ax, img, proj)
    ax.set_title(f'Isometric view of the assembled machine ({len(PARTS)} parts, 1:1 model)', fontsize=9, loc='left', color=NAVY)

    # specs panel
    sp = fig.add_axes([0.715, 0.215, 0.27, 0.705]); sp.axis('off')
    sp.add_patch(plt.Rectangle((0, 0), 1, 1, fc='#f4f6f9', ec='#c5ccd6', lw=0.7, transform=sp.transAxes))
    rows = [
        ('KEY SPECIFICATIONS', None),
        ('Frame outer size', '1020 × 1120 × 50'),
        ('Frame section', '50×50×3 SHS, bolted'),
        ('Inside opening', '920 × 1020'),
        ('Usable travel X', '682.0'),
        ('Usable travel Y', '738.5'),
        ('Usable travel Z', f"{report['usable_travel_mm']['Z_total']:.1f}"),
        ('Bit tip, home → plunge', f"+{report['usable_travel_mm']['bit_tip_home_Z']:.1f} → {report['usable_travel_mm']['bit_tip_min_Z']:.1f}"),
        ('Under-gantry clearance', f"{report['under_gantry_clearance_mm']:.1f}"),
        ('Max height (Z)', f"{report['machine_bbox_mm']['max'][2]:g}"),
        ('Total mass', f"{report['mass_kg']['total']:.2f} kg"),
        ('Gantry group mass', f"{report['mass_kg']['gantry_group']:.2f} kg"),
        ('Bottom', 'Flush, Z = 0, open'),
        ('Joints', '100% bolted'),
        ('Clash check', f"{len(report['intra_group_clashes']) + len(report['collisions_27_corners'])} clashes, 27 corners"),
    ]
    y = 0.965
    for k, v in rows:
        if v is None:
            sp.text(0.05, y, k, fontsize=10, fontweight='bold', color=NAVY, va='top', transform=sp.transAxes)
            y -= 0.06
            continue
        sp.text(0.05, y, k, fontsize=8.3, va='top', transform=sp.transAxes)
        sp.text(0.95, y, v, fontsize=8.3, va='top', ha='right', fontweight='bold', transform=sp.transAxes)
        y -= 0.0445
    y -= 0.005
    sp.plot([0.05, 0.95], [y+0.02, y+0.02], color='#c5ccd6', lw=0.6, transform=sp.transAxes)
    sp.text(0.05, y, 'CONTENTS', fontsize=10, fontweight='bold', color=NAVY, va='top', transform=sp.transAxes)
    y -= 0.05
    y0 = y
    for i, ln in enumerate(CONTENTS):
        split = (len(CONTENTS)+1)//2
        col = 0 if i < split else 1
        sp.text(0.05 + 0.47*col, y0 - 0.0275*(i % split), ln, fontsize=7.0, va='top', transform=sp.transAxes)

    # bottom notes
    nb = fig.add_axes([0.015, 0.035, 0.69, 0.15]); nb.axis('off')
    nb.add_patch(plt.Rectangle((0, 0), 1, 1, fc='#fff9ec', ec='#e0c98a', lw=0.7, transform=nb.transAxes))
    txt = [
        'The machine sits on top of the workpiece: the frame bottom is flush at Z = 0 and nothing hangs below it, so the work can be any size and the router reaches 75 mm below the frame bottom.',
        'Tools assumed: angle grinder, drill press, taps, Sieg X2L mini mill. Every joint, including the one-piece laser angle bracket, is bolted, with 19×2.0 crush sleeves inside the tubes so the bolts cannot crush them.',
        'Gantry A (your pick): each side is one piece of 100×75×6 (own stock) angle (upright + foot, no joint), clamped to the 100×50×2 beam ends by 4 full-length M8 class 8.8 tie rods running through the beam.',
        'Hole sizes: drawings give the modelled hole diameter. Clearance holes are drawn at Ø10.5 (M10), Ø8.5 (M8), Ø6.5 (M6), Ø5.5 (M5), Ø4.5 (M4). Tapped holes are drawn at the tap drill: Ø5.0 (M6), Ø4.2 (M5), Ø3.3 (M4).',
    ]
    yy = 0.88
    for t in txt:
        nb.text(0.012, yy, '• ' + t, fontsize=7.4, va='top', transform=nb.transAxes)
        yy -= 0.225
    return fig

CONTENTS = []
