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

### Lattice D539 (drawn cell)
a = 3.2 mm, r = 0.128 mm
Points: P1 (2.4, 1.6, 0.8); P2 (0.8, 3.2, 3.2); P3 (3.2, 2.4, 3.2); P4 (0, 2.4, 0); P5 (2.4, 0.8, 0); P6 (2.4, 0.8, 2.4); P7 (0.8, 1.6, 0.8); P8 (1.6, 0.8, 0.8); P9 (0.8, 0, 0); P10 (0.8, 0, 3.2); P11 (0.8, 3.2, 0); P12 (3.2, 2.4, 0); P13 (0, 2.4, 3.2); P14 (0.8, 2.4, 0); P15 (2.4, 0.8, 3.2); P16 (0.8, 2.4, 3.2); P17 (1.6, 2.4, 0.8)
Struts: S1 P5-P14; S2 P6-P17; S3 P7-P9; S4 P8-P1; S5 P15-P10; S6 P8-P7; S7 P14-P17; S8 P5-P9; S9 P14-P7; S10 P7-P4; S11 P1-P17; S12 P6-P15; S13 P3-P15; S14 P17-P7; S15 P12-P1; S16 P4-P8; S17 P17-P11; S18 P5-P17; S19 P17-P12; S20 P16-P6; S21 P11-P4; S22 P6-P5; S23 P5-P7; S24 P6-P7; S25 P1-P5; S26 P5-P12; S27 P15-P16; S28 P13-P2; S29 P8-P9; S30 P1-P11; S31 P8-P5
Load axis: z. Marked strut: S20

### Lattice B655 (drawn cell)
a = 6.4 mm, r = 0.192 mm
Points: P1 (0, 3.2, 6.4); P2 (3.2, 6.4, 0); P3 (6.4, 6.4, 3.2); P4 (6.4, 3.2, 3.2); P5 (6.4, 0, 3.2); P6 (6.4, 3.2, 6.4); P7 (3.2, 0, 3.2); P8 (0, 6.4, 3.2); P9 (3.2, 0, 6.4); P10 (0, 3.2, 3.2); P11 (3.2, 3.2, 0); P12 (3.2, 3.2, 6.4); P13 (6.4, 3.2, 0); P14 (3.2, 6.4, 3.2); P15 (3.2, 6.4, 6.4); P16 (3.2, 0, 0); P17 (0, 0, 3.2); P18 (0, 3.2, 0)
Struts: S1 P3-P15; S2 P12-P1; S3 P9-P7; S4 P16-P18; S5 P5-P4; S6 P16-P7; S7 P1-P17; S8 P17-P10; S9 P14-P15; S10 P16-P17; S11 P9-P1; S12 P9-P5; S13 P10-P11; S14 P13-P2; S15 P2-P8; S16 P4-P12; S17 P4-P14; S18 P18-P8; S19 P3-P4; S20 P13-P3; S21 P6-P5; S22 P14-P2; S23 P11-P14; S24 P7-P10; S25 P12-P7; S26 P12-P6; S27 P11-P13; S28 P18-P11; S29 P8-P10; S30 P6-P15
Load axis: x. Marked strut: S29

### Lattice W778 (drawn cell)
a = 4.8 mm, r = 0.144 mm
Points: P1 (0, 1.2, 1.2); P2 (1.2, 0, 3.6); P3 (3.6, 4.8, 1.2); P4 (3.6, 0, 2.4); P5 (4.8, 2.4, 3.6); P6 (0, 2.4, 3.6); P7 (0, 3.6, 3.6); P8 (3.6, 3.6, 0); P9 (1.2, 1.2, 0); P10 (2.4, 1.2, 0); P11 (3.6, 2.4, 4.8); P12 (0, 1.2, 2.4); P13 (4.8, 1.2, 2.4); P14 (3.6, 3.6, 4.8); P15 (4.8, 3.6, 3.6); P16 (3.6, 2.4, 0); P17 (2.4, 0, 3.6); P18 (3.6, 4.8, 2.4); P19 (1.2, 4.8, 3.6); P20 (2.4, 4.8, 3.6); P21 (3.6, 0, 1.2); P22 (1.2, 1.2, 4.8); P23 (2.4, 1.2, 4.8); P24 (4.8, 1.2, 1.2)
Struts: S1 P9-P21; S2 P1-P2; S3 P7-P22; S4 P20-P6; S5 P3-P15; S6 P18-P5; S7 P23-P6; S8 P3-P19; S9 P16-P13; S10 P14-P22; S11 P4-P10; S12 P9-P8; S13 P18-P16; S14 P24-P15; S15 P10-P12; S16 P7-P1; S17 P21-P2; S18 P24-P8; S19 P14-P19; S20 P12-P17; S21 P20-P11
Load axis: x. Marked strut: S4

