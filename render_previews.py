"""Render all v6.1 audited previews + individual gantry option close-ups + 3-option comparison sheet."""
import os
import json
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from build_model import build_router
from raster import render_ortho, project_point

OUT = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(OUT, "gantry-options", "gantry-options-summary.json")) as _f:
    SUMMARY = json.load(_f)
MASS = {k: SUMMARY[k]["mass_kg"]["total"] for k in SUMMARY}
GANTRY_MASS = {k: SUMMARY[k]["mass_kg"]["gantry_group"] for k in SUMMARY}
OPT_DIR = os.path.join(OUT, "gantry-options")
os.makedirs(OPT_DIR, exist_ok=True)

def load_font(size, bold=False):
    path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()

F_TITLE = load_font(32, True)
F_SUB = load_font(20, False)
F_LBL = load_font(22, True)
F_DIM = load_font(19, True)
F_SM = load_font(17, False)

def dim_line(draw, p1, p2, label, color=(20, 60, 140), offset=(0, -24)):
    draw.line([p1, p2], fill=color, width=3)
    for x, y in (p1, p2):
        draw.ellipse((x - 4, y - 4, x + 4, y + 4), fill=color)
    mx, my = (p1[0] + p2[0]) / 2 + offset[0], (p1[1] + p2[1]) / 2 + offset[1]
    bb = draw.textbbox((mx, my), label, font=F_DIM, anchor="mm")
    draw.rectangle((bb[0] - 4, bb[1] - 2, bb[2] + 4, bb[3] + 2), fill=(255, 255, 255))
    draw.text((mx, my), label, fill=color, font=F_DIM, anchor="mm")

def filter_bbox(parts, x0, x1, y0, y1, z0=-50, z1=600):
    out = []
    for p in parts:
        if p["group"] == "reference":
            continue
        b = p["mesh"].bounds
        if b[1, 0] >= x0 and b[0, 0] <= x1 and b[1, 1] >= y0 and b[0, 1] <= y1 and b[1, 2] >= z0 and b[0, 2] <= z1:
            out.append(p)
    return out

def clip_mesh_xy(parts, x0, x1, y0, y1):
    """Clip long spanning parts cleanly to an XY window for tight close-up renders."""
    from cad_lib import box, inter
    clip_box = box(x0, x1, y0, y1, -50, 650)
    out = []
    for p in parts:
        if p["group"] == "reference":
            continue
        b = p["mesh"].bounds
        if b[1, 0] < x0 or b[0, 0] > x1 or b[1, 1] < y0 or b[0, 1] > y1:
            continue
        if b[0, 0] < x0 - 5 or b[1, 0] > x1 + 5 or b[0, 1] < y0 - 5 or b[1, 1] > y1 + 5:
            try:
                cm = inter(p["mesh"], clip_box)
                if cm is not None and len(cm.faces) > 0:
                    q = dict(p); q["mesh"] = cm
                    out.append(q)
            except Exception:
                out.append(p)
        else:
            out.append(p)
    return out

# Build Option A (main model)
resA = build_router("A")
PARTS_A = resA["PARTS"]
MACH_A = [p for p in PARTS_A if p["group"] != "reference"]
ctxA = resA["ctx"]

