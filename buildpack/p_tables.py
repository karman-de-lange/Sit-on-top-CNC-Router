import sys; sys.path.insert(0,'..'); sys.path.insert(0,'.')
from pages_common import *

def table(fig, rect, cols, rows, widths, fs=7.0, header_fc='#16243d', title=None, row_h=None):
    ax = fig.add_axes(rect); ax.axis('off')
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    n = len(rows) + 1
    top = 1.0
    if title:
        ax.text(0, 1.0, title, fontsize=fs+2, fontweight='bold', color=NAVY, va='top')
        top = 0.95
    rh = row_h or (top / n)
    xs = [0]
    for w in widths:
        xs.append(xs[-1] + w)
    # header
    y = top
    ax.add_patch(plt.Rectangle((0, y-rh), 1, rh, fc=header_fc, ec='none'))
    for i, c in enumerate(cols):
        ax.text(xs[i] + 0.006, y - rh/2, c, color='white', fontsize=fs, fontweight='bold', va='center')
    y -= rh
    for r_i, row in enumerate(rows):
        if r_i % 2 == 0:
            ax.add_patch(plt.Rectangle((0, y-rh), 1, rh, fc='#f1f3f6', ec='none'))
        for i, c in enumerate(row):
            bold = isinstance(c, tuple)
            txt = c[0] if bold else c
            col = c[1] if bold else '#111'
            ax.text(xs[i] + 0.006, y - rh/2, str(txt), fontsize=fs, va='center', fontweight='bold' if bold else 'normal', color=col)
        ax.plot([0, 1], [y-rh, y-rh], color='#d0d5dc', lw=0.4)
        y -= rh
    for x in xs:
        ax.plot([x, x], [y, top], color='#d0d5dc', lw=0.4)
    return ax

CUT = [
    ['Y side tubes', '50×50×3 SHS', '1120', '2', ('Buy — in the 6 m already asked', '#8a4b00')],
    ['Front / rear cross tubes', '50×50×3 SHS', '920', '2', ('Buy — in the 6 m already asked', '#8a4b00')],
    ['Gantry beam', '100×50×2 RHS', '1020', '1', ('Own stock', '#1d6b2f')],
    ['Corner inside cleats P1', '100×75×6 angle', '48', '4', ('Own stock', '#1d6b2f')],
    ['Combined Y screw + hold-down angles', '100×75×6 angle', '282', '4', ('Own stock — full 100 leg, trim vertical leg to 48', '#1d6b2f')],
    ['Y-nut outriggers', '100×75×6 angle', '52', '2', ('Own stock — horiz. leg 72, vert. leg 75', '#1d6b2f')],
    ['Gantry uprights A', '100×100×8 angle', '270', '2', ('Buy — 0.6 m', '#b00020')],
    ['Corner outer cheeks P3', '8×50 flat (from 8×100)', '74', '4', ('Buy — 8×100 already asked', '#8a4b00')],
    ['Rear shear stops', '8 thick flat (model)', '72 × 22', '2', ('Buy — cut from 100×8 flat', '#b00020')],
    ['Y rail backing strips', '25×6 flat', '1020', '2', ('Buy', '#b00020')],
    ['X rail backing strips', '20×6 flat', '1012', '2', ('Buy — notch both ends 2 mm deep × 29 / 33 long', '#b00020')],
    ['X BF12/BK12 backing plates', '60×6 flat', '28', '2', ('Buy — offcut', '#b00020')],
    ['Crush sleeves, corners', '17.1×3.2 seamless pipe', '44', '16', ('Buy — changed from 16×3', '#b00020')],
    ['Crush sleeves, clamp ends', '17.1×3.2 seamless pipe', '44', '8', ('Buy — changed from 16×3', '#b00020')],
    ['X carriage lower bar', '80×8 steel flat', '230', '1', ('Buy', '#b00020')],
    ['X carriage upper bar', '100×8 steel flat', '230', '1', ('Buy — with material for P3 cheeks', '#b00020')],
    ['X carriage side members', '40×8 steel flat', '182', '2', ('Buy', '#b00020')],
    ['X carriage centre spine', '70×8 steel flat', '387', '1', ('Buy', '#b00020')],
    ['X carriage spacers', '75×15 steel flat', '38', '4', ('Own stock', '#1d6b2f')],
    ['Y-nut drive spacer, full', '75×15 steel flat', '52 × 40 × 15', '2', ('Own stock', '#1d6b2f')],
    ['Y-nut drive spacer, milled', '75×15 steel flat', '52 × 40 × 14', '2', ('Own stock — mill 1 mm off one face of each', '#1d6b2f')],
    ['Z slide bars', '100×10 steel flat', '145', '2', ('Buy', '#b00020')],
    ['Z rail backing bars', '25×25 steel square bar', '250', '2', ('Buy', '#b00020')],
    ['Z nut packing plate', '4 mm steel plate', '52 × 40', '1', ('Buy — small offcut', '#b00020')],
    ['Router clamp', 'purchased 65 mm mount', '40 high', '1', ('Buy finished mount — check its hole pattern', '#b00020')],
    ['Laser bracket', '100×75×6 angle', '100', '1', ('Own stock — offcut; trim legs to 62 and 46', '#1d6b2f')],
]