### Lattice Q756 (drawn cell)
a = 320 um, r = 6.4 um
Points: P1 (240, 240, 160); P2 (160, 160, 320); P3 (320, 80, 160); P4 (80, 160, 80); P5 (0, 160, 80); P6 (160, 0, 0); P7 (160, 0, 320); P8 (320, 160, 160); P9 (80, 160, 0); P10 (80, 0, 80); P11 (80, 240, 80); P12 (160, 320, 160); P13 (320, 0, 160); P14 (160, 240, 240); P15 (320, 320, 160); P16 (160, 80, 320); P17 (160, 80, 0); P18 (0, 80, 160); P19 (0, 320, 160); P20 (0, 160, 160); P21 (160, 320, 320); P22 (320, 160, 80); P23 (160, 0, 160); P24 (240, 160, 240); P25 (80, 320, 80); P26 (160, 160, 160); P27 (160, 160, 0); P28 (80, 160, 320); P29 (160, 320, 0); P30 (0, 0, 160)
Struts: S1 P24-P8; S2 P29-P27; S3 P20-P19; S4 P20-P28; S5 P18-P14; S6 P22-P3; S7 P5-P18; S8 P16-P2; S9 P17-P9; S10 P26-P8; S11 P29-P4; S12 P18-P30; S13 P12-P27; S14 P11-P25; S15 P26-P18; S16 P26-P25; S17 P3-P8; S18 P10-P20; S19 P21-P2; S20 P26-P13; S21 P2-P28; S22 P11-P9; S23 P29-P12; S24 P1-P22; S25 P4-P11; S26 P24-P3; S27 P26-P2; S28 P13-P3; S29 P20-P18; S30 P3-P17; S31 P9-P29; S32 P15-P22; S33 P2-P14; S34 P22-P27; S35 P28-P16; S36 P26-P17; S37 P12-P24; S38 P24-P1; S39 P23-P30; S40 P8-P22; S41 P25-P12; S42 P28-P12; S43 P10-P27; S44 P6-P17; S45 P12-P20; S46 P27-P17; S47 P26-P10; S48 P1-P27; S49 P5-P19; S50 P7-P26; S51 P9-P27; S52 P8-P15; S53 P24-P2; S54 P24-P14; S55 P21-P28; S56 P20-P14; S57 P1-P8; S58 P14-P28; S59 P12-P26; S60 P5-P20; S61 P23-P10; S62 P4-P19; S63 P26-P11; S64 P1-P17; S65 P6-P23; S66 P16-P18; S67 P11-P5; S68 P16-P24; S69 P16-P7; S70 P19-P12; S71 P12-P22
Load axis: x. Marked strut: S15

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

### Lattice H957 (drawn cell)
a = 6.4 mm, r = 0.192 mm
Points: P1 (6.4, 1.6, 4.8); P2 (6.4, 6.4, 4.8); P3 (0, 1.6, 6.4); P4 (4.8, 6.4, 6.4); P5 (4.8, 0, 0); P6 (0, 6.4, 4.8); P7 (0, 1.6, 0); P8 (4.8, 3.2, 3.2); P9 (6.4, 0, 4.8); P10 (1.6, 6.4, 1.6); P11 (1.6, 4.8, 0); P12 (4.8, 1.6, 6.4); P13 (6.4, 1.6, 0); P14 (4.8, 1.6, 0); P15 (4.8, 6.4, 4.8); P16 (1.6, 0, 1.6); P17 (0, 4.8, 1.6); P18 (4.8, 0, 6.4); P19 (0, 0, 4.8); P20 (4.8, 6.4, 0); P21 (4.8, 0, 4.8); P22 (0, 1.6, 4.8); P23 (1.6, 4.8, 6.4); P24 (6.4, 4.8, 1.6); P25 (6.4, 1.6, 6.4); P26 (3.2, 1.6, 3.2); P27 (3.2, 3.2, 4.8)
Struts: S1 P24-P1; S2 P26-P5; S3 P2-P8; S4 P19-P3; S5 P2-P4; S6 P8-P27; S7 P12-P1; S8 P22-P23; S9 P22-P17; S10 P27-P6; S11 P26-P27; S12 P17-P11; S13 P8-P20; S14 P10-P11; S15 P23-P15; S16 P10-P15; S17 P5-P13; S18 P16-P14; S19 P8-P13; S20 P9-P18; S21 P25-P18; S22 P24-P14; S23 P11-P14; S24 P7-P26; S25 P15-P24; S26 P3-P27; S27 P23-P12; S28 P4-P27; S29 P21-P1; S30 P16-P21; S31 P26-P8; S32 P21-P12; S33 P17-P10; S34 P22-P16; S35 P19-P26; S36 P9-P25
Load axis: z. Marked strut: S24

