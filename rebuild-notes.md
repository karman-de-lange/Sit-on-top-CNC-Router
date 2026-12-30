## v6.3 — Lowered Y-Nut Outrigger (30 Dec 2026)

### Approved change implemented
- **Y-nut outrigger flipped and lowered onto nut housing; 8 × 29 mm sleeves deleted.** Each side uses the same 52 mm piece of owned 100×75×6 angle (Y 493…545).
  - The 75 mm leg is now horizontal and lies directly on the DSG16H nut housing top: Z 51…57, X −81…−6 (left). It was previously modelled 78 mm wide; 100×75 stock gives 75 mm, so the true width is used. The outer corner is at (−6, 51), so the root fillet is on the inside top corner and the underside of the leg is flat on the housing.
  - The 100 mm leg is vertical against the outside face of the upright web: X −12…−6, Z 51…151.
  - Right side is the mirror (X 1026…1101).
- **Nut housing bolts:** 8× M5×16 (was M5×42). Head underside at Z 57, tip at Z 41: 6 mm through the leg + **10 mm engagement** in the DSG16H. The modelled housing holes are 12 mm deep (Z 51…39), leaving 2 mm at the bottom of each hole.
- **Outrigger-to-upright bolts:** 4× M8×25 per side with washer and nyloc inside, moved from Z 108 / 138 to **Z 106 / 136** (Y 506 / 532 unchanged).
  - Lower row Z 106: hole bottom Z 101.75, above the foot top (Z 86) plus the r10 root fillet (top Z 96). The inside M8 washer (OD 16) reaches down to Z 98.0, **2.0 mm above** the fillet.
  - Upper row Z 136: **15 mm** to the top of the vertical leg (Z 151).
  - Y edge distances: 506 − 493 = **13 mm** and 545 − 532 = **13 mm** (1.5d = 12 mm for M8).
  - The inside nylocs are reachable with a socket from the inside: a Ø20 mm socket envelope from X 10 outward is clear at all four bolts on both sides.
- **Flat-leg hole coverage (M5, 1.5d = 7.5 mm):** holes at X −68 / −28 and Y 509 / 533. Centre-to-edge distances: 13 mm to the outer tip (X −81), 16 mm to the front end (Y 493), 12 mm to the rear end (Y 545), 16 mm to the inside face of the vertical leg (X −12). The M5 heads (Ø7.5) at X −28 clear the root fillet, which ends at X −22, by 2.25 mm.

### Checks (v6.3, Option A)
- **Audit:** 0 intra-group clashes (56 verified thread-engagement pairs), 0 collisions at all 27 travel corners, continuous-travel merged-angle check and laser check unchanged, flush Z = 0 bottom. 234 modelled parts.
- **Minimum clearances around the new bracket** (exact mesh distances, Y travel −341.8…+396.8 mm, X and Z extremes included):
  - Outrigger to the 50×50 frame side tube: **6.08 mm** (6 mm horizontally to the tube outer face, 1 mm vertically from Z 51 to the tube top Z 50).
  - Outrigger to the front/rear combined Y screw angles at the ends of Y travel: **3.00 mm** vertically (leg underside Z 51, angle top Z 48).
  - Outrigger to the right X BK12 mount: **3.50 mm** (unchanged Y extent, rear end Y 545).
  - Outrigger to the Y HGH20CA front block: 12.65 mm; to the Y ball screw: 12.15 mm.
  - M5 bolts to the Y ball nut: 5.50 mm; to the hold-down M10 fasteners: 11.56 mm.
  - The ball-nut flange behind the housing (Y 541…551) is flush with the housing top at Z 51 and touches the underside of the leg over Y 541…545, with 0 mm³ overlap.
- **Bolt access:** the M5×16 heads are open from above. As in v6.2, the rear outer right M5 (X 1088, Y 533) sits under the X BK12 mount and motor (bottom Z 101); the head top is now at Z 62 instead of Z 91, so the free height under the mount is 39 mm instead of 10 mm.
- **Mass:** 98.85 → **98.73 kg** (−0.12 kg). Removed sleeves 2 × 0.098 kg; outriggers 0.354 → 0.408 kg each (longer vertical leg); M5 bolts shorter. Groups: frame 47.15, gantry 26.27, X carriage 15.66, Z slide 9.65 kg.
- **Stiffness:** steel carriage/Z slide deflection unchanged (100 N: X 0.0035, Y 0.0228, Z 0.0062 mm). Whole-system deflection at the bit unchanged: 100 N X 0.114, Y 0.130, Z 0.062 mm. The deleted sleeve term was only 0.000017 mm.
- **Drives:** Z 7.19×, X 5.48×, Y 7.13× (Y moving mass 51.70 → 51.58 kg).
- **Bought steel:** unchanged, 3 full 6 m lengths (50×50×3 SHS, 20×6 flat, 19×2.0 tube), R997.88 incl. VAT. 19×2 tube: 24×44 + 16×15 = 40 cuts, 1,416 mm incl. 3 mm kerf (was 1,672 mm). Owned 100×75×6 angle unchanged at 2,985 mm.
- Gantry options B and C are unchanged and keep their 29 mm Y-nut sleeves.

---

## v6.2 — 200 mm Z Slide, HGR20/HGH20CA on Z & Low Removable Slotted Laser (30 Dec 2026)

### Approved changes implemented
- **Z slide angles shortened to 200 mm:** Owned 100×75×6 mm angles now span Z = 100…300 mm at home (0.81 kg lighter than 250 mm). Upper tie / nut bridge remains above the router at Z = 246…292 mm with all front bolts reachable.
- **Z axis upgraded to HGR20 / HGH20CA (same as X and Y):**
  - **Rails & spacing:** Two 300 mm HGR20 rails (Z = 2.5…302.5 mm) at **X = 436 / 584 mm (148 mm spacing)**, aligned directly over the X HGH20CA blocks. This gives a direct load path into the X blocks, clears all X-block M5 counterbores by 3.4 mm, and puts the inner Z-block M5 bolts at X = 452 / 568 mm (**5.25 mm clear** of the 10 mm angle root fillet — all 16 block bolts are standard M5×14 SHCS with no fillet grinding or counterboring).
  - **Extended carriage verticals:** Left and right owned 75×6 mm X-carriage verticals lengthened upward from Z = 253 to **Z = 306 mm** (255 mm long) so the full 300 mm Z rails are backed, clearing the centre spine, Z BK12 mount and NEMA 23 motor. Side tie bolts moved to X = 410 / 610 mm.
  - **Block spacing & travel:** 4× HGH20CA blocks at **94.5 mm c/c** (Z = 146.75 / 241.25 mm home; 6.0 mm gap between lower grease nipple and upper end seal). Usable Z travel is **117.0 mm** (−102.5 / +14.5 mm; bit tip +25.0 → −77.5 mm). Lower block stays fully on the rail and angle at full plunge.
  - **6 mm nut-bridge packer:** HGH20CA (+6 mm taller than HGH15CA) shifts the Z slide 6 mm forward (bit Y = 435.5 mm). A 52 × 46 × 6 mm packer from owned 75×6 flat bar bridges the gap behind the nut bridge (4× M5×22 low-head into the Z nut housing).
  - **Block end-seal channel fix:** Cut the rail U-channel through the block end seals in `block_mesh`, resolving the study's false rail-bolt/end-seal overlap.
- **Low, slotted, removable laser bracket:**
  - 110 mm piece of owned 100×75×6 mm angle (Z = 100…210 mm home), trimmed to 51 × 75 mm, bolted to the left Z-angle back leg with **3× M5×10 low-head** at X = 424 mm (Z = 108, 155, 196 mm — all 3 stay accessible with the laser fitted so the laser + bracket unbolts as one unit before routing without losing focus calibration).
  - Four Ø10.5 mm access windows over the lower-left Z-block M5 bolts; two **±15 mm vertical focus slots** (2× M4×25 low-head + washers + 12 mm sleeves) on the forward leg. Lower Z-tie bolts use M5×16 low-head for 1.0 mm clearance to the laser body.
  - **Focus & clearance:** Nominal mid-slot lens bottom at Z = 80.0 mm at home. At 30.0 mm fixed focus on Z = 0 (ΔZ = −50.0 mm) with the bit removed, the ER11 collet nut clears the workpiece by **15.0 mm** and the spindle nose by **31.0 mm**. Reachable focus Z range: **−52.5 to +64.5 mm** at mid-slot (up to **+79.5 mm** at +15 mm slot; −67.5 to +49.5 mm at −15 mm slot).

### Results (v6.2, Option A)
- **Deflection at bit** (full plunge, bit at 510, 435.5, −75 mm, `steel-calcs.json`):
  - **100 N:** X = **0.0035 mm**, Y = **0.0228 mm** (−33% vs v6.1), Z = **0.0062 mm** (−41% vs v6.1).
  - **200 N:** X = **0.0070 mm**, Y = **0.0455 mm**, Z = **0.0124 mm**.
