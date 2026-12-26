# LatticeBench: questions about periodic strut lattices

Below you find descriptions of several lattices. Answer the same twelve questions about each one. The lattices are unrelated to each other.

## How a lattice is described

- The cell is a cube with edge a. It is repeated without gaps along x, y and z, so the lattice is infinite.
- All struts are straight, solid and round, have the same radius r and consist of the same elastic material.
- "drawn cell": the list shows everything that can be seen in one closed cell, including what lies on its faces, edges and corners. When the cell is repeated, points that coincide are one node, and struts that coincide are one strut.
- "offset list": the list gives every node and every strut of the repeating unit exactly once. The entry N1-N4(0,0,1) is a strut from node N1 of a cell to node N4 of the cell one step further along +z; (0,0,0) means the same cell.
- Coordinates, a and r of one lattice share one unit of length.
- Each description ends with the objects that the questions refer to: a marked node, a load axis, a marked strut and four directions A to D, given as vectors in the x, y, z frame.

## The questions (always about the infinite lattice)

1. NODES: the number of distinct nodes per cell.
2. STRUTS: the number of distinct struts per cell.
3. COORD: the number of struts that meet at the marked node.
4. DENSITY: the relative density in percent, to first order, that is, the summed volume of the distinct struts of a cell divided by the cell volume, ignoring overlap at the nodes.
5. NETWORKS: the number of separate networks. Two parts belong to one network if one can walk from one to the other along struts.
6. SYMMETRY: a cube has 48 symmetry operations (24 rotations, and 24 that include a reflection or an inversion). How many of them leave the infinite lattice unchanged if a translation may be added to each of them?
7. MAXWELL: the value of b - 3j + 3, with b distinct struts and j distinct nodes per cell.
8. MECHANISMS: treat every joint as a frictionless ball joint and every strut as inextensible, keep the cell vectors fixed, and let every cell move in the same way. How many independent infinitesimal mechanisms are there, not counting the three rigid translations of the whole lattice?
9. RIGID: the same ball joints, but now the cell may also change its size and shape. Does every uniform macroscopic strain (any combination of the six strain components) stretch or shorten at least one strut, whatever the nodes do? Answer "yes" or "no".
10. EXPONENT: now the joints are welded. The effective Young's modulus along the load axis (uniaxial stress, sides free to contract) scales as density^n when the density tends to zero. Is n equal to 1 or 2?
11. STIFFEST: welded joints, relative density 1 %. Which of the directions A, B, C, D has the largest effective Young's modulus? Answer "E" if the four moduli agree within 10 %.
12. REMOVAL: welded joints, relative density 1 %. The marked strut is removed together with all its periodic copies, and the other struts keep their radius. Which part of the original Young's modulus along the load axis is left? "A": more than 95 %. "B": 50 to 95 %. "C": 10 to 50 %. "D": less than 10 %.

## The answers

Write one line of JSON for each lattice and nothing else:

{"id": "K123", "ans": [NODES, STRUTS, COORD, DENSITY, NETWORKS, SYMMETRY, MAXWELL, MECHANISMS, "RIGID", EXPONENT, "STIFFEST", "REMOVAL"], "conf": [12 numbers]}

"conf" holds, for each answer, the probability in percent (0 to 100) that it is right. Answer every question of every lattice, also where you have to guess; show doubt in "conf", not by leaving a gap.

## The lattices

### Lattice G151 (drawn cell)
a = 720 um, r = 36 um
Points: P1 (0, 360, 180); P2 (720, 360, 540); P3 (360, 180, 0); P4 (0, 360, 540); P5 (360, 180, 720); P6 (360, 540, 0); P7 (180, 720, 360); P8 (540, 720, 360); P9 (720, 360, 180); P10 (360, 540, 720); P11 (540, 0, 360); P12 (180, 0, 360)
Struts: S1 P3-P1; S2 P9-P2; S3 P2-P8; S4 P8-P7; S5 P4-P1; S6 P6-P3; S7 P9-P11; S8 P6-P9; S9 P3-P12; S10 P7-P4; S11 P5-P11; S12 P1-P12; S13 P8-P10; S14 P10-P2; S15 P7-P6; S16 P5-P10; S17 P5-P4; S18 P12-P11
Marked node: P5. Load axis: x. Marked strut: S4. Directions: A [1 1 1], B [1 1 0], C [1 -1 -1], D [0 1 0]