### Lattice B331 (drawn cell)
a = 880 um, r = 44 um
Points: P1 (440, 0, 440); P2 (0, 0, 660); P3 (0, 440, 440); P4 (220, 880, 880); P5 (0, 660, 880); P6 (880, 880, 660); P7 (440, 440, 0); P8 (880, 440, 440); P9 (220, 880, 0); P10 (220, 0, 0); P11 (440, 440, 880); P12 (0, 660, 0); P13 (0, 880, 660); P14 (220, 0, 880); P15 (880, 660, 0); P16 (880, 660, 880); P17 (440, 880, 440); P18 (880, 0, 660)
Struts: S1 P18-P8; S2 P18-P1; S3 P17-P16; S4 P4-P13; S5 P17-P6; S6 P8-P15; S7 P11-P18; S8 P2-P11; S9 P10-P1; S10 P12-P9; S11 P2-P14; S12 P12-P3; S13 P3-P10; S14 P11-P14; S15 P7-P10; S16 P7-P15; S17 P17-P15; S18 P3-P2; S19 P16-P6; S20 P5-P4; S21 P3-P9; S22 P11-P16; S23 P13-P5; S24 P17-P9
Load axis: y. Marked strut: S13

### Lattice M836 (drawn cell)
a = 880 um, r = 26.4 um
Points: P1 (660, 220, 660); P2 (440, 880, 220); P3 (220, 880, 880); P4 (220, 220, 440); P5 (880, 880, 880); P6 (220, 880, 0); P7 (0, 0, 0); P8 (220, 440, 440); P9 (440, 0, 220); P10 (440, 0, 660); P11 (660, 440, 660); P12 (880, 0, 440); P13 (0, 880, 0); P14 (0, 0, 440); P15 (220, 0, 0); P16 (880, 880, 440); P17 (0, 0, 880); P18 (0, 880, 440); P19 (880, 0, 0); P20 (880, 880, 0); P21 (660, 220, 220); P22 (440, 880, 660); P23 (880, 0, 880); P24 (0, 880, 880); P25 (220, 220, 220); P26 (660, 440, 220); P27 (220, 0, 880); P28 (220, 220, 660)
Struts: S1 P15-P25; S2 P10-P17; S3 P6-P8; S4 P12-P21; S5 P10-P1; S6 P4-P14; S7 P5-P3; S8 P22-P2; S9 P21-P1; S10 P8-P26; S11 P20-P6; S12 P9-P12; S13 P15-P21; S14 P11-P12; S15 P9-P7; S16 P4-P11; S17 P6-P13; S18 P24-P22; S19 P3-P24; S20 P9-P4; S21 P10-P28; S22 P18-P24; S23 P8-P28; S24 P27-P10; S25 P10-P12; S26 P16-P20; S27 P19-P21; S28 P1-P12; S29 P28-P27; S30 P28-P14; S31 P26-P4; S32 P17-P14; S33 P2-P13; S34 P21-P25; S35 P8-P4; S36 P25-P9; S37 P2-P6; S38 P12-P19; S39 P8-P24; S40 P9-P15; S41 P25-P14; S42 P10-P4; S43 P6-P26; S44 P3-P11; S45 P3-P22; S46 P25-P8; S47 P27-P17; S48 P21-P9; S49 P1-P27; S50 P28-P17; S51 P9-P10; S52 P11-P1; S53 P13-P18; S54 P12-P26; S55 P13-P8; S56 P7-P25; S57 P8-P3; S58 P1-P23; S59 P5-P16; S60 P8-P11; S61 P28-P1; S62 P27-P23; S63 P12-P23; S64 P16-P22; S65 P7-P15; S66 P21-P26; S67 P2-P16; S68 P14-P8; S69 P11-P26; S70 P7-P14; S71 P19-P15
Load axis: z. Marked strut: S51