- **Mass:** **98.85 kg** total, **236 parts** (frame 47.15 kg, gantry 26.39 kg, X carriage 15.66 kg, Z slide 9.65 kg).
- **Audit:** 0 intra-group clashes (56 verified thread-engagement pairs), 0 collisions at all 27 travel corners (laser fitted), 0 continuous-travel merged-angle clashes, 0 laser swept-Z clashes, flush Z = 0 bottom.
- **Drives** (200 N cutting force, 1 m/s²): Z **7.19×** (9.65 kg, 0.306 / 2.2 N·m), X **5.48×** (25.31 kg, 0.274 / 1.5 N·m), Y **7.13×** (51.70 kg, 0.210 / 1.5 N·m).
- **Bought steel:** Still 3 full 6 m lengths only — 50×50×3 SHS, 20×6 flat, 19×2.0 round tube (R997.88 incl. VAT). Own stock: 100×50×2 RHS 1.02 m, 100×75×6 angle 2.99 m, 75×6 flat 1.67 m.

---

# Open-Bottom CNC Router — v6.1 Audited Bolted Rebuild Notes

The current design is **v6.1** (see the v6.1 section below). v6.0 combined the original bolted audit rebuild and all subsequent revisions. The sections below include earlier revisions; actual backup folder names are unchanged. Later tweaks will be v6.2, v6.3 and so on.

**Revision:** 29 December 2026 — Z slide B with two bolted 100×75×6 angles; all fabricated parts in steel; combined Y screw and hold-down angles retained; one-piece bolted laser angle bracket.  
**Backup before combining the angles:** previous model saved locally as `cnc-backup-v4-pre-merged-angles`.  
**Main rebuilt model (Option A):** `open-bottom-cnc-router.glb`  
**All 3 gantry variants:** `gantry-options/`  
**Verification:** 0 intra-group mesh clashes, 0 inter-group collisions across all 27 travel corners, flush bottom (`min Z = 0.0 mm`) across **all 3 options**.

---


## v6.1 — Lighter X Carriage and Gantry (29 December 2026)

The current design is **v6.1**. Sections further down describe v6.0 and earlier revisions.

### Changes
- X carriage: two owned **100×75×6 mm angles, 230 mm long**, replace the two 100×10 mm bars. The 100 mm faces stay at Z 51–151 and 153–253 with the same holes. The 75 mm return legs point back toward the gantry: the lower leg at Z 51–57 and the upper leg at Z 247–253, reaching Y 615.5, below and above the beam (Y 591.5–641.5, Z 86–186).
- The three 75×6 mm verticals and their lower extensions are kept and moved 4 mm back. The Z assembly moves 4 mm closer to the gantry; the bit is now at Y 441.5.
- Four solid 75×15 mm X spacers replaced by **16 × 15 mm sleeves** from 19×2 mm tube, one per X-block M5 bolt. X-block bolts are **M5×30** (6.5 mm engagement in the block). The X nut housing front face is at Y 546.5, flush with the back of the angle face, so the angle itself backs the housing; **4× M5×16** give 7.5 mm engagement.
- The two upper centre carriage tie holes moved down 4 mm (Z 236 → 232) so the rear nut and washer clear the upper angle root fillet.
- Y nut drive spacer stacks (15 + 14 mm solid) replaced by **8 × 29 mm sleeves** from 19×2 mm tube, same bolt pattern.
- **One Ø50 mm lightening hole** in the front web of each gantry upright, centre Y 448.5, Z 130. Edges: 28.5 mm to the front end (Y 395), 28.25 mm to the first outrigger bolt hole (Y 501.75), 25 mm to the top and bottom of the web. Three holes per side do not fit: the clear web in front of the outrigger bolts is only about 107 mm long.
- Four tie rods changed from M10 to **M8 class 8.8**; upright clearance holes Ø9.

### Return-leg clearance (all travel corners)
Closest gaps: 2.0 mm to the rear P1 inside cleats at the X travel ends and rear Y; 4.12 mm to the Y side tubes; 29.0 mm to the beam; 27.5 mm to the X rails; 12.15 mm to the X screw; 13.15 mm (lower) and 54 mm (upper) to the uprights. No collisions.

### M8 tie-rod preload (same method as section 3A)
- M8 tensile stress area 36.6 mm²; proof load `36.6 × 600 MPa = 21.96 kN` per rod.
- Assembly torque (lightly oiled, `K ≈ 0.20`): **`T = 18 N·m`**.
- Preload per rod: `F_i = T / (K · d) = 18 / (0.20 × 0.008) = 11.25 kN` = 51% of proof.
- Total clamp across 4 rods: **45.0 kN**; beam section 584 mm² → compressive stress **77 MPa**.
- Friction shear at the beam ends (`μ = 0.20`): **9.0 kN**, about 45× a 200 N cutting load, backed up by the bolted rear shear stops. v6.0 M10 at 35 N·m gave 70.0 kN clamp and 14.0 kN friction.

### Results
| Load | v6.1: X | Y | Z | v6.0: X | Y | Z |
|---|---:|---:|---:|---:|---:|---:|
| 100 N | 0.0031 mm | 0.0340 mm | 0.0105 mm | 0.0027 mm | 0.0370 mm | 0.0111 mm |
| 200 N | 0.0063 mm | 0.0681 mm | 0.0209 mm | 0.0054 mm | 0.0740 mm | 0.0222 mm |

- Mass: 97.31 kg total, 235 modelled parts. Groups: frame 47.152 kg, gantry 26.452 kg, X carriage 14.643 kg, Z slide 9.059 kg.
- Drive margins: Z 7.33×, X 5.52×, Y 7.17×.
- Bought steel: 3 × 6 m — 50×50×3 SHS R748.65, 20×6 flat R136.28, 19×2.0 tube R112.95; total **R997.88 incl. VAT**.
- 19×2 nesting (3 mm kerf): 24×44 crush + 16×15 + 8×29 = 1,672 mm of 6,000 mm.
- Owned 100×75×6 angle used: 3,075 mm incl. kerf (v6.0: 2,609 mm). Owned 75×6 used: 1,510 mm. 75×15 no longer used.

---

## Current Design: Z Slide B — 29 December 2026

Z slide B is now the main build. The 16-page build pack is `cnc-router-v6-build-pack.pdf`. Earlier sections below describe previous revisions; section 4 contains the current steel shopping list.

### Layout and fasteners
- Two owned **100×75×6 mm angles, 250 mm long**, form the Z slide. The 75 mm back legs run outward and bolt directly to the four front-facing HGH15CA Z blocks. The 100 mm legs run forward on either side of the router, 65 mm apart. These legs are used at their full 100 mm length; an earlier B model had them 1.5 mm too long (101.5 mm), which is now corrected. The toes stop 1.5 mm short of the front strap, and the bent strap ears bridge that gap.
- The two 250 mm HGR15 Z rails are fixed to the X carriage verticals, 120 mm apart and 100 mm lower than before (Z = 2.5 … 252.5 mm). The four Z blocks move with the slide. Travel remains 100 mm and the bit remains at Y = 437.5 mm.
- Z rails: **8× M4×16**, tapped into the carriage. Rail holes are 4 mm below the centred pattern, at Z = 33.5, 93.5, 153.5 and 213.5 mm.
- Two owned **75×6 lower extensions**, 49 mm long, support the rails down to Z = 2 mm. The outer 6 mm is removed (69 mm wide) to clear the hold-down bolt heads. The lowest rail bolt on each side holds its extension.
- Z blocks: **8× M4×12 socket cap** on the outer holes and **8× M4×10 low-head** on the inner holes, counterbored 2.5 mm beside the angle root fillet.
- Owned **75×6 mm front strap**: 169 mm developed length, trimmed to 38 mm wide, with 90° bent ears. It clamps the 65 mm router between the forward legs with **4× M5×12**. No purchased router mount is needed.
- Owned 75×6 ties, both 65 mm long: lower tie 20 mm wide behind the router (2× M5×16); upper tie 46 mm wide carries the Z nut housing (4× M5×16 into the tie, plus 4× M5×16 low-head for the nut housing).
- The Z ballscrew, supports and motor remain centred on the X carriage spine.
- The one-piece laser bracket (100 mm of owned 100×75×6 angle) bolts to the left Z angle's back leg with **3× M5×10 low-head**.
- Removed: the two 100×10 Z slide bars, the 75×15 + 75×6 Z backing stacks and the purchased router mount. All joints remain bolted.

### Results
Deflection at the bit at full plunge, (510, 437.5, −75) mm, from `steel-calcs.json`:

| Load | Z slide B: X | Y | Z | Previous split slide: X | Y | Z |
|---|---:|---:|---:|---:|---:|---:|
| 100 N | 0.0027 mm | 0.0370 mm | 0.0111 mm | 0.0032 mm | 0.0415 mm | 0.0039 mm |
| 200 N | 0.0054 mm | 0.0740 mm | 0.0222 mm | 0.0064 mm | 0.0830 mm | 0.0078 mm |

