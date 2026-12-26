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

### Lattice B331 (drawn cell)
a = 880 um, r = 44 um
Points: P1 (440, 0, 440); P2 (0, 0, 660); P3 (0, 440, 440); P4 (220, 880, 880); P5 (0, 660, 880); P6 (880, 880, 660); P7 (440, 440, 0); P8 (880, 440, 440); P9 (220, 880, 0); P10 (220, 0, 0); P11 (440, 440, 880); P12 (0, 660, 0); P13 (0, 880, 660); P14 (220, 0, 880); P15 (880, 660, 0); P16 (880, 660, 880); P17 (440, 880, 440); P18 (880, 0, 660)
Struts: S1 P18-P8; S2 P18-P1; S3 P17-P16; S4 P4-P13; S5 P17-P6; S6 P8-P15; S7 P11-P18; S8 P2-P11; S9 P10-P1; S10 P12-P9; S11 P2-P14; S12 P12-P3; S13 P3-P10; S14 P11-P14; S15 P7-P10; S16 P7-P15; S17 P17-P15; S18 P3-P2; S19 P16-P6; S20 P5-P4; S21 P3-P9; S22 P11-P16; S23 P13-P5; S24 P17-P9
Load axis: y. Marked strut: S13

### Lattice B692 (drawn cell)
a = 880 um, r = 26.4 um
Points: P1 (220, 220, 0); P2 (880, 660, 660); P3 (440, 440, 0); P4 (0, 880, 0); P5 (0, 220, 220); P6 (880, 0, 0); P7 (0, 0, 880); P8 (0, 660, 660); P9 (0, 440, 440); P10 (660, 660, 880); P11 (880, 220, 220); P12 (0, 0, 0); P13 (880, 440, 440); P14 (440, 440, 880); P15 (220, 880, 220); P16 (880, 0, 880); P17 (0, 880, 880); P18 (660, 880, 660); P19 (660, 0, 660); P20 (660, 660, 0); P21 (220, 220, 880); P22 (220, 0, 220); P23 (440, 880, 440); P24 (440, 0, 440); P25 (880, 880, 0); P26 (880, 880, 880)
Struts: S1 P19-P24; S2 P3-P6; S3 P14-P17; S4 P26-P10; S5 P24-P22; S6 P7-P24; S7 P25-P13; S8 P14-P10; S9 P12-P22; S10 P22-P3; S11 P20-P13; S12 P9-P4; S13 P12-P1; S14 P14-P21; S15 P15-P23; S16 P9-P5; S17 P24-P6; S18 P3-P4; S19 P23-P8; S20 P19-P16; S21 P10-P13; S22 P8-P9; S23 P16-P13; S24 P2-P23; S25 P1-P9; S26 P14-P16; S27 P14-P18; S28 P2-P26; S29 P21-P7; S30 P15-P4; S31 P24-P5; S32 P20-P3; S33 P23-P18; S34 P9-P21; S35 P2-P13; S36 P25-P20; S37 P3-P15; S38 P5-P12; S39 P11-P13; S40 P19-P14; S41 P7-P9; S42 P17-P23; S43 P25-P23; S44 P11-P24; S45 P26-P18; S46 P17-P8; S47 P11-P6; S48 P3-P1
Load axis: x. Marked strut: S44

### Lattice C396 (drawn cell)
a = 7.2 mm, r = 0.288 mm
Points: P1 (7.2, 5.4, 0); P2 (1.8, 1.8, 7.2); P3 (7.2, 5.4, 3.6); P4 (1.8, 0, 7.2); P5 (7.2, 3.6, 5.4); P6 (0, 5.4, 7.2); P7 (1.8, 1.8, 3.6); P8 (0, 5.4, 3.6); P9 (3.6, 7.2, 1.8); P10 (7.2, 5.4, 1.8); P11 (7.2, 1.8, 1.8); P12 (0, 5.4, 1.8); P13 (1.8, 1.8, 0); P14 (5.4, 1.8, 3.6); P15 (0, 3.6, 5.4); P16 (3.6, 5.4, 1.8); P17 (1.8, 7.2, 7.2); P18 (3.6, 0, 1.8); P19 (1.8, 3.6, 5.4); P20 (1.8, 7.2, 5.4); P21 (5.4, 3.6, 5.4); P22 (3.6, 3.6, 3.6); P23 (1.8, 7.2, 3.6); P24 (5.4, 7.2, 5.4); P25 (5.4, 5.4, 3.6); P26 (5.4, 5.4, 7.2); P27 (3.6, 1.8, 1.8); P28 (0, 5.4, 0); P29 (1.8, 0, 5.4); P30 (1.8, 0, 0); P31 (1.8, 7.2, 0); P32 (5.4, 0, 5.4); P33 (0, 1.8, 1.8); P34 (5.4, 5.4, 0); P35 (1.8, 0, 3.6); P36 (7.2, 5.4, 7.2)
Struts: S1 P27-P12; S2 P13-P27; S3 P2-P15; S4 P19-P2; S5 P27-P22; S6 P10-P25; S7 P23-P20; S8 P14-P27; S9 P28-P12; S10 P7-P33; S11 P22-P24; S12 P33-P29; S13 P6-P20; S14 P22-P7; S15 P32-P2; S16 P26-P24; S17 P2-P8; S18 P10-P3; S19 P24-P23; S20 P28-P9; S21 P1-P22; S22 P12-P8; S23 P30-P7; S24 P1-P10; S25 P30-P14; S26 P20-P17; S27 P14-P2; S28 P34-P23; S29 P11-P34; S30 P10-P22; S31 P11-P32; S32 P35-P29; S33 P10-P21; S34 P15-P17; S35 P34-P13; S36 P14-P5; S37 P29-P22; S38 P10-P24; S39 P21-P20; S40 P16-P25; S41 P14-P19; S42 P16-P14; S43 P16-P34; S44 P13-P33; S45 P8-P33; S46 P32-P35; S47 P25-P24; S48 P22-P21; S49 P35-P27; S50 P31-P12; S51 P11-P3; S52 P22-P25; S53 P27-P30; S54 P34-P9; S55 P12-P16; S56 P14-P18; S57 P3-P14; S58 P21-P3; S59 P20-P19; S60 P7-P19; S61 P36-P14; S62 P21-P26; S63 P14-P34; S64 P22-P4; S65 P35-P14; S66 P36-P21; S67 P17-P19; S68 P36-P25; S69 P29-P7; S70 P28-P16; S71 P27-P29; S72 P22-P33; S73 P27-P34; S74 P4-P29; S75 P2-P21; S76 P21-P14; S77 P2-P26
Load axis: y. Marked strut: S8

