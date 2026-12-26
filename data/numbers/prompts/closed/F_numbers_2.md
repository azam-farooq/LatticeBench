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

### Lattice W434 (drawn cell)
a = 7.2 mm, r = 0.432 mm
Points: P1 (0, 0, 0); P2 (7.2, 1.8, 5.4); P3 (3.6, 1.8, 1.8); P4 (1.8, 5.4, 0); P5 (1.8, 0, 3.6); P6 (0, 1.8, 5.4); P7 (0, 1.8, 1.8); P8 (0, 3.6, 5.4); P9 (7.2, 0, 0); P10 (0, 0, 7.2); P11 (1.8, 3.6, 1.8); P12 (7.2, 7.2, 0); P13 (7.2, 3.6, 1.8); P14 (7.2, 1.8, 1.8); P15 (0, 3.6, 1.8); P16 (5.4, 3.6, 1.8); P17 (5.4, 3.6, 5.4); P18 (7.2, 1.8, 3.6); P19 (1.8, 5.4, 7.2); P20 (7.2, 0, 7.2); P21 (1.8, 3.6, 5.4); P22 (0, 1.8, 3.6); P23 (7.2, 7.2, 7.2); P24 (1.8, 7.2, 3.6); P25 (1.8, 1.8, 5.4); P26 (1.8, 1.8, 1.8); P27 (7.2, 3.6, 5.4); P28 (3.6, 1.8, 5.4)
Struts: S1 P22-P8; S2 P4-P24; S3 P19-P24; S4 P21-P8; S5 P6-P25; S6 P17-P23; S7 P5-P7; S8 P3-P28; S9 P3-P14; S10 P5-P26; S11 P4-P7; S12 P22-P1; S13 P15-P8; S14 P16-P18; S15 P17-P27; S16 P13-P18; S17 P16-P13; S18 P7-P26; S19 P9-P18; S20 P19-P6; S21 P11-P15; S22 P17-P21; S23 P11-P16; S24 P18-P17; S25 P20-P18; S26 P18-P27; S27 P22-P15; S28 P21-P11; S29 P22-P10; S30 P5-P6; S31 P5-P3; S32 P2-P28; S33 P27-P13; S34 P12-P16; S35 P25-P5; S36 P22-P21; S37 P26-P25; S38 P11-P22; S39 P28-P5; S40 P25-P28; S41 P3-P26
Load axis: x. Marked strut: S32

