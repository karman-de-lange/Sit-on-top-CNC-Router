import sys; sys.path.insert(0,'..'); sys.path.insert(0,'.')
from pages_common import *

def table(fig, rect, cols, rows, widths, fs=7.0, header_fc='#16243d', title=None, row_h=None):
    ax = fig.add_axes(rect); ax.axis('off')
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    n = len(rows) + 1
    top = 1.0
    if title:
        ax.text(0, 1.0, title, fontsize=fs+2, fontweight='bold', color=NAVY, va='top')
        top = 0.89
    rh = row_h or (top / n)
    xs = [0]
    for w in widths:
        xs.append(xs[-1] + w)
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
    ['Y side tubes', '50×50×3 SHS', '1120', '2', ('Buy #1 (1× 6 m)', '#b00020')],
    ['Front / rear cross tubes', '50×50×3 SHS', '920', '2', ('Buy #1 (same 6 m)', '#b00020')],
    ['X carriage horizontal angles', '100×75×6 angle', '230', '2', ('Own stock — 100 face vertical, 75 return leg back', '#1d6b2f')],
    ['Y rail backing strips', '20×6 flat', '1020', '2', ('Buy #2 (1× 6 m)', '#b00020')],
    ['X rail backing strips', '20×6 flat', '1012', '2', ('Buy #2 (same 6 m; notch ends 2 mm)', '#b00020')],
    ['Gantry rear shear stops', '20×6 flat', '52', '2', ('Buy #2 (same 6 m)', '#b00020')],
    ['Anti-crush sleeves (corners + clamp)', '19×2.0 round tube', '44', '24', ('Buy #3 (1× 6 m)', '#b00020')],
    ['X carriage spacer sleeves (1 per X-block bolt)', '19×2.0 round tube', '15', '16', ('Buy #3 (same 6 m)', '#b00020')],
    ['Gantry beam', '100×50×2 RHS', '1020', '1', ('Own stock', '#1d6b2f')],
    ['Gantry uprights A (L & R)', '100×75×6 angle', '270', '2', ('Own stock — 100 vert, 75 horiz', '#1d6b2f')],
    ['Combined Y screw + hold-down angles', '100×75×6 angle', '282', '4', ('Own stock — trim vert leg to 48', '#1d6b2f')],
    ['Corner inside cleats P1', '100×75×6 angle', '48', '4', ('Own stock', '#1d6b2f')],
    ['Y-nut outriggers', '100×75×6 angle', '52', '2', ('Own stock — 75 leg flat on nut housing', '#1d6b2f')],
    ['Laser bracket (removable, ±15 slots)', '100×75×6 angle', '110', '1', ('Own stock — trim legs to 51 & 75, 2× slots', '#1d6b2f')],
    ['Z slide angles (L & R)', '100×75×6 angle', '200', '2', ('Own stock — vertical, no trimming', '#1d6b2f')],
    ['Corner outer cheeks P3', '75×6 flat', '50', '4', ('Own stock (75×50×6)', '#1d6b2f')],
    ['X BF12/BK12 backing plates', '75×6 flat', '28 L / 32 R', '2', ('Own stock — trim 75 to 60 tall', '#1d6b2f')],
    ['X carriage vertical side bars', '75×6 flat', '255', '2', ('Own stock — Z 51…306, backs 300 mm Z rail', '#1d6b2f')],
    ['X carriage vertical centre spine', '75×6 flat', '407', '1', ('Own stock', '#1d6b2f')],
    ['X carriage vertical lower extensions', '75×6 flat', '49', '2', ('Own stock — 69 wide, outer 6 mm removed', '#1d6b2f')],
    ['Z router front strap with bent ears', '75×6 flat', '169', '1', ('Own stock — trim to 38 wide, bend ears 90°', '#1d6b2f')],
    ['Z lower tie behind router', '75×6 flat', '65', '1', ('Own stock — trim to 20 wide', '#1d6b2f')],
    ['Z upper tie / nut bridge', '75×6 flat', '65', '1', ('Own stock — trim to 46 wide', '#1d6b2f')],
    ['Z nut bridge 6 mm packer', '75×6 flat', '52', '1', ('Own stock — trim to 46 wide (for HGH20 +6 mm)', '#1d6b2f')],
]

