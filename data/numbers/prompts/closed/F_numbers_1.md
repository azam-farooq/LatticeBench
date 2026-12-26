# LatticeBench: numbers for periodic strut lattices

Below you find descriptions of several lattices. Answer the same three questions about each one. The lattices are unrelated to each other.

## How a lattice is described

- The cell is a cube with edge a. It is repeated without gaps along x, y and z, so the lattice is infinite.
- All struts are straight, solid and round, have the same radius r and consist of the same elastic material with a Poisson's ratio of 0.3.
- "drawn cell": the list shows everything that can be seen in one closed cell, including what lies on its faces, edges and corners. When the cell is repeated, points that coincide are one node, and struts that coincide are one strut.
- Coordinates, a and r of one lattice share one unit of length.
- Each description ends with the objects that the questions refer to: a load axis and a marked strut.

## The questions (always about the infinite lattice)

All joints are welded, and the struts behave as slender elastic beams. The radius of all struts is scaled so that the relative density is 1 %, that is, the summed volume of the distinct struts of a cell is one hundredth of the cell volume, ignoring overlap at the nodes. The load is a uniaxial stress along the load axis; the sides are free to move.

1. MODULUS: the effective Young's modulus along the load axis, in millionths of the Young's modulus of the solid. An error of up to 10 % counts as correct.
2. POISSON: minus the strain along the next axis divided by the strain along the load axis. The next axis is y if the load axis is x, z if it is y, and x if it is z. An error of up to 0.05 counts as correct.
3. SHARE: the marked strut is removed together with all its periodic copies, and the other struts keep their radius. How many percent of MODULUS are left? An error of up to 5 percentage points counts as correct.

## The answers

Write one line of JSON for each lattice and nothing else:

{"id": "K123", "ans": [MODULUS, POISSON, SHARE], "conf": [3 numbers]}

"conf" holds, for each answer, the probability in percent (0 to 100) that it is right. Answer every question of every lattice, also where you have to guess; show doubt in "conf", not by leaving a gap.

## The lattices

### Lattice V325 (drawn cell)
a = 3.2 mm, r = 0.064 mm
Points: P1 (0, 1.6, 1.6); P2 (1.6, 1.6, 3.2); P3 (1.6, 0, 1.6); P4 (1.6, 3.2, 3.2); P5 (2.4, 1.6, 2.4); P6 (3.2, 3.2, 1.6); P7 (1.6, 3.2, 0); P8 (3.2, 0, 1.6); P9 (1.6, 0, 0); P10 (3.2, 1.6, 0); P11 (0.8, 2.4, 1.6); P12 (0, 1.6, 0); P13 (0.8, 1.6, 0.8); P14 (0, 3.2, 1.6); P15 (1.6, 0.8, 2.4); P16 (2.4, 0.8, 1.6); P17 (1.6, 0, 3.2); P18 (3.2, 1.6, 3.2); P19 (0, 0, 1.6); P20 (1.6, 3.2, 1.6); P21 (1.6, 2.4, 0.8); P22 (0, 1.6, 3.2); P23 (3.2, 1.6, 1.6); P24 (1.6, 1.6, 0)
Struts: S1 P5-P15; S2 P2-P11; S3 P19-P3; S4 P13-P21; S5 P14-P20; S6 P21-P11; S7 P21-P7; S8 P4-P2; S9 P3-P16; S10 P15-P16; S11 P24-P9; S12 P23-P10; S13 P3-P8; S14 P13-P3; S15 P14-P11; S16 P7-P24; S17 P5-P16; S18 P17-P2; S19 P13-P12; S20 P2-P15; S21 P12-P1; S22 P13-P1; S23 P5-P20; S24 P21-P23; S25 P8-P16; S26 P21-P24; S27 P15-P17; S28 P11-P13; S29 P11-P20; S30 P6-P20; S31 P23-P5; S32 P18-P5; S33 P22-P1; S34 P1-P15; S35 P16-P24; S36 P18-P23
Load axis: x. Marked strut: S22