### Lattice D891 (drawn cell)
a = 8.8 mm, r = 0.352 mm
Points: P1 (2.2, 8.8, 0); P2 (6.6, 2.2, 0); P3 (6.6, 0, 6.6); P4 (8.8, 8.8, 6.6); P5 (0, 0, 2.2); P6 (0, 6.6, 8.8); P7 (0, 0, 6.6); P8 (8.8, 2.2, 8.8); P9 (0, 8.8, 2.2); P10 (0, 2.2, 0); P11 (6.6, 4.4, 0); P12 (6.6, 8.8, 6.6); P13 (8.8, 6.6, 6.6); P14 (0, 6.6, 0); P15 (8.8, 6.6, 0); P16 (2.2, 8.8, 6.6); P17 (4.4, 6.6, 6.6); P18 (2.2, 0, 0); P19 (2.2, 8.8, 8.8); P20 (6.6, 8.8, 8.8); P21 (0, 6.6, 4.4); P22 (6.6, 4.4, 6.6); P23 (6.6, 0, 8.8); P24 (8.8, 6.6, 2.2); P25 (8.8, 0, 2.2); P26 (0, 6.6, 2.2); P27 (0, 6.6, 6.6); P28 (8.8, 2.2, 0); P29 (0, 8.8, 6.6); P30 (4.4, 0, 6.6); P31 (8.8, 0, 6.6); P32 (2.2, 0, 8.8); P33 (6.6, 4.4, 8.8); P34 (6.6, 6.6, 0); P35 (8.8, 6.6, 4.4); P36 (6.6, 8.8, 0); P37 (6.6, 6.6, 4.4); P38 (8.8, 8.8, 2.2); P39 (6.6, 2.2, 8.8); P40 (6.6, 6.6, 8.8); P41 (2.2, 0, 6.6); P42 (6.6, 0, 0); P43 (4.4, 8.8, 6.6); P44 (0, 2.2, 8.8); P45 (8.8, 6.6, 8.8)
Struts: S1 P39-P41; S2 P23-P39; S3 P19-P6; S4 P35-P11; S5 P32-P7; S6 P28-P25; S7 P35-P12; S8 P2-P25; S9 P33-P22; S10 P7-P41; S11 P19-P29; S12 P37-P13; S13 P30-P3; S14 P5-P10; S15 P43-P21; S16 P12-P13; S17 P44-P7; S18 P43-P12; S19 P17-P22; S20 P4-P20; S21 P26-P1; S22 P41-P44; S23 P41-P32; S24 P1-P14; S25 P40-P43; S26 P4-P45; S27 P35-P22; S28 P44-P32; S29 P25-P42; S30 P21-P27; S31 P5-P18; S32 P24-P36; S33 P39-P8; S34 P40-P12; S35 P33-P40; S36 P15-P38; S37 P43-P37; S38 P30-P33; S39 P14-P9; S40 P12-P17; S41 P6-P29; S42 P39-P31; S43 P31-P23; S44 P24-P15; S45 P12-P37; S46 P45-P20; S47 P16-P6; S48 P24-P2; S49 P33-P13; S50 P14-P26; S51 P37-P22; S52 P16-P19; S53 P17-P40; S54 P34-P11; S55 P15-P36; S56 P13-P40; S57 P16-P26; S58 P29-P16; S59 P36-P38; S60 P35-P37; S61 P43-P17; S62 P8-P23; S63 P35-P13; S64 P2-P42; S65 P17-P37; S66 P2-P28; S67 P8-P31; S68 P17-P33; S69 P26-P9; S70 P22-P40; S71 P13-P22; S72 P18-P10; S73 P9-P1; S74 P42-P28; S75 P24-P38
Load axis: x. Marked strut: S1

### Lattice B655 (drawn cell)
a = 6.4 mm, r = 0.192 mm
Points: P1 (0, 3.2, 6.4); P2 (3.2, 6.4, 0); P3 (6.4, 6.4, 3.2); P4 (6.4, 3.2, 3.2); P5 (6.4, 0, 3.2); P6 (6.4, 3.2, 6.4); P7 (3.2, 0, 3.2); P8 (0, 6.4, 3.2); P9 (3.2, 0, 6.4); P10 (0, 3.2, 3.2); P11 (3.2, 3.2, 0); P12 (3.2, 3.2, 6.4); P13 (6.4, 3.2, 0); P14 (3.2, 6.4, 3.2); P15 (3.2, 6.4, 6.4); P16 (3.2, 0, 0); P17 (0, 0, 3.2); P18 (0, 3.2, 0)
Struts: S1 P3-P15; S2 P12-P1; S3 P9-P7; S4 P16-P18; S5 P5-P4; S6 P16-P7; S7 P1-P17; S8 P17-P10; S9 P14-P15; S10 P16-P17; S11 P9-P1; S12 P9-P5; S13 P10-P11; S14 P13-P2; S15 P2-P8; S16 P4-P12; S17 P4-P14; S18 P18-P8; S19 P3-P4; S20 P13-P3; S21 P6-P5; S22 P14-P2; S23 P11-P14; S24 P7-P10; S25 P12-P7; S26 P12-P6; S27 P11-P13; S28 P18-P11; S29 P8-P10; S30 P6-P15
Load axis: x. Marked strut: S29