### Lattice W434 (drawn cell)
a = 7.2 mm, r = 0.432 mm
Points: P1 (0, 0, 0); P2 (7.2, 1.8, 5.4); P3 (3.6, 1.8, 1.8); P4 (1.8, 5.4, 0); P5 (1.8, 0, 3.6); P6 (0, 1.8, 5.4); P7 (0, 1.8, 1.8); P8 (0, 3.6, 5.4); P9 (7.2, 0, 0); P10 (0, 0, 7.2); P11 (1.8, 3.6, 1.8); P12 (7.2, 7.2, 0); P13 (7.2, 3.6, 1.8); P14 (7.2, 1.8, 1.8); P15 (0, 3.6, 1.8); P16 (5.4, 3.6, 1.8); P17 (5.4, 3.6, 5.4); P18 (7.2, 1.8, 3.6); P19 (1.8, 5.4, 7.2); P20 (7.2, 0, 7.2); P21 (1.8, 3.6, 5.4); P22 (0, 1.8, 3.6); P23 (7.2, 7.2, 7.2); P24 (1.8, 7.2, 3.6); P25 (1.8, 1.8, 5.4); P26 (1.8, 1.8, 1.8); P27 (7.2, 3.6, 5.4); P28 (3.6, 1.8, 5.4)
Struts: S1 P22-P8; S2 P4-P24; S3 P19-P24; S4 P21-P8; S5 P6-P25; S6 P17-P23; S7 P5-P7; S8 P3-P28; S9 P3-P14; S10 P5-P26; S11 P4-P7; S12 P22-P1; S13 P15-P8; S14 P16-P18; S15 P17-P27; S16 P13-P18; S17 P16-P13; S18 P7-P26; S19 P9-P18; S20 P19-P6; S21 P11-P15; S22 P17-P21; S23 P11-P16; S24 P18-P17; S25 P20-P18; S26 P18-P27; S27 P22-P15; S28 P21-P11; S29 P22-P10; S30 P5-P6; S31 P5-P3; S32 P2-P28; S33 P27-P13; S34 P12-P16; S35 P25-P5; S36 P22-P21; S37 P26-P25; S38 P11-P22; S39 P28-P5; S40 P25-P28; S41 P3-P26
Load axis: x. Marked strut: S32

### Lattice B692 (drawn cell)
a = 880 um, r = 26.4 um
Points: P1 (220, 220, 0); P2 (880, 660, 660); P3 (440, 440, 0); P4 (0, 880, 0); P5 (0, 220, 220); P6 (880, 0, 0); P7 (0, 0, 880); P8 (0, 660, 660); P9 (0, 440, 440); P10 (660, 660, 880); P11 (880, 220, 220); P12 (0, 0, 0); P13 (880, 440, 440); P14 (440, 440, 880); P15 (220, 880, 220); P16 (880, 0, 880); P17 (0, 880, 880); P18 (660, 880, 660); P19 (660, 0, 660); P20 (660, 660, 0); P21 (220, 220, 880); P22 (220, 0, 220); P23 (440, 880, 440); P24 (440, 0, 440); P25 (880, 880, 0); P26 (880, 880, 880)
Struts: S1 P19-P24; S2 P3-P6; S3 P14-P17; S4 P26-P10; S5 P24-P22; S6 P7-P24; S7 P25-P13; S8 P14-P10; S9 P12-P22; S10 P22-P3; S11 P20-P13; S12 P9-P4; S13 P12-P1; S14 P14-P21; S15 P15-P23; S16 P9-P5; S17 P24-P6; S18 P3-P4; S19 P23-P8; S20 P19-P16; S21 P10-P13; S22 P8-P9; S23 P16-P13; S24 P2-P23; S25 P1-P9; S26 P14-P16; S27 P14-P18; S28 P2-P26; S29 P21-P7; S30 P15-P4; S31 P24-P5; S32 P20-P3; S33 P23-P18; S34 P9-P21; S35 P2-P13; S36 P25-P20; S37 P3-P15; S38 P5-P12; S39 P11-P13; S40 P19-P14; S41 P7-P9; S42 P17-P23; S43 P25-P23; S44 P11-P24; S45 P26-P18; S46 P17-P8; S47 P11-P6; S48 P3-P1
Load axis: x. Marked strut: S44