B is stiffer in X and Y and less stiff in Z. Y reaches 0.05 mm at about 0.05 / 0.0370 × 100 = **135 N**. The beam model excludes flex of the gantry beam, guides, bearings, screws and router.

- **Mass:** 100.16 kg total, 237 modelled parts. Groups: frame 47.152 kg, gantry 28.340 kg, X carriage 15.603 kg, Z slide 9.059 kg. The two Z angles are 4.037 kg; with strap and ties, 4.521 kg.
- **Audit:** 0 intra-group clashes, 58 verified thread-engagement pairs, 0 collisions at all 27 travel corners, all recorded tool-access checks clear, flush bottom at Z = 0. Usable travel 682 × 738.5 × 100 mm.
- **Drives** (200 N cutting force, 1 m/s²):
  - X: 24.663 kg moving; 0.273 N·m required vs 1.5 N·m; **5.50×**.
  - Y: 53.003 kg moving; 60% of load on one motor; 0.211 N·m required vs 1.5 N·m; **7.09×**.
  - Z: 9.059 kg moving; 317.93 N → 0.300 N·m required vs 2.2 N·m; **7.33×**.
- **Steel:** still four bought sizes, one full 6 m length each, R2,036.74 total. 100×10 is used only for the two 230 mm X carriage bars. 20×6 is still required for the four X/Y rail backing strips and two gantry shear stops.

### Details to review before cutting
- The six M5 bolts holding the upper and lower Z ties are tapped into the ends of 6 mm thick flat bar. With a 4.2 mm tap drill, only about (6 − 4.2) / 2 = 0.9 mm of steel remains on each side.
- The 5.5 mm holes in the 38 mm wide X carriage spacers are centred 3 mm from the edges, leaving only 0.25 mm of material to the edge.

---

## Stock Consolidation to 4 Bought 6 m Sizes — historical — 29 December 2026

Suppliers sell full 6 m lengths and full sheets only, never cut offcuts. The earlier steel conversion listed 11 separate bought sizes (including 0.1–0.65 m pieces and a 4 mm plate offcut). Option A has now been consolidated to **4 bought stock sizes** (1 × 6 m length each) plus the owner's existing stock (`100×50×2` RHS, `100×75×6` angle, `75×6` flat, `75×15` flat), with **zero sheet/plate**, **zero lengthwise bar ripping**, and **zero welding**. Options B and C were left as-is.

### Design changes made for consolidation
- **Gantry A uprights:** Switched from bought `100×100×8` equal angle (saved a R1,576 full 6 m length) to owned `100×75×6` angle (`100 mm` vertical leg, `75 mm` horizontal leg, `r1 = 10 mm`). Rear 4 Y-block bolts use `M5×12` DIN 7991 countersunk screws flush under the beam (`3.2 mm` shoulder left in `6 mm` steel). Rear shear stops are cut from bought `20×6` flat (`2×52 mm`) and fastened with `2× M6×12` tapped directly into the `6 mm` horizontal leg (flush at `Z = 80`, clearing the rear Y-block).
- **X carriage & Z slide:** Both X carriage horizontal bars (`2×230 mm`) and both Z slide bars (`2×211 mm`) come from one 6 m length of **`100×10` flat** (eliminating `100×8`, `80×8`, `70×8`, `40×8`). The three X carriage vertical members (`2×202 mm` sides at `X = 395..470, 550..625` and `1×407 mm` spine at `472.5..547.5`) come from owned **`75×6` flat**. All 16 X-block M5 bolts now clamp through both the `75×6` vertical and `100×10` horizontal bars; tie bolts are `8× M5×20` low-head.
- **Z rail backing bars & Z nut packing eliminated:** Required backing thickness behind HGR15 rails is `21.0 mm` (`XC_FRONT - 24` minus `ZS_Y - 20`). Stacking owned **`75×15`** (rail side, tapped M4 & M5) + owned **`75×6`** (spacer, M5 clearance) gives **`15 + 6 = 21.0 mm` exact** — eliminating both the `25×25` square bar and the `4 mm` Z-nut packing plate. Placed at `X = 404.5..479.5` and `540.5..615.5` (`ZRAIL_X = 450, 570`), they clear Z BF12 (`480..540`), Z nut (`484..536`), and flipped Y-tube corner M10×75 / hold-down M10×70 hex heads (heads inside, nylocs outside) with zero notching or ripping.
- **Internal rail backing strips & X BF12/BK12 plates:** All 4 rail backing strips (2× Y `1020 mm` + 2× X `1012 mm`) come from one 6 m length of **`20×6` flat** (`7.5` full M5 threads, `7.5 mm` side edge distance; eliminates `25×6`). X BF12/BK12 internal plates (`2× 28×60×6`) come from owned **`75×6` flat** (eliminates `60×6`).
- **Corner outer cheeks P3:** Switched from `8×50×74` to `6×50×75` cut straight from owned **`75×6` flat** (`4×50 mm`).
- **Anti-crush sleeves:** Switched from `17.1×3.2` 10 NB SCH80 seamless pipe (`R1,128.84` per 6 m) to **`19×2.0` round structural tube** (`TR_CHT1_0148`, `R112.95` per 6 m — 10× cheaper, `107.1 mm²` cross-section, `25.2 kN` yield vs ~17.5 kN M10 preload at 35 N·m, `6.47 mm` clear below the Y-rail backing strip).

### Updated stiffness, drive, mass & clash results
- **Bit deflection (`steel_calcs.py`, full plunge, `100×10` X & Z + `75×6` X vert + `75×15+75×6` Z backing):**
  - At **100 N**: `X = 0.0032 mm`, **`Y = 0.0415 mm`**, `Z = 0.0039 mm` (within `0.05 mm` target; up slightly from `0.032 mm` on the earlier 11-size 8/10 design because Z-rail spacing widened from 110 to 120 mm).
  - At **200 N**: `X = 0.0064 mm`, **`Y = 0.0830 mm`**, `Z = 0.0078 mm`. Router weight sag: `Y = 0.0021 mm`, `Z = -0.0007 mm`.
- **Drive check (`drive_calcs.py`, 200 N cut + 1 m/s² accel):**
  - **Z (`13.54 kg`):** `0.343 N·m` required vs `2.2 N·m` -> **SF = 6.41×**
  - **X (`29.23 kg`):** `0.279 N·m` required vs `1.5 N·m` -> **SF = 5.38×**
  - **Y (`57.57 kg`, 60% on one motor):** `0.215 N·m` required vs `1.5 N·m` -> **SF = 6.97×**
- **Mass & clash audit (`export_and_audit.py`):** **104.72 kg** total (`frame 47.15 + gantry 28.34 + xcar 15.69 + zslide 13.54 kg`), **237 parts**, **0 intra-group clashes** (52 verified thread-engagement pairs), **0 collisions across all 27 travel corners**, flush bottom `Z = 0.0 mm`, exact usable travel **`682.0 × 738.5 × 100.0 mm`**. Both `check_merged_angles.py` and `check_laser_bracket.py` passed with 0 clashes.

### Trade-offs (what got slightly worse)
- Total mass rose **+3.07 kg** (`101.65 -> 104.72 kg`), mostly in the Z slide (`+4.4 kg` from the 75 mm wide owned `75×15+75×6` backing stacks and wider `211 mm` Z slide), partially offset by `-1.64 kg` saved on the `100×75×6` gantry uprights.
- Bit Y-deflection at 100 N rose from `0.032 mm` to `0.0415 mm` (still inside the `0.05 mm` target).
- Under-gantry clearance dropped 2 mm (`88 -> 86 mm`) due to the 6 mm upright foot.
- Y-tube corner & hold-down M10 bolts must be fitted with hex heads on the inside and nylocs on the outside (`1.1 mm` clearance to Z slide at extreme `-X/-Z`, `3–4 mm` clearance to Y ballnut outside).

---

## Twin-Angle Box Gantry Concept Evaluation (2 × 100×75×6 Bolted Toe-to-Toe vs 100×50×2 RHS)

Concept evaluated: replacing the `100×50×2` RHS gantry beam (and its tie-rod uprights) with two owned `100×75×6` angles bolted toe-to-toe to form a closed `100 × 75 × 6 mm` box, bolting the ends down onto the Y blocks, and sitting the router in the corner of one angle.

### Worked section properties (1,020 mm span, mild steel E = 200 GPa, G = 77 GPa)

