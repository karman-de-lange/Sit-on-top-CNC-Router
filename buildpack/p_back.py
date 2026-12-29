import sys; sys.path.insert(0,'..'); sys.path.insert(0,'.')
from pages_common import *
from views import *
from dim import *

def page_back(num, total):
    fig = new_page('Internal Tapped Backing Strips and Plates', 'Y rails: 25×6 strip inside each 50×50×3 tube. X rails: 20×6 strips inside the beam. X BF12/BK12: 60×6 plates. All tapped M5 or M6.', num, total)

    ax = fig.add_axes([0.03, 0.66, 0.94, 0.24]); clean(ax)
    viewlabel(ax, 'Y RAIL BACKING STRIP 25×6×1020 — 2 off (inside Y tubes, Z = 41 … 47)')
    fill(ax, outline(['Y_rail_internal_backing_strip_left_25x6_steel'], 'y', 'x'), fc='#d9c39a')
    ax.set_xlim(-40, 1220); ax.set_ylim(-60, 90)
    dh(ax, 50, 1070, -35, '1020', ext_from=12.5, above=False)
    chain_h(ax, [50, 80, 1040, 1070], 62, ext_from=37.5, fs=6)
    dv(ax, 12.5, 37.5, 1120, '25', ext_from=1070, right=True)
    ld(ax, (500, 25), (560, 80), '17× M5 tapped, Ø4.2 tap drill, pitch 60, first hole 30 from strip end', fs=6.5)

    ax = fig.add_axes([0.03, 0.38, 0.94, 0.24]); clean(ax)
    viewlabel(ax, 'X RAIL BACKING STRIP 20×6×1012 — 2 off; notch inner edge 2 mm deep: 29 mm at left end, 33 mm at right end')
    fill(ax, outline(['X_rail_internal_backing_strip_lower_20x6_steel'], 'x', 'z'), fc='#d9c39a')
    ax.set_xlim(-40, 1220); ax.set_ylim(40, 170)
    dh(ax, 4, 1016, 62, '1012', ext_from=90, above=False)
    chain_h(ax, [4, 30, 990, 1016], 140, ext_from=106, fs=6)
    dv(ax, 90, 110, 1100, '20', ext_from=1016, right=True)
    ld(ax, (510, 98), (560, 155), '17× M5 tapped, Ø4.2 tap drill, pitch 60.\nLower strip Z = 90 … 110; upper strip Z = 166 … 186', fs=6.5)

    ax = fig.add_axes([0.03, 0.06, 0.30, 0.28]); clean(ax)
    viewlabel(ax, 'X BF12 / BK12 BACKING PLATE 28×60×6 — 2 off')
    fill(ax, outline(['X_left_BF12_internal_backing_plate_60x6_steel'], 'x', 'z'), fc='#d9c39a')
    ax.set_xlim(-25, 70); ax.set_ylim(85, 195)
    dh(ax, 4, 32, 178, '28', ext_from=168)
    dv(ax, 108, 168, -12, '60', ext_from=4)
    dv(ax, 115, 161, 45, '46', ext_from=32, right=True)
    ld(ax, (16, 161), (30, 188), '2× M6 tapped\nØ5.0 tap drill', fs=6.2)
    note(ax, 18, 100, 'left plate X = 4 … 32\nright plate X = 984 … 1016\nZ = 108 … 168', fs=6, ha='center', va='bottom')

    # section through Y tube
    ax = fig.add_axes([0.36, 0.06, 0.28, 0.28]); clean(ax)
    viewlabel(ax, 'SECTION — Y tube + strip + rail')
    for nm, fc in (('frame_Y_side_tube_left_50x50x3_L1120', '#c9ced6'), ('Y_rail_internal_backing_strip_left_25x6_steel', '#d9c39a'), ('Y_HGR20_rail_left_1000mm', '#e8eaed')):
        m = PM[nm]['mesh']
        s = m.section(plane_origin=[0, 170, 0], plane_normal=[0, 1, 0])
        if s is None: continue
        for e in s.entities:
            pts = s.vertices[e.points]
            ax.plot(pts[:, 0], pts[:, 2], 'k-', lw=0.8)
    ax.set_aspect('equal')
    ax.set_xlim(-15, 70); ax.set_ylim(-10, 85)
    ld(ax, (25, 44), (45, 20), '25×6 strip under top wall', fs=6)
    ld(ax, (25, 60), (40, 78), 'HGR20 rail', fs=6)
    note(ax, 25, -6, 'section at Y = 170', fs=5.8, ha='center')

    # section through beam
    ax = fig.add_axes([0.67, 0.06, 0.30, 0.28]); clean(ax)
    viewlabel(ax, 'SECTION — beam + strips + tie rods')
    for nm in ('gantry_beam_100x50x2_L1020_existing_stock', 'X_rail_internal_backing_strip_lower_20x6_steel', 'X_rail_internal_backing_strip_upper_20x6_steel', 'gantry_4x_M10_full_length_tie_rods', 'X_HGR20_rail_lower_1000mm', 'X_HGR20_rail_upper_1000mm'):
        m = PM[nm]['mesh']
        s = m.section(plane_origin=[510, 0, 0], plane_normal=[1, 0, 0])
        if s is None: continue
        for e in s.entities:
            pts = s.vertices[e.points]
            ax.plot(pts[:, 1], pts[:, 2], 'k-', lw=0.8)
    ax.set_aspect('equal')
    ax.set_xlim(560, 680); ax.set_ylim(75, 205)
    note(ax, 616, 80, 'section at X = 510, front to the left', fs=5.8, ha='center')
    return fig