def page_cut(num, total):
    fig = new_page('Cut List — Steel (3 Bought Sizes + Own Stock)', 'All bought steel comes from 3 full 6 m lengths. No sheet or plate; narrow pieces are trimmed locally from own stock. Zero welding.', num, total)
    table(fig, [0.03, 0.10, 0.94, 0.81], ['Part', 'Stock size', 'Length (mm)', 'Qty', 'Source'], CUT, [0.27, 0.17, 0.11, 0.05, 0.40], fs=6.9)
    fig.text(0.03, 0.055, 'Own stock used (incl. 3 mm kerf): 100×50×2 RHS 1.02 m | 100×75×6 angle 2.99 m | 75×6 flat 1.67 m | 75×15 flat: none in v6.3. No purchased router mount: the front strap clamps the router between the angle legs.', fontsize=7.0, color='#333')
    return fig

def page_shop(num, total):
    import json, os
    prices = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'steel_prices.json')))
    fig = new_page('Shopping List & 6 m Nesting Plan — 3 Steel Sizes Only', 'SA steel merchants sell full 6 m lengths only. Prices: November 2026 SA steel merchant list, incl. VAT (branch prices may differ; excl. cutting & delivery).', num, total)

    bought_rows = [
        [('1 × 6 m', '#b00020'), 'SHS 50×50×3', '2×1120 + 2×920 (4 cuts)', '4,092 mm', '1,908 mm', f"R{prices['SHS 50×50×3']['len_6m_inc']:,.2f}"],
        [('1 × 6 m', '#b00020'), 'Flat 20×6', '2×1020 + 2×1012 + 2×52 (6 cuts)', '4,186 mm', '1,814 mm', f"R{prices['Flat 20×6']['len_6m_inc']:,.2f}"],
        [('1 × 6 m', '#b00020'), 'Round tube 19×2.0', '24×44 crush + 16×15 X-carriage sleeves (40 cuts; Y-nut sleeves deleted in v6.3)', '1,416 mm', '4,584 mm', f"R{prices['Round tube 19×2.0']['len_6m_inc']:,.2f}"],
        [('Total', '#16243d'), ('3 full 6 m lengths', '#16243d'), 'Zero plate/sheet, zero odd offcuts', '', '', (f"R{sum(v['len_6m_inc'] for k, v in prices.items() if k != 'Flat 100×10'):,.2f}", '#16243d')],
    ]
    table(fig, [0.03, 0.635, 0.94, 0.255], ['Buy', 'Stock size', 'Nested pieces (3 mm saw kerf)', 'Used', 'Leftover', '6 m incl. VAT'], bought_rows, [0.09, 0.16, 0.37, 0.11, 0.12, 0.15], fs=7.0, title='BOUGHT STEEL (3 STOCK SIZES ONLY — FULL 6 m LENGTHS)')

    own_rows = [
        ['100×50×2 RHS', '1×1020 gantry beam (1 cut)', '1,023 mm', 'Already owned'],
        ['100×75×6 angle', '2×270 uprights + 4×282 Y-angles + 4×48 P1 + 2×52 outriggers + 1×110 laser + 2×200 Z + 2×230 X carriage (17 cuts)', '2,985 mm', 'Already owned'],
        ['75×6 flat', '4×50 P3 + 28 + 32 X-back + 2×255 X-side + 1×407 spine + 2×49 ext. + 169 strap + 2×65 ties + 52 packer (15 cuts)', '1,671 mm', 'Already owned'],
        ['75×15 flat', 'not used in v6.3 (spacers replaced by 19×2 tube sleeves)', '0 mm', 'Already owned'],
    ]
    table(fig, [0.03, 0.35, 0.94, 0.25], ['Own stock size', 'Nested pieces (3 mm saw kerf)', 'Total used', 'Status'], own_rows, [0.16, 0.57, 0.12, 0.15], fs=7.0, title='OWNED STEEL USED (NO PURCHASE NEEDED)')

    tb = fig.add_axes([0.03, 0.045, 0.94, 0.285]); tb.axis('off')
    tb.add_patch(plt.Rectangle((0, 0), 1, 1, fc='#fff9ec', ec='#e0c98a', lw=0.7, transform=tb.transAxes))
    notes = [
        'Cancellations & hardware notes:',
        '• CANCEL from earlier SA steel merchant quote / earlier lists: 16×3 round tube, 100×8 flat, 80×8 flat, 70×8 flat, 40×8 flat, 50×6 flat, 25×6 flat, 60×6 flat,',
        '   100×100×8 equal angle, 25×25 square bar, 17.1×3.2 seamless pipe, 4 mm plate and 10 mm plate. NONE of these are needed anymore.',
        '• Hardware (separate from steel): 2 × 3 m M8 Class 8.8 threaded rod (4×1066 tie rods — confirm grade 8.8), no router mount (strap clamps the router),',
        '   2× steel spacer sleeves for laser (8 OD × 4.5 ID × 12 long), plus fasteners on page 13.',
        '• Motion parts (ALL HGR20/HGH20CA): 4× HGR20 1000 mm + 2× HGR20 300 mm, 12× HGH20CA blocks (4Y+4X+4Z), 3× SFU1605 1000 + 1× 300, BK12/BF12, 4× NEMA 23.',
        '• No 100×10 is bought in v6.3: the X carriage bars are now own 100×75×6 angle. 20×6 is still needed for the four X/Y rail backing strips and two shear stops.',
        '• Leftover 19×2.0 tube (4.3 m) is useful general workshop stock; all 3 sizes are standard at SA steel merchants.',
    ]
    y = 0.96
    for i, l in enumerate(notes):
        tb.text(0.015, y, l, fontsize=7.2, va='top', fontweight='bold' if i == 0 else 'normal', transform=tb.transAxes)
        y -= 0.105
    return fig