| Metric | Current `100×50×2` RHS | 2× `100×75×6` welded closed box (ideal) | 2× `100×75×6` bolted without shear-locked seams (open) |
|---|---:|---:|---:|
| Cross-sectional area `A` | `584 mm²` | `2,028 mm²` | `2,028 mm²` |
| Beam mass (`1.02 m`) | **`4.68 kg`** | **`16.24 kg`** (+11.56 kg) | **`16.24 kg`** (+11.56 kg) |
| Vertical bending `I_z` | `77.5 cm⁴` | `267.2 cm⁴` (3.4×) | `267.2 cm⁴` (if vertical shear transferred) |
| Fore-aft bending `I_y` | `26.3 cm⁴` | `168.2 cm⁴` (6.4×) | `168.2 cm⁴` |
| Torsion constant `J` | **`60.6 cm⁴`** | `309.7 cm⁴` (5.1×) | **`2.43 cm⁴` (25× WORSE than RHS!)** |

### Why the bolted-seam caveat is decisive
1. **Closed vs open torsion (`J`):** A factory-welded `100×50×2` RHS carries torsion by continuous shear flow around its closed perimeter (`J = 4 A_m² t / p = 60.6 cm⁴`). Two separate `100×75×6` angles only achieve `309.7 cm⁴` if both longitudinal seams transfer shear continuously without slip. If the bolted seams slip even `0.05 mm` in clearance holes under a cutting torque (`T ≈ 200 N × 0.21 m = 42 N·m`), the two angles twist as two open L-sections (`J = 2 × (1/3)(100+69)(6³) = 2.43 cm⁴`) — **25× less torsionally stiff than the 2 mm RHS**.
2. **You cannot lap-bolt two angles flush toe-to-toe:** When two `100×75×6` angles meet toe-to-toe at 90°, a `6 mm` toe butts perpendicularly against the inner face of the other leg. There is no flat overlap for a through-bolt. You would have to add two full-length internal/external corner splice angles or strips (adding parts and ~30–40 bolts along the 1 m seams) or drill and tap M4/M5 radially into the `6 mm` toe edges every 50–80 mm (tedious and prone to shear slip).
3. **Mass penalty:** The beam alone jumps from `4.68 kg` to `16.24 kg` (**+11.56 kg** on the moving gantry — pushing total machine mass from `104.7 kg` to ~`116 kg`).
4. **Stock sizes & part count:** Tapping X rails directly into the `6 mm` angle face *would* save the two `20×6` X-rail backing strips and the 4× M10 tie rods, **but** you still must buy `20×6` flat for the Y-rail backing strips inside the `50×50×3` frame tubes — so bought stock count stays at **4 sizes** (0 sizes saved), while longitudinal seam fasteners/splice strips add more drilling and bolting than the 4 tie rods they replace.
5. **X rails, ballscrew, Z axis, and router mounting:** Sitting the router "in the corner of one of the angles" does not work on a 3-axis router because the router must translate `682 mm` along X and `100 mm` along Z. You still need both X HGR20 rails (mounted on the `100 mm` vertical face of the front angle), the X SFU1605 ballscrew and BK12/BF12, the full X carriage, and the full Z slide.

**Verdict:** Without welding, a bolted twin-angle box gantry is **not a real simplification** — it is 3.5× heavier (+11.6 kg), cannot be bolted toe-to-toe cleanly without splice hardware, risks 25× worse torsional stiffness if the seams slip, saves zero bought stock sizes, and still needs the same X/Z carriage. (If welding were on the table, a continuously welded `100×75×6` box would be extraordinarily stiff, though still 16 kg.) Because it is worse than Option A as a bolted build, no Option D GLB was created.

---

## One-piece laser bracket — 29 December 2026

The optional laser bracket is **one 100 mm offcut of the owned 100×75×6 angle iron**. Cut it straight across, trim the 100 mm leg to **62 mm** for the back leg against the Z slide, and trim the 75 mm leg to **46 mm** for the forward side leg. Measure both leg lengths from the outside corner. Deburr and leave the factory **10 mm root fillet** intact. The finished L has no joint; the whole machine is bolted.

- **Position:** bracket X = 409.5–471.5, Y = 425.5–471.5, Z = 185–285 at home. The 40×40×120 laser stays in its original position, flat against the back leg.
- **Z slide fixing:** 4 × M5×20 low-head socket screws, two into each of the two Z slide bars, at X = 447, 463 and Z = 198, 272. They pass through Ø5.5 clearance holes in the bracket and the 10 mm Z slide, then thread into M5 holes drilled Ø4.2 and tapped 10 mm deep in the front of the left 25×25 backing bar. Tap the loose backing bar on the bench before assembling the Z slide.
- **Flush heads and engagement:** front counterbores are Ø9 × 3.5; modelled heads are 3.2 high, so they sit 0.3 mm below the surface. Steel under each head = 6 − 3.5 = 2.5 mm. Engagement = 20 − 2.5 − 10 = **7.5 mm**.
- **Laser fixing:** the left side of the laser is 12 mm from the side leg, clearing the root fillet by 2 mm. Two purchased steel spacer sleeves, 8 OD × 4.5 ID × 12 mm, fill this gap at Y = 440, Z = 215 and 255. Two M4 screws enter from the open left side; the modelled M4×22 engages 22 − 6 − 12 = **4 mm**. Match these holes and choose a commonly available screw length to suit the purchased laser module before drilling.
- **Assembly:** bolt the bracket to the Z slide from the front, then fit the laser. The laser covers the four M5 heads; remove the two side screws and the laser whenever the bracket needs to come off.
- **Clearances:** bracket to router body **17.6 mm**; laser envelope to router body **10.0 mm**; bracket to router mount **24.1 mm**; bracket to bit **128.8 mm**. The bracket touches both Z slide bars only at its flat mounting face and overlaps the lower and upper bars by 23 mm and 37 mm respectively. At full plunge the bracket bottom is **Z = 85 mm**, the lowest laser part is **Z = 65 mm**, and the bit tip is **Z = −75 mm**.
- **Mass:** bracket 0.3964 → **0.4873 kg**; two sleeves and two M4 screws add 0.0127 kg. Total increase **0.1036 kg**. Whole machine **101.55 → 101.65 kg**; 236 modelled parts.
- **Current drive check:** Z slide 8.838 kg, Z torque margin **7.38**; X moving mass 23.295 kg, margin **5.53**; Y moving mass 53.274 kg, margin **7.09**.
- Checks are recorded under `laser_bracket_check` in `geometry-check-report.json`. See `preview-laser-bracket.png`.

## Steel conversion — 29 December 2026

All parts fabricated for this machine are now steel (density 7850 kg/m³). Remaining aluminium consists of purchased components: nut housings, coupler hubs, the laser module, the 65 mm router mount and the router nose. The combined 282 mm Y screw/hold-down corner angles are retained. Stock sizes and sources are recorded in [steel-stock-catalogue.md](steel-stock-catalogue.md). Backup before this conversion: `cnc-backup-v4-pre-steel-conversion`.

### Layout
- **X carriage:** one horizontal bar per X rail: lower 80×8×230 at Z = 73–153 and upper 100×8×230 at Z = 155–255. Three vertical members bolt to their front: two 40×8×182 side members centred at X = 455 and 565 carry the Z blocks, and a central 70×8×387 spine at X = 475–545 carries Z BF12 and the integrated Z motor/BK12 mount. Eight M6×20 through-bolts with washers and nylocs tie the layers together; the inner X-block, X-nut and lower Z-bearing bolts also pass through both layers.
- **Why the lower bar is 80 mm:** the upper X-block holes extend down to Z = 162, so the upper 100 mm bar starts at Z = 155. A full 100 mm bar below it would extend to about Z = 53. The 80 mm bar holds the complete lower bolt patterns and keeps the bottom at Z = 73.
- **X nut:** the purchased X nut housing is rotated −90° about its screw axis. Its four bolts are at X = 490, 530 and Z = 121, 145, all on the lower bar. The original pattern would have straddled the two horizontal bars.
- **Z slide:** two horizontal 100×10×145 bars at Z = 108–208 and 248–348 at home, joined by two 25×25×250 steel square bars with six M5 bolts per bar. The grillage model gives 0.0639 mm Y deflection at 200 N for this split slide and 0.0586 mm for a solid 10 mm Z plate, a difference of 0.0053 mm.
- **Position change:** the Z mounting plane moved forward 6 mm (8 + 8 = 16 mm carriage stack instead of 10 mm), and the 25 mm backing bars moved the Z slide another 4 mm forward (previously 21 mm). The bit is 10 mm farther forward in −Y. A 4 mm steel packing plate, 52×40, fills the space between the Z slide and Z nut housing. Rail spacing is unchanged: X rails 80 mm apart (Z = 98 and 178), Z rails 110 mm apart.
- **Other converted parts:** four X spacers are 75×38×15 from owned 75×15 flat. Each Y nut drive spacer is two stacked 52×40 pieces of owned 75×15, one left at 15 mm and one milled to 14 mm, giving 29 mm. The laser bracket is one 100 mm offcut of owned 100×75×6 angle, with its 10 mm root fillet retained. The back leg (from the 100 mm side) is trimmed to 62 mm and the side leg (from the 75 mm side) to 46 mm. The router clamp is a purchased standard 65 mm mount.
- **Changed bought sizes:** X rail backing strips changed from unavailable 16×6 to **20×6** flat. Notch the inner edge by 2 mm at both ends (29 mm long at the left end, 33 mm at the right) to clear the X bearing backing plates. Anti-crush sleeves changed from unavailable 16×3 tube to **17.1 OD × 3.2 mm** seamless pipe (bore 10.7 mm), still 44 mm long. Owned-stock parts retain their stock sizes.