### Lattice D891 (drawn cell)
a = 8.8 mm, r = 0.352 mm
Points: P1 (2.2, 8.8, 0); P2 (6.6, 2.2, 0); P3 (6.6, 0, 6.6); P4 (8.8, 8.8, 6.6); P5 (0, 0, 2.2); P6 (0, 6.6, 8.8); P7 (0, 0, 6.6); P8 (8.8, 2.2, 8.8); P9 (0, 8.8, 2.2); P10 (0, 2.2, 0); P11 (6.6, 4.4, 0); P12 (6.6, 8.8, 6.6); P13 (8.8, 6.6, 6.6); P14 (0, 6.6, 0); P15 (8.8, 6.6, 0); P16 (2.2, 8.8, 6.6); P17 (4.4, 6.6, 6.6); P18 (2.2, 0, 0); P19 (2.2, 8.8, 8.8); P20 (6.6, 8.8, 8.8); P21 (0, 6.6, 4.4); P22 (6.6, 4.4, 6.6); P23 (6.6, 0, 8.8); P24 (8.8, 6.6, 2.2); P25 (8.8, 0, 2.2); P26 (0, 6.6, 2.2); P27 (0, 6.6, 6.6); P28 (8.8, 2.2, 0); P29 (0, 8.8, 6.6); P30 (4.4, 0, 6.6); P31 (8.8, 0, 6.6); P32 (2.2, 0, 8.8); P33 (6.6, 4.4, 8.8); P34 (6.6, 6.6, 0); P35 (8.8, 6.6, 4.4); P36 (6.6, 8.8, 0); P37 (6.6, 6.6, 4.4); P38 (8.8, 8.8, 2.2); P39 (6.6, 2.2, 8.8); P40 (6.6, 6.6, 8.8); P41 (2.2, 0, 6.6); P42 (6.6, 0, 0); P43 (4.4, 8.8, 6.6); P44 (0, 2.2, 8.8); P45 (8.8, 6.6, 8.8)
Struts: S1 P39-P41; S2 P23-P39; S3 P19-P6; S4 P35-P11; S5 P32-P7; S6 P28-P25; S7 P35-P12; S8 P2-P25; S9 P33-P22; S10 P7-P41; S11 P19-P29; S12 P37-P13; S13 P30-P3; S14 P5-P10; S15 P43-P21; S16 P12-P13; S17 P44-P7; S18 P43-P12; S19 P17-P22; S20 P4-P20; S21 P26-P1; S22 P41-P44; S23 P41-P32; S24 P1-P14; S25 P40-P43; S26 P4-P45; S27 P35-P22; S28 P44-P32; S29 P25-P42; S30 P21-P27; S31 P5-P18; S32 P24-P36; S33 P39-P8; S34 P40-P12; S35 P33-P40; S36 P15-P38; S37 P43-P37; S38 P30-P33; S39 P14-P9; S40 P12-P17; S41 P6-P29; S42 P39-P31; S43 P31-P23; S44 P24-P15; S45 P12-P37; S46 P45-P20; S47 P16-P6; S48 P24-P2; S49 P33-P13; S50 P14-P26; S51 P37-P22; S52 P16-P19; S53 P17-P40; S54 P34-P11; S55 P15-P36; S56 P13-P40; S57 P16-P26; S58 P29-P16; S59 P36-P38; S60 P35-P37; S61 P43-P17; S62 P8-P23; S63 P35-P13; S64 P2-P42; S65 P17-P37; S66 P2-P28; S67 P8-P31; S68 P17-P33; S69 P26-P9; S70 P22-P40; S71 P13-P22; S72 P18-P10; S73 P9-P1; S74 P42-P28; S75 P24-P38
Load axis: x. Marked strut: S1

