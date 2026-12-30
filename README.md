# Sit-on-Top CNC Router

An open-bottom, sit-on-top CNC router of the 600×900 class. The frame stands directly on the workpiece, so the machine can be moved along a large sheet instead of holding the work inside a bed. The current design is **v6.3 with gantry option A**. All fabricated parts are steel, and every joint is bolted.

![Isometric view](preview-isometric.png)

## Key specifications

| Item | Value |
| :--- | :--- |
| Frame | 50×50×3 mm steel SHS, 1020 × 1120 × 50 mm outside |
| Inside opening | 920 × 1020 mm |
| Usable travel | X 682 mm × Y 738.5 mm × Z 117 mm |
| Under-gantry clearance | 86 mm |
| Bit tip | +25 mm at home to −77.5 mm at full plunge (Z = 0 is the frame bottom) |
| Modelled mass | 98.73 kg total; 26.27 kg gantry group |
| Modelled parts | 234 (some fastener sets are grouped as one part) |
| Gantry A | Two owned 100×75×6 mm angle uprights (100 mm vertical, 75 mm horizontal); 100×50×2 mm beam clamped by four full-length M8 class 8.8 tie rods, torqued to 18 N·m |
| Corner angles | Four continuous 282 mm 100×75×6 mm angles, each carrying a Y screw support and a hold-down clamp slot |
| Linear motion | HGR20 rails and HGH20CA blocks on all three axes (4× 1000 mm + 2× 300 mm rails, 12 blocks); SFU1605 ballscrews |
| Electronics | DDCS V4.1 4-axis offline controller, MPG handwheel, DM542 stepper drivers, NEMA 23 motors |
| Carriage and Z slide | Two owned 100×75×6 mm angles (230 mm long, 75 mm return legs pointing back) as the horizontal X bars + three owned 75×6 mm vertical bars; 16 tube sleeves instead of solid spacers; two owned 75×6 mm lower carriage extensions; side verticals extended to 255 mm (Z 51…306) to back the 300 mm Z rails; Z slide B made from two owned 100×75×6 mm angles, 200 mm long + 6 mm 75×6 nut-bridge packer |
| Tooling | 65 mm router clamped by an owned 75×6 mm bent front strap; optional 5 W diode laser on a low, removable, ±15 mm slotted 100×75×6 angle bracket (3× M5; remove laser+bracket when routing, remove bit when lasering) |
| Bought steel | 3 full 6 m lengths only: 50×50×3 SHS, 20×6 flat, 19×2.0 round tube (R997.88 incl. VAT, November 2026 SA steel merchant list) |

The latest geometry check found no unintended clashes within assemblies or at any of the 27 travel test positions. The bottom of the machine is flush at Z = 0.

## X carriage and gantry, v6.1

The two 100×10 mm X carriage bars are replaced by two owned 100×75×6 mm angles, 230 mm long. The 100 mm faces stay at the old bar positions and keep the same holes; the 75 mm return legs point back toward the gantry, one below and one above the beam. The four solid 75×15 mm spacers are replaced by sixteen 15 mm sleeves cut from 19×2 mm tube, one per X-block M5 bolt (now M5×30). The X nut housing is backed directly by the angle face and bolted with 4× M5×16. The Z assembly sits 4 mm closer to the gantry, so the bit is at Y 441.5.

On the gantry, the Y nut drive spacer stacks were eight 29 mm sleeves from 19×2 mm tube (removed in v6.3, see below), the front web of each upright has one Ø50 mm lightening hole, and the four tie rods are M8 class 8.8 instead of M10.

## Z slide B and low slotted laser (v6.2)

The two 200 mm owned 100×75×6 mm Z angles (Z 100…300 at home) ride on four front-facing HGH20CA blocks (94.5 mm c/c) over 300 mm HGR20 rails fixed to the X carriage at X = 436 / 584 mm (148 mm spacing, aligned directly over the X blocks). Aligning the Z rails over the X blocks places the inner M5 block bolt heads 5.25 mm clear of the 10 mm angle root fillet (all 16 block bolts are standard M5×14 SHCS) and eliminates horizontal carriage bending. The left and right 75×6 mm carriage verticals extend upward to Z = 306 mm (255 mm long) to back the full 300 mm rails. A 6 mm 75×6 mm packer bridges the 6 mm forward shift between the nut bridge and the Z nut housing (4× M5×22 low-head).

The 5 W diode laser mounts on a removable 110 mm 100×75×6 mm L-bracket with ±15 mm vertical focus slots (2× M4×25 low-head + washers + 12 mm sleeves) and 3× M5×10 mounting bolts at X = 424 mm that stay accessible with the laser fitted. At nominal mid-slot (lens bottom Z = 80 mm at home) and 30 mm fixed focus on Z = 0 (ΔZ = −50 mm), the router collet nut clears the workpiece by 15.0 mm (spindle nose by 31.0 mm) with the bit removed. Workflow: remove the router bit before lasering; unbolt the 3× M5 bolts to remove the laser and bracket as one unit before routing.