### Bolt patterns
Checked against the rectangular outlines of the steel members:

| Pattern | Steel carrying the pattern | Smallest hole-centre distance to an edge |
|---|---|---:|
| 16 × M5 X blocks | Lower and upper horizontal bars; 8 inner bolts also pass through vertical side bars | 7.0 mm |
| 4 × M5 X nut housing | Lower horizontal bar and centre spine | 8.0 mm |
| 16 × M4 Z blocks | Left and right 40×8 vertical members | 7.0 mm |
| 4 × M6 Z BF12 / integrated BK12 motor mount | Centre spine; lower two also through lower horizontal bar | 12.0 mm |
| 8 × M6 carriage ties | Horizontal and vertical carriage members | 15.0 mm |
| 12 × M5 Z backing bars | Upper and lower Z slide bars | 9.5 mm |
| 4 × M5 Z nut housing | Upper Z slide bar and 4 mm packing | 11.0 mm |
| 4 × M6 router mount | Lower Z slide bar; confirm against purchased mount | 27.0 mm |

The smallest spacing above leaves 7.0 − 5.5/2 = 4.25 mm of steel beside the hole. Four Z-block screw heads sit on the top edge of the lower horizontal bar (Z = 153); those screws attach to the vertical side members, and the edge of the horizontal bar only receives relief cuts for the heads.

The Z slide is 10 mm thick with a 3.5 mm counterbore, plus 4 mm packing: 10 − 3.5 + 4 = 10.5 mm before the Z nut housing. M5×18 gives **7.5 mm** engagement in the housing, whose modelled holes are 12 mm deep. X nut: 16 − 3.5 = 12.5 mm of steel; M5×20 gives **7.5 mm** engagement.

### Moving masses and drive check

| Group | Before (kg) | Steel design (kg) | Change (kg) |
|---|---:|---:|---:|
| X carriage group, excluding Z slide | 10.009 | 14.456 | +4.447 |
| Z slide group | 5.415 | 8.735 | +3.319 |
| Gantry group only | 29.016 | 29.980 | +0.963 |
| Total moved by X | 15.425 | 23.191 | +7.766 |
| Total moved by Y (both sides) | 44.441 | 53.171 | +8.729 |
| Whole machine | 92.655 | 101.548 | +8.893 |

This table and the worked drive calculations below record the steel conversion before the laser bracket change. The laser bracket section above gives the current masses and drive margins. Reproduce current values with `python drive_calcs.py`. SFU1605 lead = 0.005 m; efficiency = 0.90.

- Torque per newton: `T/F = lead / (2π × 0.90) = 0.005 / (2π × 0.90) = 0.000884 N·m/N`.
- Motor: NEMA 23, 2.8 N·m holding torque. Earlier audit values: about 2.2 N·m at 500 mm/min and 1.5 N·m at 2000 mm/min. Confirm against the actual motor curve; these running-torque values are estimates.
- Speeds: 500 mm/min / 5 = **100 rpm** for Z; 2000 mm/min / 5 = **400 rpm** for X and Y. Acceleration in all checks = **1.0 m/s²**.
- **Z lifting:** weight = 8.735 × 9.81 = **85.69 N**. Holding this at standstill needs 85.69 × 0.000884 = 0.076 N·m, or a factor of 37.0 on holding torque.
- **Z worst lifting case:** 85.69 + 8.735 × 1.0 (acceleration) + 200 (cutting) + 20 (friction allowance) = **314.42 N**.
- Z screw inertia, approximated as a 0.30 m × 16 mm steel cylinder: mass 0.474 kg, J = ½mr² = 1.515e-05 kg·m², angular acceleration = 1 × 2π/0.005 = 1257 rad/s², torque **0.019 N·m**.
- Z torque = 314.42 × 0.000884 + 0.019 = **0.297 N·m**. Margin = 2.2 / 0.297 = **7.41**.
- X and Y use 1.0 m screws: each screw needs about **0.063 N·m** to accelerate at 1.0 m/s². Motor rotor inertia is not specified and is not included separately.
- **X:** 23.191 kg × 1.0 = 23.19 N acceleration; friction allowance 0.05 × 23.191 × 9.81 = 11.38 N; add 200 N cutting force → **234.57 N**.
  - Torque = 234.57 × 0.000884 + 0.063 = **0.271 N·m**. Margin = 1.5 / 0.271 = **5.54**. Before conversion: 0.261 N·m.
- **Y:** 53.171 kg × 1.0 = 53.17 N acceleration; friction allowance 0.05 × 53.171 × 9.81 = 26.08 N; add 200 N cutting force → **279.25 N**.
  - Two Y motors. Assign 60% of the load to the more heavily loaded motor: 0.60 × 279.25 = 167.55 N.
  - Torque = 167.55 × 0.000884 + 0.063 = **0.212 N·m**. Margin = 1.5 / 0.212 = **7.09**. Before conversion: 0.205 N·m.
- All three axes have more than a factor of 5 under these assumptions. Start commissioning at lower acceleration and increase while checking for lost steps. A ballscrew can back-drive: support the Z slide before switching power off.

### Thickness comparison — bending and twisting at full plunge

Reproduce with `python steel_calcs.py`; results are saved in `steel-calcs.json`. Steel & Pipes lists 100 mm wide flat bar in **6, 8, 10, 12, 20 and 25 mm**. The 4 mm and 5 mm cases are included only for comparison; they would have to be cut from plate. Macsteel also does not list 100×4 or 100×5 flat bar.

Use E = 200 000 MPa and G = 77 000 MPa. For a rectangular bar of width b and thickness t:

- Out-of-plane bending: `I = b t³ / 12`; in-plane bending: `I_in = t b³ / 12`.
- Torsion, with a = larger side, c = smaller side, r = c/a: `J = a c³ [1/3 − 0.21 r (1 − r⁴/12)]`.
- Hand check on one 100 mm wide X bar between X blocks, L = 148 mm: fixed-ended central deflection `δ = F L³ / (192 E I)`. For twisting by a moment T at mid-span, with both ends fixed, `θ = T L / (4 G J)`. Use T = 200 N × 100 mm for this local reference case.

The actual bit is farther below the supports. At full plunge the bit tip is Z = −75. The approximate lower Z-block connection in the calculation is at Z = 138, so the Y cutting force acts through a vertical lever of roughly 138 + 75 = **213 mm**. The router centre is at Y = 433.5, while the horizontal carriage bars are around Y = 542.5, an offset of about **109 mm**. Consequently the lever amplifies small rotations, and the local bending calculation alone underestimates movement at the bit.

The combined calculation is a 3D beam grillage: two horizontal X carriage bars, three vertical X carriage members, both Z slide bars divided into strips, and two 25×25 backing bars. It adds member stiffnesses without assuming the bolted layers act as one fully bonded 16 mm section. The X carriage is fixed at four locations representing the X blocks; the bit is tied rigidly to the router clamp area. It excludes compliance of the gantry beam, rails, bearings, screws, router and any slip in bolted joints. The grillage uses simplified centre lines and widths. A verification cantilever, 100 mm long × 100 mm wide × 10 mm thick, loaded with 100 N, gives `100 × 100³ / (3 × 200000 × 8333.3) = 0.0200 mm`, matching the solver.

#### Section properties and local hand calculation, 100 mm bar, 200 N

| t (mm) | Steel & Pipes 100 mm flat | I = 100t³/12 (mm⁴) | J (mm⁴) | Local bending δ (mm) | Local twist θ (rad) | Twist × 213 mm (mm) |
|---:|---|---:|---:|---:|---:|---:|
| 4 | no | 533.3 | 2079.6 | 0.0317 | 0.004621 | 0.9843 |
| 5 | no | 1041.7 | 4035.4 | 0.0162 | 0.002382 | 0.5073 |
| 6 | yes | 1800.0 | 6927.8 | 0.0094 | 0.001387 | 0.2955 |
| 8 | yes | 4266.7 | 16206.5 | 0.0040 | 0.000593 | 0.1263 |
| 10 | yes | 8333.3 | 31233.4 | 0.0020 | 0.000308 | 0.0655 |

