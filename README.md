# Sit-on-Top CNC Router

An open-bottom, sit-on-top CNC router of the 600×900 class. The frame stands directly on the workpiece, so the machine can be moved along a large sheet instead of holding the work inside a bed. The current design is **v4 with gantry option A**. All fabricated parts are steel, and every joint is bolted.

![Isometric view](preview-isometric.png)

## Key specifications

| Item | Value |
| :--- | :--- |
| Frame | 50×50×3 mm steel SHS, 1020 × 1120 × 50 mm outside |
| Inside opening | 920 × 1020 mm |
| Usable travel | X 682 mm × Y 738.5 mm × Z 100 mm |
| Under-gantry clearance | 88 mm |
| Bit tip | +25 mm at home to −75 mm at full plunge (Z = 0 is the frame bottom) |
| Modelled mass | 101.65 kg total; 29.98 kg gantry group |
| Modelled parts | 236 (some fastener sets are grouped as one part) |
| Gantry A | Two 100×100×8 mm angle uprights; 100×50×2 mm beam clamped by four full-length M10 class 8.8 tie rods |
| Corner angles | Four continuous 282 mm 100×75×6 mm angles, each carrying a Y screw support and a hold-down clamp slot |
| Linear motion | HGR20 rails on X and Y, HGR15 rails on Z; SFU1605 ballscrews |
| Electronics | DDCS V4.1 4-axis offline controller, MPG handwheel, DM542 stepper drivers, NEMA 23 motors |
| Carriage and Z slide | 8 mm steel flat-bar X carriage; two 100×10 mm steel horizontal Z slide bars on 25×25 mm steel backing bars |
| Tooling | Purchased 65 mm router mount and an optional 5 W diode laser on a bolted bracket cut from own 100×75×6 angle |

The latest geometry check found no unintended clashes within assemblies or at any of the 27 travel test positions. The bottom of the machine is flush at Z = 0.

## Files

### Current design and documentation
- `cnc-router-v4-build-pack.pdf` — 16-page build pack: drawings, cut list, steel shopping list, fasteners and assembly order.
- `steel-stock-catalogue.md` — steel sizes confirmed against Steel & Pipes and Macsteel, with indicative prices.
- `rebuild-notes.md` — design decisions, calculations, gantry comparisons and revision history.
- `open-bottom-cnc-router.glb` — main 3D model, gantry A, in metres. Viewable directly on GitHub and in Blender.
- `open-bottom-cnc-router.obj`, `open-bottom-cnc-router.mtl` — the same model as an OBJ mesh in millimetres, with its materials.
- `gantry-options/` — GLB models and close-up renders of gantry options A, B and C, plus a comparison image and `gantry-options-summary.json`. B is a beam-on-top saddle; C uses deep side plates. All three share the combined corner angles.
- `preview-*.png` — current isometric view, orthographic views and close-ups, including `preview-laser-bracket.png`.
- `geometry-check-report.json` — dimensions, travel, mass and clash results for the main model.
- `mass-by-part.csv` — mass, material and moving group of every modelled part.

### Source code
- `build_model.py` — parametric model source; `build_router("A")`, `"B"` or `"C"`.
- `cad_lib.py` — basic mesh geometry helpers.
- `parts_drive.py` — ballscrews, bearing supports, couplers and motors.
- `corner3d/corner_geom.py` — frame-corner cleats, sleeves and fasteners used by the main model.
- `export_and_audit_v4.py` — exports all three options, the main GLB/OBJ, mass CSV and geometry report.
- `check_laser_bracket.py` — laser bracket clearance, full-plunge and bolt-access checks; run automatically at the end of the export.
- `check_merged_angles.py` — additional continuous-travel clearance check for the combined corner angles; run automatically at the end of the export.
- `make_previews_v4.py`, `raster.py` — preview rendering and the software rasterizer.
- `steel_calcs.py`, `drive_calcs.py` — carriage stiffness, thread and drive calculations; stiffness results are in `steel-calcs.json`.
- `buildpack/` — PDF generator; `build_all.py` assembles the pages.

### References and earlier versions
- `refs/` — component dimension images.
- `v1-centred-gantry/`, `v2-swept-gantry/` — archived earlier designs.
- `build-plan-and-sa-bom.md`, `build-plan-and-sa-bom.pdf`, `engineering-audit.md` — earlier build plan and audit.
- `bolted-corner-*`, `draw_corner.py`, `corner3d/` (except `corner_geom.py`) — earlier separate corner study.
- Other root scripts, `check-*.png` images and `limit_clearance.txt` are legacy helpers and checks from earlier versions.

## Rebuilding

Requires Python 3 with `numpy`, `trimesh`, `manifold3d`, `shapely`, `matplotlib`, `Pillow`, `scipy` and `networkx`.

```bash
python -m pip install numpy trimesh manifold3d shapely matplotlib pillow scipy networkx
python export_and_audit_v4.py
python steel_calcs.py
python drive_calcs.py
python make_previews_v4.py
python buildpack/dump_bounds.py > buildpack/bounds.txt
cd buildpack
python build_all.py ../cnc-router-v4-build-pack.pdf
```

In the source model, X runs across the gantry, Y runs along the side rails and Z is up, all in millimetres.