# ------------------------------------------------------------------ 1. ISOMETRIC (MAIN OPTION A)
iso_arr, _ = render_ortho(PARTS_A, elev=26, azim=-52, width=1800, margin=0.07)
iso_img = Image.fromarray(iso_arr)
W, H = iso_img.size
canvas = Image.new("RGB", (W, H + 150), (255, 255, 255))
canvas.paste(iso_img, (0, 100))
d = ImageDraw.Draw(canvas)
d.rectangle((0, 0, W, 96), fill=(20, 35, 58))
d.text((32, 18), "Open-Bottom Sit-on-Top CNC Router — v6.1 Audited Bolted Model (Option A Main)", fill=(255, 255, 255), font=F_TITLE)
d.text((32, 60), f"Monolithic Owned 100x75x6 Angle Gantry + 4x M8 Tie Rods + Internal Rail Backing Strips + Outboard Hold-Downs | {MASS['A']:.1f} kg", fill=(205, 220, 240), font=F_SUB)
d.text((32, H + 112), f"{len(PARTS_A)} parts (1:1)  |  Travel: 682.0 X x 738.5 Y x 100.0 Z mm  |  Flush Z=0 bottom  |  {len(SUMMARY['A']['intra_group_clashes'])} intra-group & {len(SUMMARY['A']['collisions_27_corners'])} 27-corner clashes", fill=(45, 55, 70), font=F_SM)
canvas.save(os.path.join(OUT, "preview-isometric.png"))
print("Saved preview-isometric.png")

# ------------------------------------------------------------------ 2. ORTHOGRAPHIC PLAN (MAIN OPTION A)
top_b = (np.array([1, 0, 0.0]), np.array([0, 1, 0.0]), np.array([0, 0, -1.0]))
front_b = (np.array([1, 0, 0.0]), np.array([0, 0, 1.0]), np.array([0, 1, 0.0]))
right_b = (np.array([0, 1, 0.0]), np.array([0, 0, 1.0]), np.array([-1, 0, 0.0]))

top_arr, top_p = render_ortho(MACH_A, basis=top_b, width=1050, margin=0.09)
front_arr, front_p = render_ortho(MACH_A, basis=front_b, width=1050, margin=0.09)
right_arr, right_p = render_ortho(MACH_A, basis=right_b, width=1050, margin=0.09)

top_im = Image.fromarray(top_arr); dt = ImageDraw.Draw(top_im)
dim_line(dt, project_point([0, 0, 50], top_p), project_point([1020, 0, 50], top_p), "1020 mm (X frame)", offset=(0, 26))
dim_line(dt, project_point([0, 0, 50], top_p), project_point([0, 1120, 50], top_p), "1120 mm (Y frame)", offset=(105, 0))
dt.text((20, 14), "TOP VIEW (PLAN)", fill=(20, 35, 58), font=F_LBL)

front_im = Image.fromarray(front_arr); df = ImageDraw.Draw(front_im)
dim_line(df, project_point([0, 0, 0], front_p), project_point([1020, 0, 0], front_p), "1020 mm outer (920 clear)", offset=(0, 28))
dim_line(df, project_point([1020, 500, 0], front_p), project_point([1020, 500, 576], front_p), "576 mm max Z", offset=(85, 0))
df.text((20, 14), "FRONT ELEVATION (+Y)", fill=(20, 35, 58), font=F_LBL)

right_im = Image.fromarray(right_arr); dr = ImageDraw.Draw(right_im)
dim_line(dr, project_point([1020, 0, 0], right_p), project_point([1020, 1120, 0], right_p), "1120 mm frame", offset=(0, 28))
dim_line(dr, project_point([510, 443.5, 88], right_p), project_point([510, 616.5, 88], right_p), "173 mm Y-block c/c", offset=(0, -24), color=(180, 40, 40))
dr.text((20, 14), "RIGHT SIDE ELEVATION (-X)", fill=(20, 35, 58), font=F_LBL)

TW, TH = top_im.size
RW = max(front_im.width, right_im.width)
SW, SH = TW + RW + 40, max(TH, front_im.height + right_im.height + 24) + 120
sheet = Image.new("RGB", (SW, SH), (255, 255, 255))
ds = ImageDraw.Draw(sheet)
ds.rectangle((0, 0, SW, 88), fill=(20, 35, 58))
ds.text((28, 16), "Orthographic Engineering Sheet — Open-Bottom CNC Router v6.1 (Option A)", fill=(255, 255, 255), font=F_TITLE)
ds.text((28, 56), f"Travel: 682.0 X x 738.5 Y x 100.0 Z mm  |  Bit tip: +25 -> -75 mm  |  Under-gantry: 88 mm  |  {MASS['A']:.1f} kg", fill=(205, 220, 240), font=F_SUB)
sheet.paste(top_im, (16, 100))
sheet.paste(front_im, (TW + 28, 100))
sheet.paste(right_im, (TW + 28, 100 + front_im.height + 20))
sheet.save(os.path.join(OUT, "preview-orthographic-plan.png"))
print("Saved preview-orthographic-plan.png")