Worked examples:
- **4 mm:** I = 100 × 4³ / 12 = 533.3 mm⁴. δ = 200 × 148³ / (192 × 200000 × 533.3) = **0.0317 mm**. θ = 20000 × 148 / (4 × 77000 × 2079.6) = 0.004621 rad; × 213 mm = **0.9843 mm**.
- **5 mm:** I = 100 × 5³ / 12 = 1041.7 mm⁴. δ = 200 × 148³ / (192 × 200000 × 1041.7) = **0.0162 mm**. θ = 20000 × 148 / (4 × 77000 × 4035.4) = 0.002382 rad; × 213 mm = **0.5073 mm**.
- **6 mm:** I = 100 × 6³ / 12 = 1800.0 mm⁴. δ = 200 × 148³ / (192 × 200000 × 1800.0) = **0.0094 mm**. θ = 20000 × 148 / (4 × 77000 × 6927.8) = 0.001387 rad; × 213 mm = **0.2955 mm**.
- **8 mm:** I = 100 × 8³ / 12 = 4266.7 mm⁴. δ = 200 × 148³ / (192 × 200000 × 4266.7) = **0.0040 mm**. θ = 20000 × 148 / (4 × 77000 × 16206.5) = 0.000593 rad; × 213 mm = **0.1263 mm**.
- **10 mm:** I = 100 × 10³ / 12 = 8333.3 mm⁴. δ = 200 × 148³ / (192 × 200000 × 8333.3) = **0.0020 mm**. θ = 20000 × 148 / (4 × 77000 × 31233.4) = 0.000308 rad; × 213 mm = **0.0655 mm**.

#### Combined deflection at the bit and gross steel mass

X carriage and Z slide columns split the total Y movement at 200 N. Deflections are in mm. The model is linear, so 100 N gives exactly half. Gross mass covers the five X carriage members and two Z bars, before deducting holes.

| X carriage / Z slide (mm) | Y: X carriage, 200 N | Y: Z slide, 200 N | Total Y, 100 N | Total Y, 200 N | Total X, 200 N | Total Z, 200 N | X carriage mass (kg) | Z bars mass (kg) | Total mass (kg) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4/4 | 0.0842 | 0.2438 | 0.1640 | 0.3280 | 0.0276 | 0.0329 | 2.608 | 0.911 | 3.518 |
| 5/5 | 0.0449 | 0.1446 | 0.0948 | 0.1895 | 0.0186 | 0.0205 | 3.260 | 1.138 | 4.398 |
| 6/6 | 0.0274 | 0.1004 | 0.0639 | 0.1278 | 0.0143 | 0.0148 | 3.912 | 1.366 | 5.278 |
| 8/8 | 0.0134 | 0.0643 | 0.0389 | 0.0777 | 0.0101 | 0.0100 | 5.216 | 1.821 | 7.037 |
| 10/10 | 0.0082 | 0.0506 | 0.0294 | 0.0588 | 0.0081 | 0.0085 | 6.519 | 2.276 | 8.796 |
| 6/8 | 0.0273 | 0.0643 | 0.0458 | 0.0917 | 0.0110 | 0.0109 | 3.912 | 1.821 | 5.733 |
| 6/10 | 0.0273 | 0.0506 | 0.0389 | 0.0778 | 0.0092 | 0.0096 | 3.912 | 2.276 | 6.188 |
| 6 horizontal, 8 vertical / 10 | 0.0176 | 0.0505 | 0.0340 | 0.0681 | 0.0086 | 0.0086 | 4.566 | 2.276 | 6.842 |
| **8/10 — built** | 0.0133 | 0.0506 | 0.0319 | 0.0639 | 0.0084 | 0.0084 | 5.216 | 2.276 | 7.492 |

Router weight = 1.8 × 9.81 = **17.66 N**, applied at the bit as a conservative eccentric load. In the chosen design it adds **0.0020 mm in Y** and **0.0007 mm in Z**. With 200 N in Y: 0.0133 + 0.0506 = **0.0639 mm**; adding the router-weight movement gives at most **0.0658 mm**.

Gross masses of the chosen parts:

- X carriage area = (80 + 100) × 230 + 2 × 40 × 182 + 70 × 387 = 41 400 + 14 560 + 27 090 = **83 050 mm²**.
- × 8 mm × 7.85×10⁻⁶ kg/mm³ = **5.216 kg**.
- Z slide = 2 × 100 × 145 × 10 × 7.85×10⁻⁶ = **2.277 kg**.

#### Threads versus through-bolts

Approximate internal thread stripping area: `A = π × d × Le × 0.5`. Use conservative mild-steel yield 235 MPa and shear strength 0.6 × 235 = **141 MPa**, so `F_strip = A × 141`. This is an estimate. The table uses the full nominal thickness; deduct about one pitch for the starting or chamfered thread.

| t (mm) | M4×0.7: turns | M4 strip (kN) | M5×0.8: turns | M5 strip (kN) | M6×1.0: turns | M6 strip (kN) |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 5.7 | 3.54 | 5.0 | 4.43 | 4.0 | 5.32 |
| 5 | 7.1 | 4.43 | 6.2 | 5.54 | 5.0 | 6.64 |
| 6 | 8.6 | 5.32 | 7.5 | 6.64 | 6.0 | 7.97 |
| 8 | 11.4 | 7.09 | 10.0 | 8.86 | 8.0 | 10.63 |
| 10 | 14.3 | 8.86 | 12.5 | 11.07 | 10.0 | 13.29 |

Worked example, M5 in 8 mm steel: A = π × 5 × 8 × 0.5 = **62.83 mm²**; F = 62.83 × 141 = **8 859 N**. Allowing one pitch for incomplete thread: Le = 8 − 0.8 = 7.2 mm, F = 8 859 × 7.2/8 = **7 973 N**.

| Size | Class 8.8 tensile area (mm²) | Bolt proof load, 580 MPa (kN) | Bolt tensile load, 800 MPa (kN) | Single shear, approx. 0.6 × 480 MPa (kN) | Standard nut height, approx. (mm) |
|---|---:|---:|---:|---:|---:|
| M4 | 8.78 | 5.09 | 7.02 | 2.53 | 3.2 |
| M5 | 14.20 | 8.24 | 11.36 | 4.09 | 4.7 |
| M6 | 20.10 | 11.66 | 16.08 | 5.79 | 5.2 |

A through-bolt with a nut and washer carries its thread engagement in the nut, independent of plate thickness. Use through-bolts where the back is accessible: the carriage ties and Z bearing supports. Where the back is inaccessible, thread into the 25×25 backing bars or into the purchased blocks and nut housings.

Actual engagements and reduced thickness:
- Z slide to backing bars: 10 − 3.5 = 6.5 mm under the head; M5×15 engages **8.5 mm** in the 25×25 bar.
- Z blocks: M4×14 through 8 mm engages **6 mm** in the HGH15CA block.
- Laser bracket: 20 − 2.5 − 10 = **7.5 mm** into the left backing bar.
- M5 counterbore 3.5 mm leaves 2.5 / 4.5 / 6.5 mm under the head in 6 / 8 / 10 mm plate respectively. The 4.2 mm M4-head relief leaves 1.8 / 3.8 / 5.8 mm. This is why the X carriage is 8 mm rather than 6 mm.
- Bearing of a 200 N shear load on one M6 hole in 8 mm steel: `σ = F/(d t) = 200/(6 × 8)` = **4.17 MPa**, far below 235 MPa. Deflection and local remaining thickness govern the choice.

#### Mass effect on the drives

- Each additional kilogram on Z at 1 m/s² adds `1 × (9.81 + 1) × 0.000884` = **0.0096 N·m**.
- Each additional kilogram on X adds `1 × (1 + 0.05 × 9.81) × 0.000884` = **0.0013 N·m**. On Y, the more heavily loaded motor takes 60% of that amount.

| X/Z thickness | Steel mass (kg) | Difference from chosen (kg) | X torque change (N·m) | Y torque change, loaded motor (N·m) | Z torque change (N·m) |
|---|---:|---:|---:|---:|---:|
| 4/4 | 3.518 | -3.974 | -0.0052 | -0.0031 | -0.0131 |
| 5/5 | 4.398 | -3.094 | -0.0041 | -0.0024 | -0.0109 |
| 6/6 | 5.278 | -2.214 | -0.0029 | -0.0018 | -0.0087 |
| 8/8 | 7.037 | -0.455 | -0.0006 | -0.0004 | -0.0044 |
| 10/10 | 8.796 | +1.304 | +0.0017 | +0.0010 | +0.0000 |
| 6/8 | 5.733 | -1.759 | -0.0023 | -0.0014 | -0.0044 |
| 6/10 | 6.188 | -1.304 | -0.0017 | -0.0010 | +0.0000 |
| 6 horizontal, 8 vertical / 10 | 6.842 | -0.650 | -0.0009 | -0.0005 | +0.0000 |
| **8/10 — built** | 7.492 | +0.000 | +0.0000 | +0.0000 | +0.0000 |

#### Recommendation

