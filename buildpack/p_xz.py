import sys; sys.path.insert(0,'..'); sys.path.insert(0,'.')
from pages_common import *
from views import *
from dim import *

def page_carriage(num, total):
    fig = new_page('Steel X Carriage, Spacers and Y-Nut Drive Spacers', 'Two horizontal flat bars, 80×8 and 100×8, tied by three 8 mm vertical members on the front. All dimensions at the X home position.', num, total)

    ax = fig.add_axes([0.02, 0.06, 0.46, 0.85]); clean(ax)
    viewlabel(ax, 'X CARRIAGE — front face')
    for n in ('X_carriage_horizontal_lower_80x8_steel', 'X_carriage_horizontal_upper_100x8_steel'):
        fill(ax, outline([n], 'x', 'z'), fc='#dfe3e8', zorder=2)
    for n in ('X_carriage_vertical_left_40x8_steel', 'X_carriage_vertical_right_40x8_steel', 'X_carriage_vertical_center_70x8_steel'):
        fill(ax, outline([n], 'x', 'z'), fc='#c4cdd8', zorder=3)
    ax.set_xlim(330, 720); ax.set_ylim(35, 500)
    dh(ax, 395, 625, 56, '230', ext_from=73, above=False)
    dh(ax, 475, 545, 476, '70', ext_from=460)
    dv(ax, 73, 153, 378, '80', ext_from=395)
    dv(ax, 155, 255, 378, '100', ext_from=395)
    dv(ax, 73, 460, 344, '387')
    note(ax, 510, 440, '70×8 spine', fs=6.5, ha='center', color='#333', zorder=6) if False else None
    ld(ax, (510, 430), (565, 445), 'centre spine 70×8×387', fs=6.2)
    ld(ax, (422, 194), (356, 345), 'X blocks: 16× Ø5.5\n8 outer M5×30\n8 inner M5×35 low-head\ncbore Ø9.2 × 3.5', fs=6.2, ha='left')
    ld(ax, (578, 231), (590, 320), 'Z blocks: 16× Ø4.5\nM4×14 from back of\nthe 40×8 vertical bars', fs=6.2)
    ld(ax, (530, 145), (585, 118), '', fs=6) if False else None
    ld(ax, (530, 121), (630, 116), 'X nut rotated 90°\n4× Ø5.5\nX=490, 530\nZ=121, 145', fs=5.8)
    ld(ax, (533, 373.5), (565, 390), '4× Ø6.5 for M6\nZ BF12 / BK12', fs=6.2)
    ld(ax, (530, 238), (565, 278), '8× M6 tie bolts\nØ6.6, cbore 4 deep', fs=6.2)
    ld(ax, (610, 154), (635, 185), '2 mm gap\nZ=153 … 155', fs=6.2)
    note(ax, 407, 80, '', fs=6)

    ax = fig.add_axes([0.50, 0.55, 0.23, 0.36]); clean(ax)
    viewlabel(ax, 'X SPACER 75×38×15 STEEL — 4 off')
    fill(ax, outline(['X_carriage_solid_spacer_lower_left_75x15_steel'], 'x', 'z'), fc='#c5cbd3')
    ax.set_xlim(375, 500); ax.set_ylim(55, 140)
    dh(ax, 398.5, 473.5, 66, '75', ext_from=79, above=False)
    dv(ax, 79, 117, 385, '38', ext_from=398.5)
    ld(ax, (454, 114), (470, 132), '4× Ø5.5', fs=6.2)
    note(ax, 436, 90, 'own 75×15 flat', fs=6.2, ha='center')

    ax = fig.add_axes([0.75, 0.55, 0.23, 0.36]); clean(ax)
    viewlabel(ax, 'Y-NUT DRIVE SPACER — 2 off')
    fill(ax, outline(['Y_nut_drive_spacer_left_lower_15mm_steel'], 'y', 'x'), fc='#c5cbd3')
    ax.set_xlim(480, 565); ax.set_ylim(-95, -5)
    dh(ax, 501, 541, -12, '40', ext_from=-22)
    dv(ax, -74, -22, 490, '52', ext_from=501)
    ld(ax, (509, -68), (520, -88), '4× Ø5.5', fs=6.2)
    note(ax, 528, -40, '2 layers\n15 + 14 = 29', fs=6.2, ha='center')

    prefixes=('X_carriage_horizontal','X_carriage_vertical','X_carriage_solid_spacer')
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
    a.set_title('ISOMETRIC — steel X carriage only', fontsize=8, fontweight='bold', loc='left', color=NAVY)
    return fig