# ------------------------------------------------------------------ 3. X-CARRIAGE & Z-AXIS CLOSE-UP
XZ_PARTS = [p for p in PARTS_A if p["group"] in ("xcar", "zslide") or "gantry_beam" in p["name"] or "X_HGR20" in p["name"] or "X_SFU1605" in p["name"]]
top_bounds = (np.array([340.0, 395.0]), np.array([680.0, 665.0]))
xz_top, _ = render_ortho(XZ_PARTS, basis=top_b, width=780, margin=0.07, bounds=top_bounds)
im_t = Image.fromarray(xz_top); ImageDraw.Draw(im_t).text((16, 12), "1. TOP-DOWN (CENTRED X NUT, 0 CLASH)", fill=(20, 35, 58), font=F_DIM)

side_bounds = (np.array([385.0, 20.0]), np.array([660.0, 590.0]))
xz_side, _ = render_ortho(XZ_PARTS, basis=right_b, width=580, margin=0.07, bounds=side_bounds)
im_s = Image.fromarray(xz_side); ImageDraw.Draw(im_s).text((16, 12), "2. RIGHT PROFILE (SPINE Z<=460 CLEARS MOTOR)", fill=(20, 35, 58), font=F_DIM)

xz_iso_parts = [p for p in PARTS_A if p["group"] in ("xcar", "zslide")]
xz_iso, _ = render_ortho(xz_iso_parts, elev=20, azim=-135, width=740, margin=0.08)
im_i = Image.fromarray(xz_iso); ImageDraw.Draw(im_i).text((16, 12), "3. ISOMETRIC (BOLTED STEEL CARRIAGE)", fill=(20, 35, 58), font=F_DIM)

CW = im_t.width + im_s.width + im_i.width + 48
CH = max(im_t.height, im_s.height, im_i.height) + 120
closeup = Image.new("RGB", (CW, CH), (255, 255, 255))
dc = ImageDraw.Draw(closeup)
dc.rectangle((0, 0, CW, 88), fill=(20, 35, 58))
dc.text((28, 16), "Steel X Carriage & Z Axis — v6.1", fill=(255, 255, 255), font=F_TITLE)
dc.text((28, 56), "100x75x6 angle X carriage + 19x2 tube sleeves | Z slide B: two 100x75x6 angles on the Z blocks | Spine trimmed to Z=460 | 100.0 mm Z travel", fill=(205, 220, 240), font=F_SM)
closeup.paste(im_t, (12, 100)); closeup.paste(im_s, (im_t.width + 24, 100)); closeup.paste(im_i, (im_t.width + im_s.width + 36, 100))
closeup.save(os.path.join(OUT, "preview-xz-closeup.png"))
print("Saved preview-xz-closeup.png")