### Lattice F937 (drawn cell)
a = 5.6 mm, r = 0.224 mm
Points: P1 (5.6, 4.2, 4.2); P2 (0, 0, 1.4); P3 (4.2, 0, 2.8); P4 (5.6, 4.2, 2.8); P5 (0, 5.6, 1.4); P6 (4.2, 5.6, 2.8); P7 (4.2, 2.8, 0); P8 (0, 4.2, 2.8); P9 (0, 4.2, 4.2); P10 (0, 1.4, 1.4); P11 (4.2, 4.2, 5.6); P12 (2.8, 4.2, 5.6); P13 (4.2, 5.6, 4.2); P14 (4.2, 4.2, 0); P15 (1.4, 0, 1.4); P16 (5.6, 0, 1.4); P17 (4.2, 2.8, 5.6); P18 (5.6, 1.4, 1.4); P19 (1.4, 1.4, 5.6); P20 (2.8, 2.8, 1.4); P21 (4.2, 0, 4.2); P22 (1.4, 1.4, 0); P23 (1.4, 5.6, 1.4); P24 (2.8, 4.2, 0)
Struts: S1 P4-P17; S2 P23-P13; S3 P18-P21; S4 P9-P10; S5 P9-P23; S6 P20-P8; S7 P20-P2; S8 P9-P19; S9 P19-P21; S10 P6-P12; S11 P15-P21; S12 P14-P22; S13 P24-P5; S14 P3-P20; S15 P7-P16; S16 P11-P19; S17 P14-P18; S18 P8-P12; S19 P17-P3; S20 P1-P18; S21 P14-P23
Load axis: y. Marked strut: S6

### Lattice C396 (drawn cell)
a = 7.2 mm, r = 0.288 mm
Points: P1 (7.2, 5.4, 0); P2 (1.8, 1.8, 7.2); P3 (7.2, 5.4, 3.6); P4 (1.8, 0, 7.2); P5 (7.2, 3.6, 5.4); P6 (0, 5.4, 7.2); P7 (1.8, 1.8, 3.6); P8 (0, 5.4, 3.6); P9 (3.6, 7.2, 1.8); P10 (7.2, 5.4, 1.8); P11 (7.2, 1.8, 1.8); P12 (0, 5.4, 1.8); P13 (1.8, 1.8, 0); P14 (5.4, 1.8, 3.6); P15 (0, 3.6, 5.4); P16 (3.6, 5.4, 1.8); P17 (1.8, 7.2, 7.2); P18 (3.6, 0, 1.8); P19 (1.8, 3.6, 5.4); P20 (1.8, 7.2, 5.4); P21 (5.4, 3.6, 5.4); P22 (3.6, 3.6, 3.6); P23 (1.8, 7.2, 3.6); P24 (5.4, 7.2, 5.4); P25 (5.4, 5.4, 3.6); P26 (5.4, 5.4, 7.2); P27 (3.6, 1.8, 1.8); P28 (0, 5.4, 0); P29 (1.8, 0, 5.4); P30 (1.8, 0, 0); P31 (1.8, 7.2, 0); P32 (5.4, 0, 5.4); P33 (0, 1.8, 1.8); P34 (5.4, 5.4, 0); P35 (1.8, 0, 3.6); P36 (7.2, 5.4, 7.2)
Struts: S1 P27-P12; S2 P13-P27; S3 P2-P15; S4 P19-P2; S5 P27-P22; S6 P10-P25; S7 P23-P20; S8 P14-P27; S9 P28-P12; S10 P7-P33; S11 P22-P24; S12 P33-P29; S13 P6-P20; S14 P22-P7; S15 P32-P2; S16 P26-P24; S17 P2-P8; S18 P10-P3; S19 P24-P23; S20 P28-P9; S21 P1-P22; S22 P12-P8; S23 P30-P7; S24 P1-P10; S25 P30-P14; S26 P20-P17; S27 P14-P2; S28 P34-P23; S29 P11-P34; S30 P10-P22; S31 P11-P32; S32 P35-P29; S33 P10-P21; S34 P15-P17; S35 P34-P13; S36 P14-P5; S37 P29-P22; S38 P10-P24; S39 P21-P20; S40 P16-P25; S41 P14-P19; S42 P16-P14; S43 P16-P34; S44 P13-P33; S45 P8-P33; S46 P32-P35; S47 P25-P24; S48 P22-P21; S49 P35-P27; S50 P31-P12; S51 P11-P3; S52 P22-P25; S53 P27-P30; S54 P34-P9; S55 P12-P16; S56 P14-P18; S57 P3-P14; S58 P21-P3; S59 P20-P19; S60 P7-P19; S61 P36-P14; S62 P21-P26; S63 P14-P34; S64 P22-P4; S65 P35-P14; S66 P36-P21; S67 P17-P19; S68 P36-P25; S69 P29-P7; S70 P28-P16; S71 P27-P29; S72 P22-P33; S73 P27-P34; S74 P4-P29; S75 P2-P21; S76 P21-P14; S77 P2-P26
Load axis: y. Marked strut: S8