def page_cut(num, total):
    fig = new_page('Cut List — Steel', 'Lengths from the v4 model. "Own stock" = steel you already have (100×50×2 RHS, 100×75×6 angle, 75×6 flat, 75×15 flat).', num, total)
    table(fig, [0.03, 0.075, 0.94, 0.84], ['Part', 'Stock size', 'Length (mm)', 'Qty', 'Source'], CUT, [0.24, 0.20, 0.13, 0.06, 0.37], fs=7.0)
    fig.text(0.03, 0.045, 'Own 100×75×6 angle used: 4×282 + 4×48 + 2×52 + 1×100 = 1524 mm plus saw cuts. Own 75×15: about 330 mm. Sleeve length 44 = tube inside width (50 − 2×3).', fontsize=7.2, color='#333')
    return fig

SHOP = [
    ('Already asked for', '50×50×3 SHS', '6 m', 'SHS 50×50×3', 6.0, 'Frame: 2×1120 + 2×920 = 4080.'),
    ('Already asked for', '100×8 flat', '0.65 m', 'Flat 100×8', 0.65, 'Carriage upper bar 230; P3 cheeks; shear stops.'),
    ('CHANGE', '100×8 already asked', '—', None, 0, ''),
    ('EXTRA', '80×8 flat', '0.25 m', 'Flat 80×8', 0.25, 'Carriage lower bar, 1×230.'),
    ('EXTRA', '70×8 flat', '0.4 m', 'Flat 70×8', 0.4, 'Carriage centre spine, 1×387.'),
    ('EXTRA', '40×8 flat', '0.4 m', 'Flat 40×8', 0.4, 'Carriage side members, 2×182.'),
    ('EXTRA', '100×10 flat', '0.3 m', 'Flat 100×10', 0.3, 'Z slide, 2×145.'),
    ('EXTRA', '25×25 square bar', '0.55 m', 'Square bar 25×25', 0.55, 'Z rail backing bars, 2×250.'),
    ('EXTRA', '4 mm steel plate', 'offcut', 'Plate 4 mm hot rolled', 0, 'Z nut packing, 52×40. Full sheet R2,655.25.'),
    ('EXTRA', '100×100×8 equal angle', '0.6 m', 'Angle 100×100×8', 0.6, '2×270 gantry uprights.'),
    ('EXTRA', '25×6 flat', '2.1 m', 'Flat 25×6', 2.1, '2×1020 Y rail backing strips.'),
    ('CHANGE', '20×6 flat', '2.1 m', 'Flat 20×6', 2.1, '2×1012 X rail backing strips (was 20×6).'),
    ('EXTRA', '60×6 flat', '0.1 m', 'Flat 60×6', 0.1, '2×28 X BF12/BK12 backing plates.'),
    ('CHANGE', '17.1×3.2 seamless pipe', '1.1 m', 'Pipe 17.1 OD × 3.2 seamless, 10 NB SCH80', 1.1, '24×44 sleeves (was 16×3 round tube).'),
    ('EXTRA', 'M10 threaded rod, 8.8', '2 × 3 m', None, 0, '4×1066 tie rods. Confirm 3 m class 8.8.'),
    ('Not needed', '50×6 flat', '—', 'Flat 50×6', 0, 'Previously asked; only for gantry option B.'),
    ('Not needed', '10 mm plate', '—', None, 0, 'Only for gantry options B and C.'),
]
SHOP = [r for r in SHOP if r[1] != '100×8 already asked']