# ------------------------------------------------------------------ 4. Y BRACKET & OUTBOARD HOLD-DOWN CLOSE-UP
ybr_parts = clip_mesh_xy(filter_bbox(PARTS_A, -120, 160, -30, 310, 0, 120), -120, 160, -30, 310)
ybr_1, _ = render_ortho(ybr_parts, elev=28, azim=-130, width=900, margin=0.08)
ybr_2, _ = render_ortho(ybr_parts, elev=22, azim=-45, width=900, margin=0.08)
im_y1, im_y2 = Image.fromarray(ybr_1), Image.fromarray(ybr_2)
ImageDraw.Draw(im_y1).text((16, 12), "OUTSIDE 3/4: BF12 CLEAR OF 10 mm FILLET + OUTBOARD CLAMP SLOT", fill=(20, 35, 58), font=F_DIM)
ImageDraw.Draw(im_y2).text((16, 12), "FRONT 3/4: CONTINUOUS 282 mm ANGLE, FULL 100 mm FOOT", fill=(20, 35, 58), font=F_DIM)
YW = im_y1.width + im_y2.width + 36
YH = max(im_y1.height, im_y2.height) + 120
ysh = Image.new("RGB", (YW, YH), (255, 255, 255))
dy = ImageDraw.Draw(ysh)
dy.rectangle((0, 0, YW, 88), fill=(20, 35, 58))
dy.text((24, 16), "Combined Y Screw & Hold-Down Angle — 4 x M10 Through-Bolts (v6.1)", fill=(255, 255, 255), font=F_TITLE)
dy.text((24, 56), "Y screw X=-48, Z=31 | Real r1=10 mm fillet | BF12/BK12 tapped into 6 mm foot (flush Z=0) | Hold-down slot X=-89 (outboard)", fill=(205, 220, 240), font=F_SM)
ysh.paste(im_y1, (12, 100)); ysh.paste(im_y2, (im_y1.width + 24, 100))
ysh.save(os.path.join(OUT, "preview-y-bracket-closeup.png"))
print("Saved preview-y-bracket-closeup.png")

# ------------------------------------------------------------------ 5. GANTRY OPTIONS A, B, C INDIVIDUAL CLOSE-UPS + COMPARISON
OPT_INFO = {
    "A": ("Option A (Recommended): Monolithic Owned 100x75x6 Angle + 4x M8 Tie Rods",
          f"{MASS['A']:.1f} kg total ({GANTRY_MASS['A']:.1f} kg gantry) | 88 mm clearance | 1-piece L upright + bolted outrigger + rear shear stop"),
    "B": ("Option B: Beam-on-Top Saddle + Vertical M10 Through-Bolts & Crush Sleeves",
          f"{MASS['B']:.1f} kg total ({GANTRY_MASS['B']:.1f} kg gantry) | 90 mm clearance | Zero tie rods, zero BK12 window cut, zero fillet grinding"),
    "C": ("Option C: Deep 10 mm Side Plate + Twin 100x75x6 Cleats + 4x M8 Tie Rods",
          f"{MASS['C']:.1f} kg total ({GANTRY_MASS['C']:.1f} kg gantry) | 90 mm clearance | Full 110 mm cheek, no outrigger, 12x M8 cleat bolts/side"),
}

comp_panels = []
for opt in ("A", "B", "C"):
    res = resA if opt == "A" else build_router(opt)
    pts = res["PARTS"]
    # Left gantry end close-up (outside front-left & inside rear-left)
    left_pts = clip_mesh_xy(filter_bbox(pts, -110, 160, 370, 710, 0, 250), -110, 160, 370, 710)
    right_pts = clip_mesh_xy(filter_bbox(pts, 860, 1220, 370, 710, 0, 250), 860, 1220, 370, 710)
    l_out, _ = render_ortho(left_pts, elev=24, azim=-132, width=820, margin=0.08)
    r_out, _ = render_ortho(right_pts, elev=24, azim=-48, width=820, margin=0.08)
    im_l, im_r = Image.fromarray(l_out), Image.fromarray(r_out)
    ImageDraw.Draw(im_l).text((16, 12), f"OPTION {opt} — LEFT GANTRY END (OUTSIDE 3/4)", fill=(20, 35, 58), font=F_DIM)
    ImageDraw.Draw(im_r).text((16, 12), f"OPTION {opt} — RIGHT GANTRY END + X BK12/MOTOR", fill=(20, 35, 58), font=F_DIM)

    GW = im_l.width + im_r.width + 36
    GH = max(im_l.height, im_r.height) + 120
    gsh = Image.new("RGB", (GW, GH), (255, 255, 255))
    dg = ImageDraw.Draw(gsh)
    dg.rectangle((0, 0, GW, 88), fill=(20, 35, 58))
    dg.text((24, 16), OPT_INFO[opt][0], fill=(255, 255, 255), font=F_TITLE)
    dg.text((24, 56), OPT_INFO[opt][1], fill=(205, 220, 240), font=F_SM)
    gsh.paste(im_l, (12, 100)); gsh.paste(im_r, (im_l.width + 24, 100))
    out_p = os.path.join(OPT_DIR, f"gantry-option-{opt}-closeup.png")
    gsh.save(out_p)
    print(f"Saved {out_p}")

    if opt == "A":
        gsh.save(os.path.join(OUT, "preview-right-gantry-closeup.png"))
        print("Saved preview-right-gantry-closeup.png")

    # Panel for 3-option comparison sheet
    p_arr, _ = render_ortho(left_pts, elev=24, azim=-135, width=640, margin=0.08)
    comp_panels.append((opt, Image.fromarray(p_arr)))