def page_z(num, total):
    fig = new_page('Steel Z Slide, Backing Bars, Router Mount and Laser Bracket', 'Z slide: 2× 100×10×145 steel flat bars. Backing bars: 2× 25×25×250 steel. Purchased 65 mm router mount. Laser bracket: 1 offcut of own 100×75×6 angle.', num, total)

    ax = fig.add_axes([0.02, 0.06, 0.34, 0.85]); clean(ax)
    viewlabel(ax, 'Z SLIDE — front face')
    fill(ax, outline(['Z_slide_lower_100x10_steel','Z_slide_upper_100x10_steel'], 'x', 'z'), fc='#dfe3e8')
    ax.set_xlim(365, 620); ax.set_ylim(78, 390)
    dh(ax, 437.5, 582.5, 92, '145', ext_from=108, above=False)
    dv(ax, 108, 208, 410, '100', ext_from=437.5)
    dv(ax, 248, 348, 410, '100', ext_from=437.5)
    dv(ax, 208, 248, 410, '40', ext_from=437.5)
    ld(ax, (455, 338.5), (425, 378), '12× Ø5.5 cbore Ø9.2 × 3.5\nbacking bars, X = 455, 565', fs=5.8, ha='left')
    ld(ax, (447, 272), (500, 228), '4× Ø5.5 laser', fs=6.0, ha='left')
    ld(ax, (528, 135), (588, 145), 'router\n4× Ø6.5\ncbore 4.5\nfrom back', fs=5.8, ha='left')
    ld(ax, (530, 283), (585, 310), '4× Ø5.5\nZ nut', fs=6.0)

    ax = fig.add_axes([0.38, 0.55, 0.28, 0.36]); clean(ax)
    viewlabel(ax, 'Z BACKING BAR — rail side')
    fill(ax, outline(['Z_rail_backing_bar_left_25x25x250_steel'], 'x', 'z'), fc='#c5cbd3')
    from matplotlib.patches import Circle
    for z in (139.5,199.5,259.5,319.5):
        ax.add_patch(Circle((455,z),1.65,fc='white',ec='black',lw=.5,zorder=4))
    for x,zs in ((455,(120.5,174.5,190,284.5,300,338.5)),(447,(198,272)),(463,(198,272))):
        for z in zs:
            ax.add_patch(Circle((x,z),2.1,fc='none',ec='#b00020',lw=.6,ls='--',zorder=4))
    ax.set_xlim(415, 480); ax.set_ylim(35, 380)
    dv(ax, 104.5, 354.5, 430, '250', ext_from=442.5)
    dh(ax, 442.5, 467.5, 365, '25', ext_from=354.5)
    note(ax, 455, 95, '25×25 steel square bar', fs=6.2, ha='center')
    fig.text(0.395,0.575,'Rail side: 4× M4 tapped, Ø3.3, 10 deep; Z = 139.5, 199.5, 259.5, 319.5\nFront side (red): 6× M5 tapped, Ø4.2; Z = 120.5, 174.5, 190, 284.5, 300, 338.5\nLeft bar only: 4× M5 for laser at X = 447, 463; Z = 198, 272',fontsize=6.0,va='center',linespacing=1.3)

    ax = fig.add_axes([0.68, 0.55, 0.30, 0.36]); clean(ax)
    viewlabel(ax, 'PURCHASED 65 mm ROUTER MOUNT — from above')
    dy=-10.0
    fill(ax, outline(['router_clamp_65mm_purchased_mount'], 'x', 'y'), fc='#c5cbd3')
    ax.set_aspect('equal')
    ax.set_xlim(455, 600); ax.set_ylim(390+dy, 496+dy)
    ld(ax, (510, 444+dy), (548, 425+dy), 'standard 65 mm\nrouter mount', fs=5.8)
    note(ax, 560, 490+dy, 'Drill Z slide to match\nthe bought mount.\nModelled pattern:\n4× M6, X = 492, 528\nZ = 135, 155', fs=5.4, va='top')

    LB = 'laser_bracket_compact_L_mount_100x75x6_angle'
    ax = fig.add_axes([0.365, 0.19, 0.205, 0.30]); clean(ax)
    viewlabel(ax, 'LASER BRACKET — front view')
    fill(ax, outline([LB], 'x', 'z', (465.5, 471.5), 'y'), fc='#c5cbd3')
    ax.plot([415.5, 415.5], [185, 285], color='#555', lw=.5, zorder=3)
    dh(ax, 409.5, 471.5, 293, '62', ext_from=285, fs=6.2)
    dv(ax, 185, 285, 400, '100', ext_from=409.5, fs=6.2)
    chain_v(ax, [185, 198, 272, 285], 479, ext_from=471.5, fs=5.6, right=True)
    note(ax, 447, 251, '6 thick', fs=6.2, ha='center')
    ax.set_xlim(391, 487); ax.set_ylim(178, 301)

    ax = fig.add_axes([0.575, 0.19, 0.215, 0.30]); clean(ax)
    viewlabel(ax, 'LASER BRACKET — from above')
    from matplotlib.patches import Rectangle
    fill(ax, outline([LB], 'x', 'y'), fc='#c5cbd3')
    fill(ax, outline(['laser_module_2x_12mm_spacer_sleeves'], 'x', 'y'), fc='#d8c08c', zorder=3)
    ax.add_patch(Rectangle((427.5, 425.5), 40, 40, fc='none', ec='#9b2d88', lw=.8, ls='--', zorder=4))
    ax.plot([409.5, 405.5], [440, 440], color='#333', lw=1.2, zorder=4)
    dh(ax, 409.5, 471.5, 412, '62', ext_from=425.5, above=False, fs=6.2)
    dv(ax, 425.5, 471.5, 401, '46', ext_from=409.5, fs=6.2)
    ld(ax, (418.43, 462.57), (437, 483), 'R10 root fillet — keep', fs=6.0)
    note(ax, 447.5, 447, '40×40\nlaser', fs=6.0, ha='center', color='#812071')
    ax.set_xlim(391, 480); ax.set_ylim(402, 491)

    colors={LB:[75,125,180,255], 'laser_module_5W_diode_40x40x120':[85,85,92,255],
            'laser_module_2x_12mm_spacer_sleeves':[210,170,70,255]}
    iso_parts=[PM[n] for n in PM if n.startswith('laser_') and n not in
               ('laser_module_5W_diode_40x40x120','laser_focus_lens_housing')]
    img, pr=render(iso_parts,elev=25,azim=-55,width=1000,colors=colors)
    ax=fig.add_axes([0.795,0.19,0.19,0.30]); show_img(ax,img,pr)
    ax.set_title('ISOMETRIC — laser removed',fontsize=8.2,fontweight='bold',loc='left',color=NAVY)
    fig.text(0.385,0.170,
             'Back leg: 4× Ø5.5 through, counterbore Ø9 × 3.5 on front. Holes 37.5 and 53.5 from left outer edge (X = 447, 463); Z = 198, 272.\n'
             'Use 4× M5×20 low-head screws, head height ≤ 3.5, through the Z slide into tapped holes in the left backing bar. Fit before the laser.\n'
             'Side leg: 2× Ø4.5 holes, 31.5 from back outer face (Y = 440); 30 and 70 above bottom (Z = 215, 255). Match to the purchased laser.\n'
             'Dashed outline: 40×40 laser against the back leg. Fix it with 2× M4 screws through 12 mm spacer sleeves, choosing screw length to suit.\n'
             'Laser bracket: one 100 mm offcut of own 100×75×6 angle. Trim the 100 mm leg to 62 and the 75 mm leg to 46, measuring from the outer corner.',
             fontsize=6.8,va='top',linespacing=1.5)
    return fig