FAST = [
    ['Combined angles, corner end (Y tube)', 'M10 hex bolt', '8.8', '75', '8', 'head inside on P1; 2 mm washer + nyloc outside'],
    ['Frame corners, cross tube (X tube)', 'M10 hex bolt', '8.8', '85', '8', 'DIN 7349 washers 16, M10 nyloc 8'],
    ['Combined angles, clamp end (Y tube)', 'M10 hex bolt', '8.8', '70', '8', 'head + 2 mm washer inside; washer + nyloc outside'],
    ['Gantry tie rods', 'M8 threaded rod', '8.8', '1066', '4', '8 washers + 8 nylocs. Torque 18 N·m'],
    ['Outrigger to upright', 'M8 socket cap', '—', '25', '8', 'M8×25 + washer + M8 nyloc each'],
    ['Shear stop to upright foot', 'M6 socket cap', '—', '12', '4', 'tapped directly into 6 mm leg (flush at Z=80)'],
    ['Y blocks to upright, front', 'M5 socket cap', '—', '12', '8', 'from top of 6 mm leg'],
    ['Y blocks to upright, rear', 'M5 countersunk', '—', '12', '8', 'DIN 7991 FHCS flush under beam'],
    ['Y nut drive', 'M5 socket cap', '—', '16', '8', 'through outrigger 75 leg (6 mm) straight into DSG16H, 10 mm engagement'],
    ['Y rails', 'M5 socket cap', '—', '20', '34', 'into 20×6 internal strips'],
    ['X rails', 'M5 socket cap', '—', '18', '34', 'into 20×6 internal strips'],
    ['Y BF12 / BK12', 'M6 socket cap', '—', '40 / 35', '4 / 4', 'tapped into combined angle foot'],
    ['X BF12 / BK12', 'M6 socket cap', '—', '40 / 38', '2 / 2', 'into own 75×6 backing plates'],
    ['Carriage to X-block holes (all 16)', 'M5 low-head', '—', '30', '16', 'cbore 3.5 in 75×6; through 75×6 + 6 angle + 15 tube sleeve'],
    ['Carriage ties, vertical to angle', 'M5 low-head', '8.8', '16', '8', 'cbore 3.5; through 12 mm; washer + nyloc'],
    ['Carriage to X nut housing', 'M5 low-head', '—', '16', '4', 'cbore 3.5; housing backed by the angle face; 7.5 mm into housing'],
    ['Z blocks (HGH20CA) to Z angle back legs', 'M5 socket cap', '—', '14', '16', 'all 16 identical; inner bolts 5.25 mm clear of r1=10 fillet'],
    ['Z BF12 / BK12', 'M6 socket cap', '—', '60 / 50', '2 / 2', 'washer + nyloc behind spine'],
    ['Z rails (HGR20 300) to X carriage verticals', 'M5 socket cap', '—', '15–16', '10', 'tapped into 75×6 verticals; lowest bolt holds extension'],
    ['Z nut housing to bridge + 6 mm packer', 'M5 low-head', '—', '22', '4', 'cbore 3.5 in bridge; through 6 mm packer into housing'],
    ['Upper tie to side legs', 'M5 socket cap', '—', '16', '4', 'from outside, tapped into tie ends'],
    ['Lower tie to side legs', 'M5 low-head', '—', '16', '2', 'from outside (low-head clears laser module by 1 mm)'],
    ['Router strap ears to side legs', 'M5 socket cap', '—', '12', '4', 'from outside, tapped into side legs'],
    ['Laser bracket to left Z angle (removable)', 'M5 low-head', '—', '10', '3', 'cbore 2.0 at X=424; unbolts with laser fitted for routing'],
    ['Laser module to slotted bracket (±15 mm)', 'M4 low-head', '—', '25', '2', 'washer + 12 mm sleeves in vertical focus slots'],
    ['Anti-crush sleeves (corners + clamp)', '19×2.0 round tube', '—', '44', '24', 'inside 50×50×3 tubes, one per M10 bolt'],
]