### Lattice F749 (drawn cell)
a = 8.8 mm, r = 0.264 mm
Points: P1 (2.2, 0, 8.8); P2 (8.8, 6.6, 6.6); P3 (6.6, 8.8, 6.6); P4 (8.8, 0, 2.2); P5 (6.6, 0, 6.6); P6 (6.6, 6.6, 0); P7 (8.8, 2.2, 0); P8 (0, 6.6, 6.6); P9 (2.2, 0, 0); P10 (2.2, 2.2, 0); P11 (8.8, 2.2, 8.8); P12 (8.8, 8.8, 2.2); P13 (0, 2.2, 2.2); P14 (2.2, 0, 2.2); P15 (8.8, 2.2, 2.2); P16 (6.6, 6.6, 8.8); P17 (2.2, 8.8, 8.8); P18 (2.2, 4.4, 4.4); P19 (0, 8.8, 2.2); P20 (4.4, 4.4, 2.2); P21 (0, 2.2, 8.8); P22 (2.2, 8.8, 2.2); P23 (2.2, 8.8, 0); P24 (2.2, 2.2, 8.8); P25 (0, 0, 2.2); P26 (4.4, 2.2, 4.4); P27 (0, 2.2, 0)
Struts: S1 P17-P18; S2 P24-P5; S3 P6-P10; S4 P8-P22; S5 P3-P2; S6 P12-P20; S7 P18-P26; S8 P5-P14; S9 P2-P16; S10 P8-P13; S11 P26-P11; S12 P23-P19; S13 P14-P13; S14 P20-P18; S15 P16-P24; S16 P21-P18; S17 P5-P15; S18 P26-P4; S19 P26-P20; S20 P27-P25; S21 P18-P19; S22 P1-P21; S23 P14-P10; S24 P20-P7; S25 P15-P6; S26 P4-P7; S27 P23-P20; S28 P9-P27; S29 P22-P3; S30 P25-P9; S31 P8-P24; S32 P15-P2; S33 P1-P26; S34 P10-P13; S35 P6-P22; S36 P16-P3
Marked node: P16. Load axis: z. Marked strut: S21. Directions: A [1 -1 1], B [1 1 1], C [1 0 1], D [0 1 -1]

### Lattice V115 (drawn cell)
a = 720 um, r = 28.8 um
Points: P1 (720, 0, 0); P2 (360, 360, 0); P3 (0, 0, 0); P4 (0, 720, 0); P5 (720, 720, 0); P6 (720, 0, 720); P7 (0, 720, 720); P8 (0, 360, 360); P9 (360, 360, 720); P10 (0, 0, 720); P11 (720, 360, 360); P12 (720, 720, 720)
Struts: S1 P11-P1; S2 P11-P6; S3 P8-P3; S4 P9-P7; S5 P11-P12; S6 P2-P4; S7 P6-P9; S8 P2-P3; S9 P11-P5; S10 P7-P8; S11 P4-P8; S12 P9-P12; S13 P8-P10; S14 P2-P1; S15 P9-P10; S16 P5-P2
Marked node: P7. Load axis: x. Marked strut: S15. Directions: A [0 1 0], B [1 -1 -1], C [1 1 0], D [1 0 -1]

### Lattice B765 (drawn cell)
a = 960 um, r = 57.6 um
Points: P1 (480, 960, 480); P2 (0, 960, 960); P3 (480, 480, 960); P4 (960, 960, 0); P5 (480, 480, 0); P6 (480, 0, 480); P7 (960, 960, 960); P8 (960, 0, 960); P9 (0, 0, 0); P10 (0, 0, 960); P11 (0, 480, 480); P12 (960, 0, 0); P13 (0, 960, 0); P14 (960, 480, 480)
Struts: S1 P14-P12; S2 P3-P7; S3 P11-P5; S4 P5-P9; S5 P3-P10; S6 P1-P7; S7 P1-P4; S8 P9-P11; S9 P1-P13; S10 P2-P11; S11 P8-P14; S12 P11-P13; S13 P14-P3; S14 P14-P7; S15 P1-P3; S16 P2-P1; S17 P14-P6; S18 P1-P11; S19 P14-P4; S20 P9-P6; S21 P10-P11; S22 P5-P1; S23 P6-P10; S24 P14-P5; S25 P4-P5; S26 P11-P3; S27 P6-P8; S28 P6-P5; S29 P6-P3; S30 P6-P12
Marked node: P3. Load axis: z. Marked strut: S22. Directions: A [0 0 1], B [1 -1 0], C [1 1 0], D [1 -1 1]