### Lattice B429 (drawn cell)
a = 640 um, r = 32 um
Points: P1 (320, 640, 160); P2 (0, 480, 320); P3 (640, 160, 320); P4 (160, 320, 0); P5 (480, 320, 640); P6 (0, 160, 320); P7 (320, 640, 480); P8 (320, 0, 160); P9 (640, 480, 320); P10 (320, 0, 480); P11 (480, 320, 0); P12 (160, 320, 640)
Struts: S1 P8-P3; S2 P4-P2; S3 P7-P1; S4 P12-P6; S5 P7-P2; S6 P1-P11; S7 P8-P10; S8 P1-P9; S9 P6-P10; S10 P10-P12; S11 P7-P5; S12 P8-P4; S13 P12-P5; S14 P11-P4; S15 P3-P5; S16 P6-P2; S17 P9-P11; S18 P3-P9
Load axis: y. Marked strut: S16

### Lattice F937 (drawn cell)
a = 5.6 mm, r = 0.224 mm
Points: P1 (5.6, 4.2, 4.2); P2 (0, 0, 1.4); P3 (4.2, 0, 2.8); P4 (5.6, 4.2, 2.8); P5 (0, 5.6, 1.4); P6 (4.2, 5.6, 2.8); P7 (4.2, 2.8, 0); P8 (0, 4.2, 2.8); P9 (0, 4.2, 4.2); P10 (0, 1.4, 1.4); P11 (4.2, 4.2, 5.6); P12 (2.8, 4.2, 5.6); P13 (4.2, 5.6, 4.2); P14 (4.2, 4.2, 0); P15 (1.4, 0, 1.4); P16 (5.6, 0, 1.4); P17 (4.2, 2.8, 5.6); P18 (5.6, 1.4, 1.4); P19 (1.4, 1.4, 5.6); P20 (2.8, 2.8, 1.4); P21 (4.2, 0, 4.2); P22 (1.4, 1.4, 0); P23 (1.4, 5.6, 1.4); P24 (2.8, 4.2, 0)
Struts: S1 P4-P17; S2 P23-P13; S3 P18-P21; S4 P9-P10; S5 P9-P23; S6 P20-P8; S7 P20-P2; S8 P9-P19; S9 P19-P21; S10 P6-P12; S11 P15-P21; S12 P14-P22; S13 P24-P5; S14 P3-P20; S15 P7-P16; S16 P11-P19; S17 P14-P18; S18 P8-P12; S19 P17-P3; S20 P1-P18; S21 P14-P23
Load axis: y. Marked strut: S6

