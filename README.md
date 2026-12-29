# Sit-on-Top CNC Router

An open-bottom, sit-on-top CNC router of the 600×900 class. The frame stands directly on the workpiece, so the machine can be moved along a large sheet instead of holding the work inside a bed. The current design is **v6.1 with gantry option A**. All fabricated parts are steel, and every joint is bolted.

![Isometric view](preview-isometric.png)

## Key specifications

| Item | Value |
| :--- | :--- |
| Frame | 50×50×3 mm steel SHS, 1020 × 1120 × 50 mm outside |
| Inside opening | 920 × 1020 mm |
| Usable travel | X 682 mm × Y 738.5 mm × Z 100 mm |
| Under-gantry clearance | 86 mm |
| Bit tip | +25 mm at home to −75 mm at full plunge (Z = 0 is the frame bottom) |
| Modelled mass | 97.31 kg total; 26.45 kg gantry group |
| Modelled parts | 235 (some fastener sets are grouped as one part) |
| Gantry A | Two owned 100×75×6 mm angle uprights (100 mm vertical, 75 mm horizontal); 100×50×2 mm beam clamped by four full-length M8 class 8.8 tie rods, torqued to 18 N·m |
| Corner angles | Four continuous 282 mm 100×75×6 mm angles, each carrying a Y screw support and a hold-down clamp slot |
| Linear motion | HGR20 rails on X and Y, HGR15 rails on Z; SFU1605 ballscrews |
| Electronics | DDCS V4.1 4-axis offline controller, MPG handwheel, DM542 stepper drivers, NEMA 23 motors |
| Carriage and Z slide | Two owned 100×75×6 mm angles (230 mm long, 75 mm return legs pointing back) as the horizontal X bars + three owned 75×6 mm vertical bars; 16 tube sleeves instead of solid spacers; two owned 75×6 mm lower carriage extensions; Z slide B made from two owned 100×75×6 mm angles, 250 mm long |
| Tooling | 65 mm router clamped by an owned 75×6 mm bent front strap; optional 5 W diode laser on an owned 100×75×6 angle bracket bolted to the left Z angle |
| Bought steel | 3 full 6 m lengths only: 50×50×3 SHS, 20×6 flat, 19×2.0 round tube (R997.88 incl. VAT, November 2026 SA steel merchant list) |

The latest geometry check found no unintended clashes within assemblies or at any of the 27 travel test positions. The bottom of the machine is flush at Z = 0.

## X carriage and gantry, v6.1

The two 100×10 mm X carriage bars are replaced by two owned 100×75×6 mm angles, 230 mm long. The 100 mm faces stay at the old bar positions and keep the same holes; the 75 mm return legs point back toward the gantry, one below and one above the beam. The four solid 75×15 mm spacers are replaced by sixteen 15 mm sleeves cut from 19×2 mm tube, one per X-block M5 bolt (now M5×30). The X nut housing is backed directly by the angle face and bolted with 4× M5×16. The Z assembly sits 4 mm closer to the gantry, so the bit is at Y 441.5.

On the gantry, the Y nut drive spacer stacks are eight 29 mm sleeves from 19×2 mm tube, the front web of each upright has one Ø50 mm lightening hole, and the four tie rods are M8 class 8.8 instead of M10.

## Z slide B

The two 250 mm Z rails are fixed to the X carriage, and the four Z guide blocks carry the two angles. An upper 75×6 mm tie holds the Z nut housing, and a lower 75×6 mm tie joins the angles behind the router. The front strap eliminates the purchased router mount.

At full plunge, a 100 N load at the bit gives deflections of X 0.0031 mm, Y 0.0340 mm and Z 0.0105 mm. At 200 N these are X 0.0063 mm, Y 0.0681 mm and Z 0.0209 mm (v6.0: 0.0027 / 0.0370 / 0.0111 mm and 0.0054 / 0.0740 / 0.0222 mm).

No 100×10 mm flat is bought. Bought 20×6 mm flat remains necessary for the four X/Y rail backing strips and the two gantry shear stops.

## Files

### Current design and documentation
- `cnc-router-v6-build-pack.pdf` — 16-page build pack: drawings, cut list, steel shopping list, fasteners and assembly order.
- `steel-stock-catalogue.md` — steel sizes and indicative prices.
- `rebuild-notes.md` — design decisions, calculations, gantry comparisons and revision history.
- `open-bottom-cnc-router.glb` — main 3D model, gantry A, in metres. Viewable directly on GitHub and in Blender.
- `open-bottom-cnc-router.obj`, `open-bottom-cnc-router.mtl` — the same model as an OBJ mesh in millimetres, with its materials.
- `gantry-options/` — GLB models and close-up renders of gantry options A, B and C, plus a comparison image and `gantry-options-summary.json`. B is a beam-on-top saddle; C uses deep side plates. All three share the combined corner angles.
- `preview-*.png` — current isometric view, orthographic views and close-ups, including `preview-laser-bracket.png` and `preview-x-carriage-rear-closeup.png` (v6.1 angle carriage from behind).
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

Later tweaks will be numbered **v6.2, v6.3, …**.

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