### Lattice M836 (drawn cell)
a = 880 um, r = 26.4 um
Points: P1 (660, 220, 660); P2 (440, 880, 220); P3 (220, 880, 880); P4 (220, 220, 440); P5 (880, 880, 880); P6 (220, 880, 0); P7 (0, 0, 0); P8 (220, 440, 440); P9 (440, 0, 220); P10 (440, 0, 660); P11 (660, 440, 660); P12 (880, 0, 440); P13 (0, 880, 0); P14 (0, 0, 440); P15 (220, 0, 0); P16 (880, 880, 440); P17 (0, 0, 880); P18 (0, 880, 440); P19 (880, 0, 0); P20 (880, 880, 0); P21 (660, 220, 220); P22 (440, 880, 660); P23 (880, 0, 880); P24 (0, 880, 880); P25 (220, 220, 220); P26 (660, 440, 220); P27 (220, 0, 880); P28 (220, 220, 660)
Struts: S1 P15-P25; S2 P10-P17; S3 P6-P8; S4 P12-P21; S5 P10-P1; S6 P4-P14; S7 P5-P3; S8 P22-P2; S9 P21-P1; S10 P8-P26; S11 P20-P6; S12 P9-P12; S13 P15-P21; S14 P11-P12; S15 P9-P7; S16 P4-P11; S17 P6-P13; S18 P24-P22; S19 P3-P24; S20 P9-P4; S21 P10-P28; S22 P18-P24; S23 P8-P28; S24 P27-P10; S25 P10-P12; S26 P16-P20; S27 P19-P21; S28 P1-P12; S29 P28-P27; S30 P28-P14; S31 P26-P4; S32 P17-P14; S33 P2-P13; S34 P21-P25; S35 P8-P4; S36 P25-P9; S37 P2-P6; S38 P12-P19; S39 P8-P24; S40 P9-P15; S41 P25-P14; S42 P10-P4; S43 P6-P26; S44 P3-P11; S45 P3-P22; S46 P25-P8; S47 P27-P17; S48 P21-P9; S49 P1-P27; S50 P28-P17; S51 P9-P10; S52 P11-P1; S53 P13-P18; S54 P12-P26; S55 P13-P8; S56 P7-P25; S57 P8-P3; S58 P1-P23; S59 P5-P16; S60 P8-P11; S61 P28-P1; S62 P27-P23; S63 P12-P23; S64 P16-P22; S65 P7-P15; S66 P21-P26; S67 P2-P16; S68 P14-P8; S69 P11-P26; S70 P7-P14; S71 P19-P15
Load axis: z. Marked strut: S51

### Lattice W778 (drawn cell)
a = 4.8 mm, r = 0.144 mm
Points: P1 (0, 1.2, 1.2); P2 (1.2, 0, 3.6); P3 (3.6, 4.8, 1.2); P4 (3.6, 0, 2.4); P5 (4.8, 2.4, 3.6); P6 (0, 2.4, 3.6); P7 (0, 3.6, 3.6); P8 (3.6, 3.6, 0); P9 (1.2, 1.2, 0); P10 (2.4, 1.2, 0); P11 (3.6, 2.4, 4.8); P12 (0, 1.2, 2.4); P13 (4.8, 1.2, 2.4); P14 (3.6, 3.6, 4.8); P15 (4.8, 3.6, 3.6); P16 (3.6, 2.4, 0); P17 (2.4, 0, 3.6); P18 (3.6, 4.8, 2.4); P19 (1.2, 4.8, 3.6); P20 (2.4, 4.8, 3.6); P21 (3.6, 0, 1.2); P22 (1.2, 1.2, 4.8); P23 (2.4, 1.2, 4.8); P24 (4.8, 1.2, 1.2)
Struts: S1 P9-P21; S2 P1-P2; S3 P7-P22; S4 P20-P6; S5 P3-P15; S6 P18-P5; S7 P23-P6; S8 P3-P19; S9 P16-P13; S10 P14-P22; S11 P4-P10; S12 P9-P8; S13 P18-P16; S14 P24-P15; S15 P10-P12; S16 P7-P1; S17 P21-P2; S18 P24-P8; S19 P14-P19; S20 P12-P17; S21 P20-P11
Load axis: x. Marked strut: S4