def page_shop(num, total):
    import json, os
    prices=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'steel_prices.json')))
    fig = new_page('Shopping List — Steel for Steel & Pipes for Africa, Hermanus', 'Prices: Macsteel Nov 2026 list, incl. VAT. Hermanus prices may differ. Excludes cutting and delivery.', num, total)
    rows=[]; total_cost=0
    for status,item,qty,key,length,use in SHOP:
        col='#1d6b2f' if status=='Already asked for' else '#555' if status=='Not needed' else '#b00020'
        pr=prices.get(key,{}) if key else {}
        rate='—'; cost='—'
        if pr.get('inc') is not None and length:
            rate=f"R{pr['inc']:.2f}"
            c=round(pr['inc']*length,2); total_cost+=c; cost=f'R{c:.2f}'
        elif key=='Flat 50×6':
            rate='R305.49/6 m'
        rows.append([(status,col),item,qty,use,rate,cost])
    rows.append([('','#111'),('Total of priced steel','#16243d'),'','','', (f'R{total_cost:,.2f}','#16243d')])
    table(fig,[0.03,0.285,0.94,0.615],['Status','Item','Quantity','Used for','R / m','R total'],rows,[0.13,0.20,0.09,0.38,0.10,0.10],fs=6.8)
    fig.text(0.03,0.905,'Macsteel Nov 2026 list, incl. VAT — R/m and line totals (Hermanus prices may differ)',fontsize=8,fontweight='bold',color=NAVY)
    tb = fig.add_axes([0.03, 0.045, 0.94, 0.225]); tb.axis('off')
    tb.add_patch(plt.Rectangle((0, 0), 1, 1, fc='#fff9ec', ec='#e0c98a', lw=0.7, transform=tb.transAxes))
    lines = [
        'Notes:',
        '• Cancel the 17.1×3.2 round tube from the earlier quote. Exact sizes and the source confirming each are in steel-stock-catalogue.md.',
        '• Own steel: 75×15 flat for X and Y spacers; 100×75×6 angle (including a 100 mm offcut for the laser bracket); 100×50×2 RHS gantry beam. No aluminium plate to cut.',
        '• Buy a standard 65 mm router mount and 2× steel spacer sleeves for the laser: 8 OD × 4.5 ID × 12 long.',
        '• Fasteners: see fastener schedule. Motion parts: 4× HGR20 rails 1000 + 8× HGH20CA, 2× HGR15 rails 250 + 4× HGH15CA,',
        '   3× SFU1605 1000 + 1× SFU1605 300, BK12/BF12, 4× NEMA 23.',
    ]
    y=0.91
    for i,l in enumerate(lines):
        tb.text(0.015,y,l,fontsize=7.5,va='top',fontweight='bold' if i==0 else 'normal',transform=tb.transAxes)
        y-=0.15
    return fig