Build the **X carriage from 8 mm steel and the Z slide from 10 mm steel**. At 100 N the combined Y deflection is **0.0319 mm**, within the requested 0.02–0.05 mm. The force needed to reach 0.05 mm is 100 × 0.05/0.0319 = **157 N**. None of 4, 5, 6, 8 or 10 mm keeps the total below 0.05 mm at the full 200 N: even 10 mm throughout gives 0.0588 mm. The chosen mix saves 8.796 − 7.492 = **1.304 kg** compared with 10 mm throughout, while leaving enough steel under counterbores and relief pockets.

A thicker Z slide gives diminishing returns: 8 mm X carriage with 12 mm Z bars gives 0.0568 mm at 200 N (+0.455 kg); with 20 mm Z bars it gives 0.0450 mm at 200 N (+2.277 kg). The gantry beam also bends, so measure actual bit deflection with a dial indicator after assembly.

### Clearance check

Options A, B and C: **0 unintended clashes within groups and 0 collisions at all 27 combinations of minimum, middle and maximum X, Y and Z travel**. Travel remains 682 × 738.5 × 100 mm. The centre spine ends at Z = 460, 1 mm below the Z motor at Z = 461. Bottom remains flush at Z = 0.

---

## 0. Combined Y Screw and Hold-Down Angles (29 December 2026; Earlier Revision)

Each frame corner now uses **one continuous 282 mm piece of 100×75×6 angle**, replacing the separate 150 mm Y screw bracket and 60 mm hold-down bracket (4 angles instead of 8). This shared change is applied to gantry options A, B and C.

- Front angles: `Y = 0..282 mm`; rear angles: `Y = 838..1120 mm`.
- Full 100 mm horizontal leg; vertical leg trimmed to 48 mm; real 10 mm root fillet.
- Four M10 through-bolts per angle, each with a 44 mm `16×3` crush sleeve: front `Y = 104, 132` (M10×85, shared with the frame corner) and `237, 267` (M10×80); rear `Y = 853, 883, 988, 1016`.
- BF12/BK12 remain tapped M6 into the 6 mm foot, 2 mm clear of the root fillet. M10 clamp slots remain at `X = -89` on the left and `X = 1109` on the right, centred at `Y = 252` front and `Y = 868` rear.
- Each combined angle is **1.904 kg**. Main model: **225 modelled parts** (previously 229), **92.65 kg** (previously 90.23 kg, +2.42 kg). Fastener quantities are unchanged.
- Option A now uses `4×282 + 4×48 + 2×52 = 1424 mm` of the existing 100×75×6 angle for the frame and gantry (previously 1136 mm). Including the 100 mm laser bracket offcut, the total is **1524 mm**, plus saw cuts.
- Clearance over the full travel: the Y nut housing passes over the added length of the angles at `Z = 11 mm`, which is **5 mm above** the 6 mm foot. It reaches `Y = 159.2 mm` at the front limit and `Y = 937.8 mm` at the rear limit. It is 5.6 mm clear of the corner bolt heads and 7.6 mm clear of the hold-down bolt heads; the clamp slot is 9.5 mm outboard of the housing. The nuts and washers on actual hold-down clamps are not modelled, so keep those clamp washers inside the outboard area.
- Inside each Y tube, the 25×6 backing strip starts at `Z = 41 mm`: **8 mm above** the sleeves (`Z = 17..33 mm`) and **11 mm above** the M10 bolt shanks. The closest neighbouring sleeves have 12 mm between them.
- No unintended clashes: 0 within groups, 0 at all 27 travel test poses, and 0 in the additional continuous check around the combined angles. Travel remains `682 × 738.5 × 100 mm`; bottom remains flush at `Z = 0`.

## 1. Earlier Audit Fixes (Historical; Steel Conversion Above Takes Precedence)

The following section records earlier changes from the initial bolted rebuild. Where it describes aluminium carriage parts or their previous fasteners, use the current steel conversion section.

1. **Gantry beam-to-upright joint (deleted blind internal end blocks):** Replaced the 2-bolt-through-2mm-wall internal end blocks with either **4× full-length M10 Class 8.8 tie rods** (Options A & C) or **2× vertical M10 through-bolts + `17.1×3.2` crush sleeves per end** (Option B). Zero clamping load on the 2 mm beam walls.
2. **Gantry upright-to-foot load path:** Replaced the single 28 mm cleat + unbolted rear gusset with a **monolithic `100×100×8` angle** (Option A), a **3-wall bolted saddle pocket** (Option B), or **twin front/rear `100×75×6` cleats with 12× M8 bolts/side** (Option C).
3. **Y-block bolt holes:** All 8× M5 holes per side drilled cleanly through the gantry foot/angle, with rear 4 counterbored flush beneath the beam and front outer 2 spot-faced clear of the `12 mm` root fillet on Option A.
4. **X HGR20 rails & X BF12/BK12 into 2 mm beam wall:** Added **2× internal `20×6×1012 mm` tapped mild steel backing strips** behind the front wall of the `100×50×2` beam for the X rails (`M5×18`) plus **2× internal `60×6 mm` tapped steel backing plates** for X BF12/BK12 (`M6×40` / `M6×38`). Coordinated cleanly with the 4× M10 tie rods (`4–5 mm` radial clearance).
5. **Y HGR20 rails into 3 mm Y-tubes:** Added **2× internal `25×6×1020 mm` tapped mild steel backing strips** inside the `50×50×3` Y tubes (`Z = 41..47`, `7.45 mm` above the `17.1×3.2` corner/hold-down anti-crush sleeves). Chosen over M5 rivnuts because rivnuts leave a `~0.8–1.0 mm` flange proud of the tube top that prevents precision HGR20 rails from seating flat.
6. **Z motor vs X-carriage spine clash:** Trimmed the X-carriage spine top from `Z = 465` to `Z = 460.0 mm` (`1.0 mm` clear below the Z NEMA 23 motor at `Z = 461.0`).
7. **X nut housing vs left X blocks clash:** Centred the X DSG16H nut housing (`X = 485..525`, flange `525..535`) and widened `XB_DX` from `70` to `74 mm` (`148 mm` c/c) so the left block grease nipple clears the housing by `2.25 mm`.
8. **All Z-axis fasteners modelled & reachable:** Trimmed X spacer height to `38 mm` (`±19`) and drilled all **16× M4 Z-block bolts** through `X_carriage_plate` from the rear with unobstructed wrench access; lengthened Z HGR15 bolts to `M4×18` into drilled/tapped `21×25` backing bars; added 10× M5 backing-bar bolts, 4× M5 Z-nut bolts, 4× M5 X-nut bolts, 4× M6 Z BF12/BK12 through-bolts + nylocs, 4× counterbored flush M6 router-clamp bolts (clearing `Z_BF12` during full plunge), and 4× flush-counterbored M5 laser-bracket bolts. Also centred all plum couplers inside the `integrated_mount` windows.
9. **SAISC root fillets & Y screw brackets:** Modelled real root fillets (`r1 = 10 mm` on `100×75×6`; `r1 = 12 mm` on `100×100×8`). Shifted Y ballscrews outward to `X = -48 / +1068 mm` and dropped the loose `2 mm` shims so BF12/BK12 sit directly on the `6 mm` angle foot (`YS_Z = 31.0 mm`), `2 mm` clear of the `10 mm` root fillet, **tapped M6 directly into the 6 mm steel foot** (6 full threads, flush `Z = 0` bottom). Each Y screw bracket is now combined with its hold-down into one 282 mm angle (see section 0). Locally spot-faced the fillet toe under the DIN 7349 corner washers.
10. **Outboard hold-down clamp slots:** Kept the full un-trimmed `100 mm` horizontal leg on the combined `100×75×6` angles (`X = -100..0`) and moved the M10 clamp slots to `X = -89` (`9.5 mm` outboard of the Y nut housing at `X = -74`). Because the nut housing is now `16 mm` clear of the vertical leg, replaced weak CSK M10 heads in the 6 mm leg with standard **M10×80 hex bolts + DIN 125 washers**.

---

## 2. Bolted Gantry Options — Side-by-Side Comparison

All 3 options deliver identical usable travel (**682.0 X × 738.5 Y × 100.0 Z mm**; bit tip `+25.0` home to `-75.0 mm` plunge), flush `Z = 0.0 mm` bottom, and **0 intra-group / 0 27-corner collisions**.