def page_fast(num, total):
    fig = new_page('Fastener Schedule', 'All fasteners for option A (3 bought steel sizes). Lengths in mm. Buy stainless or class 8.8 zinc-plated; tie rods must be class 8.8.', num, total)
    table(fig, [0.03, 0.06, 0.94, 0.86], ['Joint', 'Fastener', 'Grade', 'Length', 'Qty', 'Notes'], FAST, [0.27, 0.14, 0.06, 0.08, 0.06, 0.39], fs=6.6)
    return fig

def page_assembly(num, total):
    fig = new_page('Assembly Order and Practical Checks', 'Follow this order so every bolt stays reachable. Zero welding.', num, total)
    steps = [
        ('1', 'Cut, drill and tap all steel', 'Cut the 3 bought 6 m lengths and your own stock per pages 11–12. Cut the 16×15 sleeves from the 19×2 tube, and one Ø50 lightening hole in the front web of each gantry upright. Tap the four 20×6 rail strips (M5), the two X backing plates (28 and 32 × 60×6, M6), the combined Y angles (M6), the two 100×75×6 gantry uprights (M6 shear stops), the X carriage verticals and lower extensions (M5, Z HGR20 rails), the Z angle legs and ties (M5).'),
        ('2', 'Fit internal backing strips', 'Slide a 20×6 strip into each 50×50×3 Y tube (Z=41…47), hold it up with two temporary M5 screws through the top wall. Slide two 20×6 strips and the two X backing plates (28 and 32 × 60×6) into the 100×50×2 beam.'),
        ('3', 'Fit Y-tube corner & hold-down bolts', 'Fit the 19×2.0 crush sleeves (44 mm) inside the tubes. Insert the Y-tube M10×75 (corner) and M10×70 (clamp) bolts with HEX HEADS INSIDE and nyloc nuts outside — this gives full clearance for the Z slide at ±X/-Z travel.'),
        ('4', 'Bolt the frame corners square', 'Fit P1 cleats inside, P3 cheeks (own 75×6) on cross tubes and the combined 282 mm angles outside Y tubes. Use M10×85 on cross tubes. Measure diagonals before tightening all 16 corner bolts.'),
        ('5', 'Level and bolt the Y rails', 'Check tube top flatness with a straightedge; skim epoxy if needed. Bolt both 1000 mm HGR20 rails into the 20×6 strips with M5×20. Fit 2 HGH20CA blocks per rail.'),
        ('6', 'Fit Y screws, motors and BF12/BK12', 'Bolt Y BF12 (M6×40) and Y BK12 (M6×35) into the tapped combined angle feet. Fit shafts, couplers and NEMA 23 motors.'),
        ('7', 'Build the gantry', 'Bolt the two own 100×75×6 uprights onto the Y blocks (front M5×12 SHCS; rear M5×12 DIN 7991 countersunk flush). Set the beam on the relieved seats, slide the 4 M8×1066 class 8.8 tie rods through, torque to 18 N·m. Bolt the 20×6 shear stops (M6×12 tapped) and the lowered 100×75×6 outriggers to the uprights (M8×25 at Z = 106, 136, nylocs inside), then bolt each outrigger 75 leg straight onto its Y nut housing (4× M5×16, no sleeves).'),
        ('8', 'Fit X rails and X screw', 'Bolt the two X HGR20 rails into the 20×6 beam strips (M5×18). Bolt X BF12/BK12 into the internal plates (M6). Fit 4 HGH20CA blocks and the sixteen 15 mm sleeves (19×2 tube), one on each block bolt.'),
        ('9', 'Assemble the steel X carriage', 'Bolt all three 75×6 vertical bars onto the two own 100×75×6 carriage angles (8× M5×16 ties; upper centre pair at Z 232) and onto the X blocks (16× M5×30 low-head) and rotated X nut housing (4× M5×16). The return legs point back, below and above the beam. Thread the Z nut housing onto the screw, then fit Z BF12/BK12, screw and motor.'),
        ('10', 'Assemble the Z slide', 'Fit both 75×6 lower extensions under the 255 mm side bars (Z 51…306), narrow edges outward. Bolt on both 300 mm Z HGR20 rails at X=436/584 with 10× M5×16 tapped. Slide on the 4 HGH20CA blocks facing forward and bolt on the two 200 mm Z angles (16× M5×14 SHCS). Add lower tie (2× M5×16 low-head), upper bridge (4× M5×16), 6 mm 75×6 packer and Z nut housing (4× M5×22 low-head).'),
        ('11', 'Fit router strap and removable laser bracket', 'Clamp router between forward angle legs with front strap (4× M5×12). Bolt removable slotted laser bracket to left back leg (3× M5×10 at X=424) and fit laser with 2× M4×25 low-head + washers + 12 mm sleeves in the ±15 mm focus slots. Workflow: remove router bit when lasering (15 mm collet-nut clearance at 30 mm focus); unbolt 3× M5 to remove laser+bracket when routing.'),
        ('12', 'Final checks', 'Roll every axis full travel by hand (682 × 738.5 × 117 mm). Confirm frame sits flat at Z=0 on a level surface. Measure real bit deflection with a dial gauge.'),
    ]
    ax = fig.add_axes([0.03, 0.05, 0.94, 0.87]); ax.axis('off')
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    y = 0.985
    for num_s, head, body in steps:
        ax.add_patch(plt.Circle((0.022, y - 0.020), 0.015, fc=NAVY, ec='none'))
        ax.text(0.022, y - 0.020, num_s, color='white', fontsize=7.5, fontweight='bold', ha='center', va='center')
        ax.text(0.048, y - 0.008, head, fontsize=8.0, fontweight='bold', color=NAVY, va='top')
        ax.text(0.048, y - 0.030, body, fontsize=6.7, color='#222', va='top', wrap=True)
        ax.plot([0.048, 0.99], [y - 0.072, y - 0.072], color='#e0e4ea', lw=0.5)
        y -= 0.080
    return fig