FAST = [
    ['Combined angles, corner end', 'M10 hex bolt', '—', '85', '8', 'DIN 7349 washers 16, M10 nyloc 8'],
    ['Frame corners, cross tube', 'M10 hex bolt', '—', '90', '8', 'DIN 7349 washers 16, M10 nyloc 8'],
    ['Combined angles, clamp end', 'M10 hex bolt', '—', '80', '8', 'DIN 125 washers, M10 nyloc 8'],
    ['Gantry tie rods', 'M10 threaded rod', '8.8', '1066', '4', '8 washers + 8 nylocs. Torque 35 N·m'],
    ['Outrigger to upright', 'M8 socket cap', '—', '26', '8', 'washer + M8 nyloc each'],
    ['Shear stop to foot', 'M8 socket cap', '—', '26', '4', 'washer + M8 nyloc each'],
    ['Y blocks to upright, front', 'M5 socket cap', '—', '14', '8', 'from below'],
    ['Y blocks to upright, rear', 'M5 low-head', '—', '10', '8', 'counterbored flush under beam'],
    ['Y nut drive', 'M5 socket cap', '—', '42', '8', 'through outrigger + spacer'],
    ['Y rails', 'M5 socket cap', '—', '20', '34', 'into 25×6 strips'],
    ['X rails', 'M5 socket cap', '—', '18', '34', 'into 20×6 strips'],
    ['Y BF12', 'M6 socket cap', '—', '40', '4', '+ washer, tapped into combined angle foot'],
    ['Y BK12', 'M6 socket cap', '—', '35', '4', 'tapped into combined angle foot'],
    ['X BF12', 'M6 socket cap', '—', '40', '2', 'into backing plate'],
    ['X BK12', 'M6 socket cap', '—', '38', '2', 'into backing plate'],
    ['Carriage to outer X-block holes', 'M5 socket cap', '—', '30', '8', '7 mm into block; through 8 mm bar'],
    ['Carriage to inner X-block holes', 'M5 low-head', '—', '35', '8', 'cbore 3.5; through both layers; 7.5 mm in block'],
    ['Carriage ties, vertical to horizontal', 'M6 low-head', '8.8', '20', '8', 'cbore 4; through 16 mm; washer + nyloc'],
    ['Carriage to X nut housing', 'M5 low-head', '—', '20', '4', 'cbore 3.5; 7.5 mm into housing (max 12)'],
    ['Z blocks to carriage', 'M4 socket cap', '—', '14', '16', 'from back of 40×8 bars, before assembly'],
    ['Z BF12', 'M6 socket cap', '—', '56.5', '2', 'M6×60 + washer + nyloc; use extra washer if needed'],
    ['Z BK12', 'M6 socket cap', '—', '46', '2', 'M6×50 + washer + nyloc; use extra washer if needed'],
    ['Z rails to backing bars', 'M4 socket cap', '—', '18', '8', 'tapped into 25×25 steel bar'],
    ['Backing bars to Z slide', 'M5 low-head', '—', '15', '12', 'cbore 3.5; 8.5 mm tapped in backing bar'],
    ['Z nut housing to Z slide', 'M5 low-head', '—', '18', '4', 'cbore 3.5; through 4 mm packing; 7.5 mm in housing'],
    ['Router mount', 'M6 low-head', '—', '13.5', '4', 'from back; match fastener to purchased mount'],
    ['Laser bracket', 'M5 low-head', '—', '20', '4', 'through Z slide into left backing bar, 7.5 mm'],
    ['Laser module to bracket', 'M4 socket cap', '—', '22', '2', 'from left; 2× 12 spacer sleeves; match laser holes'],
    ['Crush sleeves, frame corners', '17.1×3.2 pipe', '—', '44', '16', 'inside the tubes, one per M10 bolt'],
    ['Crush sleeves, clamp end', '17.1×3.2 pipe', '—', '44', '8', 'combined angles: 8 × M10×80, inside the Y tubes'],
]

def page_fast(num, total):
    fig = new_page('Fastener Schedule', 'Lengths are the modelled under-head length. Recessed screws must have heads no taller than their counterbores. No locating dowels in the v4 gantry A model.', num, total)
    table(fig, [0.03, 0.05, 0.94, 0.86], ['Where', 'Fastener', 'Grade', 'Length', 'Qty', 'Notes'], FAST, [0.24, 0.16, 0.07, 0.10, 0.06, 0.37], fs=7.0)
    return fig