At full plunge (−100 mm, bit at Y = 435.5 mm, Z = −75 mm), a 100 N load at the bit gives deflections of X 0.0035 mm, Y 0.0228 mm and Z 0.0062 mm (33% stiffer in Y and 41% stiffer in Z than v6.1). At 200 N these are X 0.0070 mm, Y 0.0455 mm and Z 0.0124 mm.

No 100×10 mm flat is bought. Bought 20×6 mm flat remains necessary for the four X/Y rail backing strips and the two gantry shear stops.

## Files

### Current design and documentation
- `cnc-router-v6-build-pack.pdf` — 16-page build pack: drawings, cut list, steel shopping list, fasteners and assembly order.
- `steel-stock-catalogue.md` — steel sizes and indicative prices.
- `rebuild-notes.md` — design decisions, calculations, gantry comparisons and revision history.
- `open-bottom-cnc-router.glb` — main 3D model, gantry A, in metres. Viewable directly on GitHub and in Blender.
- `open-bottom-cnc-router.obj`, `open-bottom-cnc-router.mtl` — the same model as an OBJ mesh in millimetres, with its materials.
- `gantry-options/` — GLB models and close-up renders of gantry options A, B and C, plus a comparison image and `gantry-options-summary.json`. B is a beam-on-top saddle; C uses deep side plates. All three share the combined corner angles.
- `preview-*.png` — current isometric view, orthographic views and close-ups, including `preview-laser-bracket.png`, `preview-x-carriage-rear-closeup.png` (v6.1 angle carriage from behind) and `preview-y-nut-bracket-v63.png` (v6.3 lowered Y-nut outrigger).
- `geometry-check-report.json` — dimensions, travel, mass and clash results for the main model.
- `mass-by-part.csv` — mass, material and moving group of every modelled part.

### Source code
- `build_model.py` — parametric model source; `build_router("A")`, `"B"` or `"C"`.
- `cad_lib.py` — basic mesh geometry helpers.
- `parts_drive.py` — ballscrews, bearing supports, couplers and motors.
- `corner3d/corner_geom.py` — frame-corner cleats, sleeves and fasteners used by the main model.
- `export_and_audit.py` — exports all three options, the main GLB/OBJ, mass CSV and geometry report.
- `check_laser_bracket.py` — laser bracket clearance, full-plunge and bolt-access checks; run automatically at the end of the export.
- `check_merged_angles.py` — additional continuous-travel clearance check for the combined corner angles; run automatically at the end of the export.
- `render_previews.py`, `raster.py` — preview rendering and the software rasterizer.
- `steel_calcs.py`, `drive_calcs.py` — carriage stiffness, thread and drive calculations; stiffness results are in `steel-calcs.json`.
- `buildpack/` — PDF generator; `build_all.py` assembles the pages.

### References and earlier versions
- `refs/` — component dimension images.
- `v1-centred-gantry/`, `v2-swept-gantry/` — archived earlier designs.
- `build-plan-and-sa-bom.md`, `build-plan-and-sa-bom.pdf`, `engineering-audit.md` — earlier build plan and audit.
- `bolted-corner-*`, `draw_corner.py`, `corner3d/` (except `corner_geom.py`) — earlier separate corner study.
- Other root scripts, `check-*.png` images and `limit_clearance.txt` are legacy helpers and checks from earlier versions.

## Version history

- **v1/v2** — Early welded or centred-gantry studies; v2 used a swept-back gantry.
- **v3** — Audited engineering model with a centred Z ballscrew, a stiffer X carriage and Z slide, and rear gantry gussets. Bolted frame corners were studied later in this revision.
- **v4** — Fully bolted rebuild following a full design audit, with gantry options A, B and C.
- **v6.0 (29 Dec 2026)** — Combines all revisions after the initial v4 rebuild:
  - Gantry A: 100×75×6 mm angle uprights with four full-length M10 tie rods.
  - Merged Y screw-bracket and hold-down angles into one continuous angle at each frame corner.
  - Steel conversion: all fabricated parts are steel, with no aluminium plates.
  - Steel consolidated to owned stock plus 4 bought full 6 m lengths: 50×50×3 SHS, 100×10 flat, 20×6 flat and 19×2 tube.
  - Z slide B: two 100×75×6 mm angles bolted to the Z blocks, with the router clamped between the forward legs.
  - Key numbers: 237 modelled parts, 100.16 kg, and 0.037 mm deflection at the bit (Y) under a 100 N load.

