# Open-Bottom CNC Router — v4 Audited Bolted Rebuild Notes

**Revision:** 29 December 2026 — all fabricated parts in steel; combined Y screw and hold-down angles retained; one-piece bolted laser angle bracket.  
**Backup before combining the angles:** previous v4 model saved locally as `cnc-backup-v4-pre-merged-angles`.  
**Main rebuilt model (Option A):** `/workspace/cnc-router-600x900/open-bottom-cnc-router.glb`  
**All 3 gantry variants:** `/workspace/cnc-router-600x900/gantry-options/`  
**Verification:** 0 intra-group mesh clashes, 0 inter-group collisions across all 27 travel corners, flush bottom (`min Z = 0.0 mm`) across **all 3 options**.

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

The following section records earlier v4 changes. Where it describes aluminium carriage parts or their previous fasteners, use the current steel conversion section.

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
- **Z HGR15 rails (M4×18 into 25×25 steel backing bar):** 8.3 mm engagement = 11.8 full threads.

---

## 4. Updated SA Steel Cut List (What to Buy vs Existing Stock)

### Already Owned (No Purchase Needed)
- `100×50×2` RHS: `1 × 1020 mm` (gantry beam)
- `100×75×6` angle:
  - 4× `282 mm` (combined Y screw and hold-down angles, full 100 mm horizontal leg, vertical leg trimmed to 48 mm)
  - 4× `48 mm` (frame corner inside cleats P1)
  - Option A: + 2× `52 mm` (Y-nut outriggers)
  - Option B: + 2× `70 mm` (outer end-caps) + 2× `102 mm` (rear gussets)
  - Option C: + 2× `100 mm` (front cleats) + 2× `44 mm` (rear cleats)
  - All options: + 1× `100 mm` offcut (laser bracket; trim legs to 62 and 46 mm)
- `75×6` flat bar: Option B top straps only (2× `102×50`); not used in Option A
- `75×15` flat bar: four X carriage spacers and four pieces for the Y nut drive spacers

### To Buy Locally — Current Option A

Prices below: **Macsteel Nov 2026 list, incl. VAT**. Hermanus prices may differ. Prices exclude cutting and delivery.

| Item | Quantity | R/m | Total |
|---|---:|---:|---:|
| SHS 50×50×3 | 6 m | R124.77 | R748.62 |
| Angle 100×100×8 | 0.6 m | R262.72 | R157.63 |
| Flat 100×8 | 0.65 m | R138.51 | R90.03 |
| Flat 80×8 | 0.25 m | R110.81 | R27.70 |
| Flat 70×8 | 0.4 m | R96.96 | R38.78 |
| Flat 40×8 | 0.4 m | R56.61 | R22.64 |
| Flat 100×10 | 0.3 m | R173.14 | R51.94 |
| Square bar 25×25 | 0.55 m | R108.58 | R59.72 |
| Flat 25×6 | 2.1 m | R26.54 | R55.73 |
| Flat 20×6 | 2.1 m | R22.71 | R47.69 |
| Flat 60×6 | 0.1 m | R62.33 | R6.23 |
| Pipe 17.1 OD × 3.2 seamless, 10 NB SCH80 | 1.1 m | R188.14 | R206.95 |
| **Total priced steel** | | | **R1513.66** |

- 4 mm steel plate offcut, at least 52×40 mm, for the Z nut packing plate.
- 2× 3 m M10 class 8.8 threaded rod; confirm grade separately.
- Purchased standard 65 mm router mount.
- Cancel the previously requested 16×3 tube. The previously requested 50×6 flat and 10 mm plate are not needed for option A.
- Options B and C retain their own gantry uprights and still need 10 mm steel plate for those parts; the 100×100×8 uprights are option A only.