| Feature | **Option A (Recommended — Main)** | **Option B (Easiest Build)** | **Option C (Max Cheek Stiffness)** |
| :--- | :--- | :--- | :--- |
| **GLB file** | `open-bottom-cnc-router.glb` & `gantry-options/gantry-option-A-angle-tierods.glb` | `gantry-options/gantry-option-B-beam-on-risers.glb` | `gantry-options/gantry-option-C-deep-plate-tierods.glb` |
| **Upright architecture** | 1-piece **`100×100×8` SAISC angle** per side + bolted `100×75×6` Y-nut outrigger + rear shear stop | L-notched **`10 mm` steel foot plate** + `100×75×6` outer end-cap & rear gusset + `6×50` top strap | **`10 mm` steel foot + `10 mm` deep side plate** (`110 mm` cheek) + front & rear `100×75×6` cleats |
| **Beam joint** | **4× full-length M10 (8.8) tie rods** + rear shear stop | **2× vertical M10 through-bolts + `17.1×3.2` crush sleeves** per end | **4× full-length M10 (8.8) tie rods** |
| **Total mass / Gantry mass** | **101.65 kg** / **29.98 kg** | **103.16 kg** / **31.50 kg** | **108.31 kg** / **36.65 kg** |
| **Under-gantry clearance** | `88.0 mm` | `90.0 mm` | `90.0 mm` |
| **Parts count** | 236 | 238 | 236 |
| **Stiffness** | **Very high** — monolithic L-section has zero upright-to-foot joint; 70 kN tie-rod preload locks beam ends dead square. | **Good** — solid vertical clamp (35 kN/end) + 3-wall pocket, slightly lower lateral racking stiffness than full tie-rod cheeks. | **Highest** — full 110 mm tall 10 mm steel cheek covers 100% of beam height + 70 kN tie-rod preload + 12× M8 cleat bolts/side. |
| **Buildability (grinder, drill press, taps, X2L)** | **Medium** — need to cut 1 BK12 window (right side), trim front horizontal leg to `52 mm`, and locally grind/mill the `12 mm` root fillet at the beam seat (`71 mm` long). | **Easiest** — **NO tie rods, NO right-side BK12 window cutout, NO root-fillet grinding**. Just flat cuts, straight drilling, and `17.1×3.2` sleeve cutting. | **Medium-hard** — no root-fillet grinding and no outrigger, but needs 1 BK12 window cutout, heavier 10 mm plate cutting, and 24× M8 cleat holes. |
| **New steel to buy (gantry only)** | `0.6 m` of `100×100×8` angle + `4 × 1.1 m` M10 8.8 rod | `2×` `10 mm` steel foot plates (~190×290 mm) — all angles from existing `100×75×6` | `2×` `10 mm` foot plates (132×293) + `2×` `10 mm` side plates (110×293) + `4 × 1.1 m` M10 8.8 rod |

### Recommendation
- **Go with Option A** if you want the cleanest, stiffest, lightest-for-its-rigidity bolted gantry with the fewest joints (zero upright-to-foot seam!). Locally relieving `~71 mm` of the `12 mm` root fillet on the X2L mini mill (or with a flap disc + straightedge) takes 15 minutes per side.
- **Pick Option B** if you'd rather skip buying `100×100×8` angle, skip cutting the right-side BK12 window, and skip 1 m tie rods altogether — it is genuinely strong for Supawood/MDF/wood/foam and the fastest to fabricate on a drill press.
- **Pick Option C** only if you can get the `10 mm` steel foot & side plates laser-cut locally (which eliminates the window cutting and hole layout) and want maximum cheek height without an outrigger.

---

## 3. Worked Engineering Numbers

### A. 4× M10 Class 8.8 Tie-Rod Preload & Shear Capacity (Options A & C)
- M10×1.5 Class 8.8 proof load: `F_p = A_t · σ_p = 58.0 mm² × 600 MPa = 34.8 kN` per rod.
- Conservative assembly torque (lightly oiled, `K ≈ 0.20`): **`T = 35 N·m`** (well below the `~49 N·m` max for 8.8).
- Preload per rod: `F_i = T / (K · d) = 35 / (0.20 × 0.010) = 17.5 kN`.
- Total axial clamping force across 4 rods: **`4 × 17.5 kN = 70.0 kN`** (compressive stress on the `100×50×2` RHS cross-section `A = 584 mm²` is `120 MPa`, well below 250 MPa yield, and Euler buckling of the 1 m beam is >350 kN).
- Dry steel-on-steel friction shear capacity at each beam end (`μ = 0.20`): **`F_shear = 0.20 × 70.0 kN = 14.0 kN`** — more than **70×** typical router cutting loads (`100–200 N`), backed up by the bolted rear shear stop on Option A.

### B. Option B Vertical M10 Through-Bolt Clamp Load
- 2× M10 (8.8) vertical bolts per end through `17.1×3.2` crush sleeves (`A_sleeve = 139.7 mm²`, yield `~30 kN` each) torqued to `35 N·m` -> **`35.0 kN`** clamping force per end (`7.0 kN` friction resistance at `μ = 0.20`), plus positive mechanical capture by the outer end-cap and rear gusset angles.

### C. Rail & Bearing-Block Thread Engagement (Internal 6 mm Steel Backing Strips)
- **Y HGR20 rails (M5×0.8 into `25×6` steel strip):** `6.0 / 0.8 = 7.5 full threads` (`1.2×D`, vs `3.7` threads in the 3 mm tube wall). Pull-out strength in mild steel > `12 kN` per bolt.
- **X HGR20 rails (M5×0.8 into `20×6` steel strip):** `7.5 full threads` (vs `2.5` threads in the 2 mm beam wall, which would strip).
- **X & Y BF12/BK12 (M6×1.0 into `6 mm` steel backing plate / angle foot):** `6.0 / 1.0 = 6.0 full threads` (`1.0×D`). Flush `Z = 0` bottom preserved on Y brackets.
- **Current Z HGR15 rails:** 8× M4×16 through the rails into the 75×6 carriage verticals or their lower extensions.

---

## 4. Full-Length 6 m Nesting Plan & Shopping List (Option A — 4 Bought Sizes)

Prices below: **Macsteel Nov 2026 list, full 6 m lengths incl. VAT** (Hermanus prices may differ; excludes cutting and delivery). Saw kerf assumed: **3 mm per cut**.

### Bought Steel (4 Stock Sizes Only — 1 × 6 m Length Each)

| Stock size | Qty to buy | Nested pieces (mm) | Cuts | Total used (incl. 3 mm kerf) | Leftover | Macsteel 6 m incl. VAT |
|---|---|---|---:|---:|---:|---:|
| **SHS 50×50×3** (`TS_355M_0038`) | 1 × 6 m | 2×1120 (Y tubes) + 2×920 (X cross tubes) | 4 | 4,092 mm | 1,908 mm | **R748.65** |
| **Flat 100×10** (`FB_S355RA_0057`) | 1 × 6 m | 2×230 (X carriage horiz only) | 2 | 466 mm | 5,534 mm | **R1,038.86** |
| **Flat 20×6** (`FB_CQ_0015`) | 1 × 6 m | 2×1020 (Y strips) + 2×1012 (X strips) + 2×52 (shear stops) | 6 | 4,186 mm | 1,814 mm | **R136.28** |
| **Round tube 19×2.0** (`TR_CHT1_0148`) | 1 × 6 m | 24×44 (anti-crush sleeves) | 24 | 1,128 mm | 4,872 mm | **R112.95** |
| **Total bought steel** | **4 × 6 m** | **Zero sheet/plate, zero odd sizes** | | | | **R2,036.74** |

### Owned Steel Used (No Purchase Needed)

| Own stock size | Nested pieces (mm) | Cuts | Total used (incl. 3 mm kerf) |
|---|---|---:|---:|
| **100×50×2 RHS** | 1×1020 (gantry beam) | 1 | 1,023 mm |
| **100×75×6 angle** | 2×270 (gantry A uprights) + 4×282 (combined Y angles) + 4×48 (P1 cleats) + 2×52 (Y-nut outriggers) + 1×100 (laser bracket) + 2×250 (Z slide) | 15 | 2,609 mm |
| **75×6 flat** | 4×50 (P3 cheeks) + 28 + 32 (X BF12/BK12 backing, trim to 60 tall) + 2×202 (X vert sides) + 1×407 (X vert spine) + 2×49 (lower extensions) + 169 (Z strap) + 2×65 (Z ties) | 14 | 1,510 mm |
| **75×15 flat** | 4×38 (X spacers) + 4×40 (Y-nut drive spacers, mill 2 pcs to 14 mm) | 8 | 336 mm |

### Cancel from Earlier Steel & Pipes Quote / Earlier Lists
Cancel **all** of these: `16×3` round tube, `100×8` flat, `80×8` flat, `70×8` flat, `40×8` flat, `50×6` flat, `25×6` flat, `60×6` flat, `100×100×8` equal angle, `25×25` square bar, `17.1×3.2` seamless pipe, `4 mm` plate, and `10 mm` plate.

### Hardware (Separate from Steel)
- `2 × 3 m` M10 Class 8.8 threaded rod (for 4× `1066 mm` tie rods; confirm grade 8.8).
- No purchased router mount: the 75×6 front strap clamps the 65 mm router. 2× laser spacer sleeves (`8 OD × 4.5 ID × 12 mm`) + fasteners in the PDF schedule.