### Lattice K627 (drawn cell)
a = 8.8 mm, r = 0.528 mm
Points: P1 (8.8, 8.8, 0); P2 (0, 0, 0); P3 (0, 0, 8.8); P4 (8.8, 0, 0); P5 (0, 8.8, 0); P6 (8.8, 8.8, 8.8); P7 (8.8, 0, 8.8); P8 (0, 8.8, 8.8)
Struts: S1 P4-P5; S2 P8-P2; S3 P6-P8; S4 P5-P1; S5 P6-P7; S6 P3-P2; S7 P8-P3; S8 P1-P8; S9 P3-P4; S10 P2-P5; S11 P1-P6; S12 P8-P5; S13 P2-P4; S14 P7-P3; S15 P7-P8; S16 P4-P6; S17 P4-P1; S18 P7-P4
Marked node: P4. Load axis: y. Marked strut: S5. Directions: A [1 -1 -1], B [0 0 1], C [0 1 1], D [1 1 1]

### Lattice F150 (drawn cell)
a = 9.6 mm, r = 0.384 mm
Points: P1 (2.4, 4.8, 7.2); P2 (0, 9.6, 7.2); P3 (0, 0, 7.2); P4 (4.8, 2.4, 0); P5 (9.6, 2.4, 7.2); P6 (0, 2.4, 0); P7 (0, 7.2, 0); P8 (2.4, 9.6, 9.6); P9 (2.4, 9.6, 2.4); P10 (2.4, 0, 7.2); P11 (2.4, 2.4, 4.8); P12 (2.4, 9.6, 7.2); P13 (7.2, 9.6, 9.6); P14 (4.8, 2.4, 7.2); P15 (7.2, 9.6, 0); P16 (9.6, 7.2, 9.6); P17 (0, 7.2, 9.6); P18 (0, 2.4, 9.6); P19 (7.2, 0, 9.6); P20 (7.2, 2.4, 0); P21 (9.6, 2.4, 9.6); P22 (9.6, 7.2, 7.2); P23 (9.6, 0, 7.2); P24 (2.4, 9.6, 0); P25 (0, 7.2, 7.2); P26 (2.4, 2.4, 0); P27 (9.6, 9.6, 7.2); P28 (9.6, 0, 2.4); P29 (2.4, 0, 4.8); P30 (2.4, 9.6, 4.8); P31 (9.6, 4.8, 7.2); P32 (0, 0, 2.4); P33 (2.4, 2.4, 9.6); P34 (4.8, 2.4, 9.6); P35 (7.2, 0, 0); P36 (9.6, 7.2, 0); P37 (0, 4.8, 7.2); P38 (0, 2.4, 7.2); P39 (7.2, 2.4, 9.6); P40 (9.6, 2.4, 0); P41 (2.4, 0, 9.6); P42 (2.4, 0, 0); P43 (9.6, 9.6, 2.4); P44 (0, 9.6, 2.4); P45 (2.4, 0, 2.4)
Struts: S1 P11-P37; S2 P14-P29; S3 P37-P38; S4 P39-P23; S5 P25-P2; S6 P45-P42; S7 P9-P24; S8 P38-P1; S9 P1-P34; S10 P33-P10; S11 P27-P13; S12 P44-P9; S13 P7-P9; S14 P4-P29; S15 P10-P29; S16 P14-P11; S17 P17-P8; S18 P3-P41; S19 P37-P30; S20 P6-P42; S21 P14-P10; S22 P33-P1; S23 P1-P37; S24 P32-P6; S25 P23-P21; S26 P13-P16; S27 P45-P6; S28 P38-P33; S29 P44-P7; S30 P10-P38; S31 P14-P34; S32 P16-P22; S33 P36-P43; S34 P37-P33; S35 P39-P19; S36 P45-P32; S37 P22-P13; S38 P15-P43; S39 P11-P38; S40 P34-P10; S41 P22-P39; S42 P36-P15; S43 P4-P26; S44 P10-P11; S45 P29-P38; S46 P2-P17; S47 P40-P28; S48 P9-P25; S49 P16-P27; S50 P14-P1; S51 P21-P19; S52 P45-P20; S53 P35-P20; S54 P31-P5; S55 P34-P33; S56 P32-P42; S57 P1-P11; S58 P22-P27; S59 P7-P24; S60 P23-P19; S61 P17-P25; S62 P20-P28; S63 P30-P12; S64 P39-P21; S65 P3-P18; S66 P2-P8; S67 P35-P40; S68 P40-P20; S69 P34-P31; S70 P25-P8; S71 P29-P11; S72 P41-P18; S73 P35-P28; S74 P33-P14; S75 P44-P24
Marked node: P9. Load axis: z. Marked strut: S10. Directions: A [1 1 -1], B [0 1 1], C [0 0 1], D [1 -1 -1]