- **v6.1 (29 Dec 2026)** — Lighter X carriage and gantry:
  - X carriage: the two 100×10 mm bars are replaced by two owned 100×75×6 mm angles, 230 mm long, with the 75 mm return legs pointing back below and above the gantry beam.
  - The four solid 75×15 mm X carriage spacers are replaced by sixteen 15 mm sleeves from 19×2 mm tube; X-block bolts are now M5×30, X nut bolts M5×16.
  - Y nut drive spacer stacks replaced by eight 29 mm sleeves from 19×2 mm tube.
  - One Ø50 mm lightening hole in the front web of each gantry upright (three per side did not fit clear of the bolts).
  - Four tie rods changed from M10 to M8 class 8.8, torqued to 18 N·m.
  - Bought steel reduced to 3 full 6 m lengths: 50×50×3 SHS, 20×6 flat and 19×2 tube (R997.88 incl. VAT).
  - Key numbers: 235 modelled parts, 97.31 kg, and 0.034 mm deflection at the bit (Y) under a 100 N load.

- **v6.2 (30 Dec 2026)** — Shorter 200 mm Z slide, HGR20/HGH20CA on all axes, low removable slotted laser:
  - Z slide angles shortened from 250 mm to 200 mm (Z 100…300 at home); saves 0.81 kg on the angles while keeping the nut bridge above the router.
  - Z axis upgraded from HGR15/HGH15CA to HGR20/HGH20CA (300 mm rails, 94.5 mm block c/c) so all three axes share one rail and block size (12× HGH20CA total).
  - Z rails moved to X = 436 / 584 mm (148 mm spacing, directly over the X blocks): inner M5 block bolts sit 5.25 mm clear of the 10 mm angle root fillet (16× standard M5×14 SHCS), X-block bolt counterbores clear the Z rails by 3.4 mm, and the direct load path cuts Y deflection by 33%.
  - Left and right 75×6 mm X carriage verticals lengthened upward to Z = 306 mm (255 mm long) to back the full 300 mm Z rails; 6 mm 75×6 mm packer added behind the Z nut bridge for the +6 mm HGH20CA stack height (4× M5×22 low-head).
  - Rail U-channel cut through block end seals so rail bolt counterbores clear cleanly with zero false overlap.
  - Laser moved to a low, removable 110 mm 100×75×6 mm L-bracket with ±15 mm vertical focus slots and 3× M5×10 bolts at X = 424 mm (unbolts as one unit with laser fitted). Nominal lens Z = 80 mm at home → 15.0 mm collet-nut clearance at 30 mm focus on Z = 0 with bit removed; focus Z range −52.5 to +64.5 mm (up to +79.5 mm at +15 mm slot).
  - Key numbers: 236 modelled parts, 98.85 kg total (26.39 kg gantry, 15.66 kg X carriage, 9.65 kg Z slide), 0 clashes across 27 corners, 0.0228 mm Y deflection at 100 N (0.0455 mm at 200 N), drive safety factors Z 7.19× / X 5.48× / Y 7.13×.

- **v6.3 (30 Dec 2026)** — Y-nut outrigger flipped and lowered onto nut housing; 8 × 29 mm sleeves deleted:
  - Each Y-nut outrigger is the same 52 mm piece of owned 100×75×6 angle, turned so the 75 mm leg lies flat directly on top of the DSG16H nut housing (Z 51…57) and the 100 mm leg stands vertically against the outside of the upright (Z 51…151). The flat leg is modelled at its true 75 mm width (X −81…−6 on the left).
  - The eight 29 mm sleeves (four per side) between the outrigger and the nut housing are deleted.
  - The nut housings are bolted with 8× M5×16 instead of M5×42: 6 mm through the leg plus 10 mm into the DSG16H, whose modelled M5 holes are 12 mm deep.
  - The 4× M8×25 outrigger-to-upright bolts per side move from Z 108 / 138 to Z 106 / 136 (Y 506 / 532 unchanged). The lower row keeps the inside washers 2.0 mm above the upright root fillet (top Z 96); edge distances are at least 13 mm in Y and 15 mm to the top of the leg.
  - Key numbers: 234 modelled parts, 98.73 kg total (gantry 26.27 kg), 0 clashes across 27 corners. Steel carriage/Z slide deflection unchanged (Y 0.0228 mm at 100 N); whole-system Y deflection 0.130 mm at 100 N, unchanged to 0.0001 mm. Drive safety factors Z 7.19× / X 5.48× / Y 7.13×.
  - Bought steel unchanged: 3 full 6 m lengths, R997.88 incl. VAT. The 19×2 tube now yields 40 cuts instead of 48 (1,416 mm instead of 1,672 mm incl. kerf). Owned 100×75×6 angle unchanged at 2,985 mm.

Later tweaks will be numbered **v6.4, v6.5, …**.

## Rebuilding

Requires Python 3 with `numpy`, `trimesh`, `manifold3d`, `shapely`, `matplotlib`, `Pillow`, `scipy` and `networkx`.

```bash
python -m pip install numpy trimesh manifold3d shapely matplotlib pillow scipy networkx
python export_and_audit.py
python steel_calcs.py
python drive_calcs.py
python render_previews.py
cd buildpack
python build_all.py ../cnc-router-v6-build-pack.pdf  # creates or refreshes the drawing cache from the model
```

In the source model, X runs across the gantry, Y runs along the side rails and Z is up, all in millimetres.