### Lattice D539 (drawn cell)
a = 3.2 mm, r = 0.128 mm
Points: P1 (2.4, 1.6, 0.8); P2 (0.8, 3.2, 3.2); P3 (3.2, 2.4, 3.2); P4 (0, 2.4, 0); P5 (2.4, 0.8, 0); P6 (2.4, 0.8, 2.4); P7 (0.8, 1.6, 0.8); P8 (1.6, 0.8, 0.8); P9 (0.8, 0, 0); P10 (0.8, 0, 3.2); P11 (0.8, 3.2, 0); P12 (3.2, 2.4, 0); P13 (0, 2.4, 3.2); P14 (0.8, 2.4, 0); P15 (2.4, 0.8, 3.2); P16 (0.8, 2.4, 3.2); P17 (1.6, 2.4, 0.8)
Struts: S1 P5-P14; S2 P6-P17; S3 P7-P9; S4 P8-P1; S5 P15-P10; S6 P8-P7; S7 P14-P17; S8 P5-P9; S9 P14-P7; S10 P7-P4; S11 P1-P17; S12 P6-P15; S13 P3-P15; S14 P17-P7; S15 P12-P1; S16 P4-P8; S17 P17-P11; S18 P5-P17; S19 P17-P12; S20 P16-P6; S21 P11-P4; S22 P6-P5; S23 P5-P7; S24 P6-P7; S25 P1-P5; S26 P5-P12; S27 P15-P16; S28 P13-P2; S29 P8-P9; S30 P1-P11; S31 P8-P5
Load axis: z. Marked strut: S20

### Lattice Q756 (drawn cell)
a = 320 um, r = 6.4 um
Points: P1 (240, 240, 160); P2 (160, 160, 320); P3 (320, 80, 160); P4 (80, 160, 80); P5 (0, 160, 80); P6 (160, 0, 0); P7 (160, 0, 320); P8 (320, 160, 160); P9 (80, 160, 0); P10 (80, 0, 80); P11 (80, 240, 80); P12 (160, 320, 160); P13 (320, 0, 160); P14 (160, 240, 240); P15 (320, 320, 160); P16 (160, 80, 320); P17 (160, 80, 0); P18 (0, 80, 160); P19 (0, 320, 160); P20 (0, 160, 160); P21 (160, 320, 320); P22 (320, 160, 80); P23 (160, 0, 160); P24 (240, 160, 240); P25 (80, 320, 80); P26 (160, 160, 160); P27 (160, 160, 0); P28 (80, 160, 320); P29 (160, 320, 0); P30 (0, 0, 160)
Struts: S1 P24-P8; S2 P29-P27; S3 P20-P19; S4 P20-P28; S5 P18-P14; S6 P22-P3; S7 P5-P18; S8 P16-P2; S9 P17-P9; S10 P26-P8; S11 P29-P4; S12 P18-P30; S13 P12-P27; S14 P11-P25; S15 P26-P18; S16 P26-P25; S17 P3-P8; S18 P10-P20; S19 P21-P2; S20 P26-P13; S21 P2-P28; S22 P11-P9; S23 P29-P12; S24 P1-P22; S25 P4-P11; S26 P24-P3; S27 P26-P2; S28 P13-P3; S29 P20-P18; S30 P3-P17; S31 P9-P29; S32 P15-P22; S33 P2-P14; S34 P22-P27; S35 P28-P16; S36 P26-P17; S37 P12-P24; S38 P24-P1; S39 P23-P30; S40 P8-P22; S41 P25-P12; S42 P28-P12; S43 P10-P27; S44 P6-P17; S45 P12-P20; S46 P27-P17; S47 P26-P10; S48 P1-P27; S49 P5-P19; S50 P7-P26; S51 P9-P27; S52 P8-P15; S53 P24-P2; S54 P24-P14; S55 P21-P28; S56 P20-P14; S57 P1-P8; S58 P14-P28; S59 P12-P26; S60 P5-P20; S61 P23-P10; S62 P4-P19; S63 P26-P11; S64 P1-P17; S65 P6-P23; S66 P16-P18; S67 P11-P5; S68 P16-P24; S69 P16-P7; S70 P19-P12; S71 P12-P22
Load axis: x. Marked strut: S15