# Compose 3-option comparison sheet
PW = sum(im.width for _, im in comp_panels) + 48
PH = max(im.height for _, im in comp_panels) + 235
comp = Image.new("RGB", (PW, PH), (255, 255, 255))
dc2 = ImageDraw.Draw(comp)
dc2.rectangle((0, 0, PW, 92), fill=(20, 35, 58))
dc2.text((28, 16), "Bolted Gantry Alternatives — Side-by-Side Comparison (v6.1 Audited, 0 Clashes)", fill=(255, 255, 255), font=F_TITLE)
dc2.text((28, 56), "All 3 options share identical travel (682 x 738.5 x 100 mm), flush Z=0 bottom, internal rail backing strips & 0 collisions", fill=(205, 220, 240), font=F_SUB)

x_cur = 12
SHORT = {
    "A": ("OPTION A (RECOMMENDED)", "Owned 100x75x6 angle + 4x M8 tie rods", f"{MASS['A']:.1f} kg | Uses owned 100x75x6 angle", "Fewest parts, zero foot-to-upright joint"),
    "B": ("OPTION B (EASIEST BUILD)", "Beam-on-top + vert M10 & sleeves", f"{MASS['B']:.1f} kg | Existing 100x75x6 + 10 mm plate", "No tie rods, no BK12 cutout, no grinding"),
    "C": ("OPTION C (MAX CHEEK)", "10 mm side plate + twin cleats + rods", f"{MASS['C']:.1f} kg | Existing 100x75x6 + 10 mm plate", "Full 110 mm cheek, no outrigger, heavier"),
}
for opt, im in comp_panels:
    comp.paste(im, (x_cur, 102))
    y_txt = 102 + im.height + 8
    dc2.rectangle((x_cur, y_txt, x_cur + im.width, PH - 10), fill=(242, 246, 252), outline=(180, 195, 215))
    t0, t1, t2, t3 = SHORT[opt]
    dc2.text((x_cur + 14, y_txt + 8), t0, fill=(20, 50, 110) if opt == "A" else (35, 45, 60), font=F_DIM)
    dc2.text((x_cur + 14, y_txt + 34), t1, fill=(35, 45, 60), font=F_SM)
    dc2.text((x_cur + 14, y_txt + 56), t2, fill=(55, 65, 80), font=F_SM)
    dc2.text((x_cur + 14, y_txt + 78), t3, fill=(55, 65, 80), font=F_SM)
    x_cur += im.width + 12

comp_path = os.path.join(OPT_DIR, "gantry-options-comparison.png")
comp.save(comp_path)
print(f"Saved {comp_path}")

# ------------------------------------------------------------------ 6. ONE-PIECE LASER BRACKET
laser_close = []
for p in PARTS_A:
    n = p["name"]
    if n.startswith(("laser_", "Z_slide_angle", "router_")):
        q = dict(p)
        if n.startswith("laser_bracket_compact"):
            q["color"] = [75, 125, 180, 255]
        laser_close.append(q)