def page_assembly(num, total):
    fig = new_page('Suggested Assembly Order', 'Short workshop sequence for the bolted gantry A build', num, total)
    steps = [
        ('1', 'Cut and drill the frame', 'Cut the 4 SHS tubes square. Drill the Ø10.5 side holes through both walls and the Ø5.5 rail holes in the top of the Y tubes.'),
        ('2', 'Tap the backing strips first', 'Drill Ø4.2 and tap M5 in the 25×6 and 20×6 strips, and M6 (Ø5.0) in the 60×6 plates, before they go inside the tubes. Deburr both faces so they sit flat.'),
        ('3', 'Slide strips into the tubes', 'The tubes are open at the ends. Slide each strip in from an end, line its tapped holes up with the clearance holes, and hold it with two rail bolts while you fit the rest. In the Y tube the strip sits under the top wall; in the beam the strips sit behind the front wall.'),
        ('4', 'Bolt the frame corners', 'Fit the 17.1×3.2 sleeves, P1 cleats inside, P3 cheeks on the cross tubes and the combined 282 mm angles outside the Y tubes. Use M10×85 on Y tubes and M10×90 on cross tubes.'),
        ('5', 'Finish the combined corner angles', 'Fit the other 2 × M10×80 and sleeves in each combined angle at the clamp end (4 × M10 per angle in total). Tap M6 in the feet for the BF12/BK12. Check the frame is square and flat.'),
        ('6', 'Y rails and levelling', 'Bolt the Y rails with M5×20. If a rail does not sit flat, the earlier build plan allows levelling the rail seat with epoxy or feeler shims; the v4 notes do not give an epoxy procedure. Check both rails are parallel before final tightening.'),
        ('7', 'Gantry uprights', 'Cut the 100×100×8 angles to 270. Trim the front foot to X = 52, relieve the r12 root fillet at the beam seat, cut the BK12 window on the right upright, and drill all holes. Counterbore the rear 4 Y-block holes.'),
        ('8', 'Beam and tie rods', 'Fit the X strips and backing plates in the beam before the uprights close the ends. Set the beam between the uprights against the rear shear stops. Fit the 4 M10 tie rods, washers and nylocs. Tighten evenly, alternating rods, to 35 N·m (lightly oiled).'),
        ('9', 'Outriggers and Y drive', 'Bolt the outriggers with 4× M8 each, then the Y-nut spacers and nut housings with M5×42. Fit Y blocks with M5 from below.'),
        ('10', 'Build the X carriage on the bench', 'Mill the 4.2 mm relief pockets and counterbores. Attach the 4 Z blocks to the back of the two 40×8 side bars with M4×14. Then bolt the side bars and 70×8 spine to both horizontal bars with 8× M6 tie bolts; keep the bars square and the 2 mm gap even.'),
        ('11', 'Mount carriage and Z drive', 'Fit X rails (M5×18). Bolt the carriage to its spacers and X blocks, and to the X nut housing turned 90°. Fit Z BF12 and the Z motor mount through the spine.'),
        ('12', 'Build and fit the Z slide', 'Drill Ø4.2 and tap M5, 10 deep, for the laser in the front of the left backing bar before assembly.\nBolt both 100×10 Z bars to the 25×25 backing bars; fit HGR15 rails, Z nut with packing and router mount. Fit Z slide and Z screw.'),
        ('13', 'Router and laser', 'Fit the one-piece laser angle with 4× M5×20 low-head screws from the front; check the heads are recessed.\nThen fit the 40×40 laser with 2× 12 mm spacer sleeves and 2× M4 screws from the left. Fit the router; check travel by hand.'),
    ]
    ax = fig.add_axes([0.03, 0.04, 0.94, 0.87]); ax.axis('off')
    y = 0.98
    for n, t, d in steps:
        ax.add_patch(plt.Circle((0.018, y-0.012), 0.016, fc=NAVY, ec='none', transform=ax.transAxes))
        ax.text(0.018, y-0.012, n, color='white', fontsize=8, ha='center', va='center', fontweight='bold', transform=ax.transAxes)
        ax.text(0.05, y, t, fontsize=8.5, fontweight='bold', va='top', color=NAVY, transform=ax.transAxes)
        ax.text(0.05, y-0.027, d, fontsize=7.6, va='top', transform=ax.transAxes, wrap=True)
        y -= 0.0755
    return fig