### Lattice H511 (drawn cell)
a = 6.4 mm, r = 0.192 mm
Points: P1 (0, 6.4, 3.2); P2 (3.2, 0, 0); P3 (0, 3.2, 3.2); P4 (3.2, 1.6, 0); P5 (3.2, 0, 4.8); P6 (6.4, 4.8, 3.2); P7 (1.6, 0, 3.2); P8 (0, 1.6, 3.2); P9 (3.2, 6.4, 0); P10 (1.6, 3.2, 6.4); P11 (6.4, 3.2, 4.8); P12 (6.4, 3.2, 0); P13 (0, 4.8, 3.2); P14 (6.4, 3.2, 3.2); P15 (3.2, 4.8, 6.4); P16 (1.6, 6.4, 3.2); P17 (3.2, 0, 1.6); P18 (3.2, 4.8, 0); P19 (0, 3.2, 4.8); P20 (3.2, 6.4, 3.2); P21 (6.4, 1.6, 3.2); P22 (4.8, 3.2, 6.4); P23 (6.4, 6.4, 3.2); P24 (4.8, 0, 3.2); P25 (3.2, 6.4, 4.8); P26 (0, 3.2, 1.6); P27 (1.6, 3.2, 0); P28 (0, 3.2, 6.4); P29 (4.8, 6.4, 3.2); P30 (6.4, 0, 3.2); P31 (3.2, 1.6, 6.4); P32 (3.2, 3.2, 0); P33 (3.2, 0, 6.4); P34 (3.2, 6.4, 6.4); P35 (3.2, 3.2, 6.4); P36 (6.4, 3.2, 1.6); P37 (4.8, 3.2, 0); P38 (3.2, 6.4, 1.6); P39 (6.4, 3.2, 6.4); P40 (0, 3.2, 0); P41 (0, 0, 3.2); P42 (3.2, 0, 3.2)
Struts: S1 P8-P27; S2 P8-P3; S3 P33-P31; S4 P42-P37; S5 P38-P14; S6 P27-P20; S7 P16-P40; S8 P42-P5; S9 P6-P32; S10 P39-P29; S11 P22-P35; S12 P17-P14; S13 P20-P10; S14 P3-P25; S15 P27-P38; S16 P20-P38; S17 P42-P17; S18 P5-P3; S19 P20-P25; S20 P7-P40; S21 P11-P33; S22 P3-P13; S23 P28-P19; S24 P16-P28; S25 P14-P21; S26 P34-P19; S27 P27-P42; S28 P38-P6; S29 P4-P41; S30 P8-P32; S31 P24-P30; S32 P10-P35; S33 P22-P6; S34 P16-P26; S35 P24-P11; S36 P39-P24; S37 P36-P18; S38 P29-P15; S39 P35-P8; S40 P35-P13; S41 P16-P1; S42 P18-P9; S43 P15-P1; S44 P14-P6; S45 P15-P23; S46 P4-P30; S47 P32-P21; S48 P19-P33; S49 P22-P20; S50 P23-P29; S51 P5-P22; S52 P41-P31; S53 P2-P36; S54 P12-P36; S55 P3-P38; S56 P8-P5; S57 P4-P2; S58 P7-P41; S59 P32-P37; S60 P23-P18; S61 P15-P34; S62 P36-P9; S63 P9-P26; S64 P24-P12; S65 P26-P40; S66 P5-P14; S67 P22-P42; S68 P19-P31; S69 P35-P6; S70 P11-P39; S71 P7-P4; S72 P27-P32
Load axis: z. Marked strut: S37

### Lattice H957 (drawn cell)
a = 6.4 mm, r = 0.192 mm
Points: P1 (6.4, 1.6, 4.8); P2 (6.4, 6.4, 4.8); P3 (0, 1.6, 6.4); P4 (4.8, 6.4, 6.4); P5 (4.8, 0, 0); P6 (0, 6.4, 4.8); P7 (0, 1.6, 0); P8 (4.8, 3.2, 3.2); P9 (6.4, 0, 4.8); P10 (1.6, 6.4, 1.6); P11 (1.6, 4.8, 0); P12 (4.8, 1.6, 6.4); P13 (6.4, 1.6, 0); P14 (4.8, 1.6, 0); P15 (4.8, 6.4, 4.8); P16 (1.6, 0, 1.6); P17 (0, 4.8, 1.6); P18 (4.8, 0, 6.4); P19 (0, 0, 4.8); P20 (4.8, 6.4, 0); P21 (4.8, 0, 4.8); P22 (0, 1.6, 4.8); P23 (1.6, 4.8, 6.4); P24 (6.4, 4.8, 1.6); P25 (6.4, 1.6, 6.4); P26 (3.2, 1.6, 3.2); P27 (3.2, 3.2, 4.8)
Struts: S1 P24-P1; S2 P26-P5; S3 P2-P8; S4 P19-P3; S5 P2-P4; S6 P8-P27; S7 P12-P1; S8 P22-P23; S9 P22-P17; S10 P27-P6; S11 P26-P27; S12 P17-P11; S13 P8-P20; S14 P10-P11; S15 P23-P15; S16 P10-P15; S17 P5-P13; S18 P16-P14; S19 P8-P13; S20 P9-P18; S21 P25-P18; S22 P24-P14; S23 P11-P14; S24 P7-P26; S25 P15-P24; S26 P3-P27; S27 P23-P12; S28 P4-P27; S29 P21-P1; S30 P16-P21; S31 P26-P8; S32 P21-P12; S33 P17-P10; S34 P22-P16; S35 P19-P26; S36 P9-P25
Load axis: z. Marked strut: S24