def laser_render(parts, azim):
    arr, _ = render_ortho(parts, elev=25, azim=azim, width=900, margin=0.08)
    return Image.fromarray(arr)

bare = [p for p in laser_close if not p["name"].startswith(("laser_module_", "laser_focus_")) and
        (p["name"].startswith("laser_") or p["name"].startswith("Z_slide_angle"))]
l1 = laser_render(bare, -55)
l2 = laser_render(laser_close, -55)
LW = l1.width + l2.width + 36
LH = max(l1.height, l2.height) + 160
ls = Image.new("RGB", (LW, LH), (255, 255, 255))
dl = ImageDraw.Draw(ls)
dl.rectangle((0, 0, LW, 88), fill=(20, 35, 58))
dl.text((24, 16), "Laser Bracket - One Piece of 100x75x6 Angle", fill=(255, 255, 255), font=F_TITLE)
dl.text((24, 56), "100 mm long | Mounting leg trimmed to 50 mm, forward leg 75 mm | 10 mm root fillet retained | 3 x M5 bolts into the left Z angle back leg", fill=(205, 220, 240), font=F_SUB)
ls.paste(l1, (12, 140)); ls.paste(l2, (l1.width + 24, 140))
dl.text((24, 104), "1. BRACKET BOLTED TO LEFT Z-ANGLE BACK LEG (LASER REMOVED)", fill=(20, 35, 58), font=F_DIM)
dl.text((l1.width + 36, 104), "2. 40 x 40 LASER AND ROUTER FITTED", fill=(20, 35, 58), font=F_DIM)
ls.save(os.path.join(OUT, "preview-laser-bracket.png"))
print("Saved preview-laser-bracket.png")

# ------------------------------------------------------------------ REAR CLOSE-UP: v6.1 ANGLE X CARRIAGE
# Viewed from behind (gantry side). The beam is left out so the return legs, sleeves and X blocks are visible.
rear_all = [p for p in PARTS_A if (p["group"] == "xcar" and not p["name"].startswith("Z_NEMA")) or p["name"].startswith(("X_HGR20_rail", "X_SFU1605_ballscrew"))]
rear_bare = [p for p in rear_all if not p["name"].startswith(("X_HGR20_rail", "X_SFU1605_ballscrew"))]
r1, _ = render_ortho(rear_all, elev=30, azim=45, width=1000, margin=0.06)
r2, _ = render_ortho(rear_bare, elev=25, azim=60, width=1000, margin=0.06)
im_r1 = Image.fromarray(r1); ImageDraw.Draw(im_r1).text((16, 12), "1. REAR-RIGHT, WITH X RAILS AND SCREW", fill=(20, 35, 58), font=F_DIM)
im_r2 = Image.fromarray(r2); ImageDraw.Draw(im_r2).text((16, 12), "2. REAR-LEFT, RAILS AND X SCREW REMOVED: SLEEVES, BLOCKS, NUT HOUSING", fill=(20, 35, 58), font=F_DIM)
RW = im_r1.width + im_r2.width + 36
RH = max(im_r1.height, im_r2.height) + 160
rs = Image.new("RGB", (RW, RH), (255, 255, 255))
dr = ImageDraw.Draw(rs)
dr.rectangle((0, 0, RW, 88), fill=(20, 35, 58))
dr.text((24, 16), "Angle X Carriage from Behind - v6.1", fill=(255, 255, 255), font=F_TITLE)
dr.text((24, 56), "Two own 100x75x6 angles, 230 long, 75 return legs pointing back | 16 x 19x2 tube sleeves, 15 long, one per X-block M5 bolt | Gantry beam hidden for clarity", fill=(205, 220, 240), font=F_SM)
rs.paste(im_r1, (12, 140)); rs.paste(im_r2, (im_r1.width + 24, 140))
rs.save(os.path.join(OUT, "preview-x-carriage-rear-closeup.png"))
print("Saved preview-x-carriage-rear-closeup.png")