### Lattice H511 (drawn cell)
a = 6.4 mm, r = 0.192 mm
Points: P1 (0, 6.4, 3.2); P2 (3.2, 0, 0); P3 (0, 3.2, 3.2); P4 (3.2, 1.6, 0); P5 (3.2, 0, 4.8); P6 (6.4, 4.8, 3.2); P7 (1.6, 0, 3.2); P8 (0, 1.6, 3.2); P9 (3.2, 6.4, 0); P10 (1.6, 3.2, 6.4); P11 (6.4, 3.2, 4.8); P12 (6.4, 3.2, 0); P13 (0, 4.8, 3.2); P14 (6.4, 3.2, 3.2); P15 (3.2, 4.8, 6.4); P16 (1.6, 6.4, 3.2); P17 (3.2, 0, 1.6); P18 (3.2, 4.8, 0); P19 (0, 3.2, 4.8); P20 (3.2, 6.4, 3.2); P21 (6.4, 1.6, 3.2); P22 (4.8, 3.2, 6.4); P23 (6.4, 6.4, 3.2); P24 (4.8, 0, 3.2); P25 (3.2, 6.4, 4.8); P26 (0, 3.2, 1.6); P27 (1.6, 3.2, 0); P28 (0, 3.2, 6.4); P29 (4.8, 6.4, 3.2); P30 (6.4, 0, 3.2); P31 (3.2, 1.6, 6.4); P32 (3.2, 3.2, 0); P33 (3.2, 0, 6.4); P34 (3.2, 6.4, 6.4); P35 (3.2, 3.2, 6.4); P36 (6.4, 3.2, 1.6); P37 (4.8, 3.2, 0); P38 (3.2, 6.4, 1.6); P39 (6.4, 3.2, 6.4); P40 (0, 3.2, 0); P41 (0, 0, 3.2); P42 (3.2, 0, 3.2)
Struts: S1 P8-P27; S2 P8-P3; S3 P33-P31; S4 P42-P37; S5 P38-P14; S6 P27-P20; S7 P16-P40; S8 P42-P5; S9 P6-P32; S10 P39-P29; S11 P22-P35; S12 P17-P14; S13 P20-P10; S14 P3-P25; S15 P27-P38; S16 P20-P38; S17 P42-P17; S18 P5-P3; S19 P20-P25; S20 P7-P40; S21 P11-P33; S22 P3-P13; S23 P28-P19; S24 P16-P28; S25 P14-P21; S26 P34-P19; S27 P27-P42; S28 P38-P6; S29 P4-P41; S30 P8-P32; S31 P24-P30; S32 P10-P35; S33 P22-P6; S34 P16-P26; S35 P24-P11; S36 P39-P24; S37 P36-P18; S38 P29-P15; S39 P35-P8; S40 P35-P13; S41 P16-P1; S42 P18-P9; S43 P15-P1; S44 P14-P6; S45 P15-P23; S46 P4-P30; S47 P32-P21; S48 P19-P33; S49 P22-P20; S50 P23-P29; S51 P5-P22; S52 P41-P31; S53 P2-P36; S54 P12-P36; S55 P3-P38; S56 P8-P5; S57 P4-P2; S58 P7-P41; S59 P32-P37; S60 P23-P18; S61 P15-P34; S62 P36-P9; S63 P9-P26; S64 P24-P12; S65 P26-P40; S66 P5-P14; S67 P22-P42; S68 P19-P31; S69 P35-P6; S70 P11-P39; S71 P7-P4; S72 P27-P32
Load axis: z. Marked strut: S37
