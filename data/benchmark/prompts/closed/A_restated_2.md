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

### Lattice R551 (drawn cell)
a = 560 um, r = 28 um
Points: P1 (0, 560, 560); P2 (560, 560, 560); P3 (0, 0, 0); P4 (560, 0, 0); P5 (0, 560, 0); P6 (560, 560, 0); P7 (0, 0, 560); P8 (560, 0, 560); P9 (280, 280, 280)
Struts: S1 P4-P9; S2 P9-P2; S3 P6-P9; S4 P9-P1; S5 P9-P8; S6 P9-P5; S7 P3-P9; S8 P9-P7
Marked node: P9. Load axis: y. Marked strut: S1. Directions: A [0 1 2], B [0 1 0], C [1 1 1], D [1 1 0]

### Lattice G955 (drawn cell)
a = 3.2 mm, r = 0.096 mm
Points: P1 (1.6, 0, 1.6); P2 (3.2, 3.2, 1.6); P3 (1.6, 1.6, 3.2); P4 (0, 1.6, 1.6); P5 (0, 1.6, 0); P6 (1.6, 3.2, 1.6); P7 (3.2, 1.6, 3.2); P8 (1.6, 1.6, 0); P9 (1.6, 3.2, 3.2); P10 (0, 1.6, 3.2); P11 (1.6, 0, 0); P12 (3.2, 1.6, 0); P13 (1.6, 0, 3.2); P14 (3.2, 0, 1.6); P15 (0, 0, 1.6); P16 (0, 3.2, 1.6); P17 (3.2, 1.6, 1.6); P18 (1.6, 3.2, 0)
Struts: S1 P6-P18; S2 P8-P5; S3 P1-P17; S4 P9-P2; S5 P4-P6; S6 P8-P12; S7 P7-P2; S8 P13-P14; S9 P1-P8; S10 P7-P13; S11 P18-P5; S12 P6-P3; S13 P8-P4; S14 P16-P10; S15 P18-P16; S16 P1-P13; S17 P4-P15; S18 P15-P5; S19 P9-P6; S20 P10-P9; S21 P17-P3; S22 P3-P7; S23 P11-P15; S24 P14-P12; S25 P2-P17; S26 P10-P3; S27 P14-P17; S28 P11-P12; S29 P11-P1; S30 P16-P4
Marked node: P18. Load axis: z. Marked strut: S16. Directions: A [1 -1 -1], B [0 1 1], C [1 1 -1], D [1 1 0]

### Lattice D503 (drawn cell)
a = 8.8 mm, r = 0.264 mm
Points: P1 (8.8, 6.6, 6.6); P2 (2.2, 8.8, 2.2); P3 (8.8, 2.2, 2.2); P4 (0, 2.2, 4.4); P5 (4.4, 8.8, 6.6); P6 (8.8, 2.2, 4.4); P7 (2.2, 0, 2.2); P8 (2.2, 4.4, 8.8); P9 (8.8, 4.4, 6.6); P10 (0, 6.6, 6.6); P11 (0, 4.4, 6.6); P12 (6.6, 0, 6.6); P13 (2.2, 6.6, 8.8); P14 (2.2, 0, 4.4); P15 (4.4, 0, 6.6); P16 (6.6, 2.2, 8.8); P17 (6.6, 8.8, 6.6); P18 (2.2, 4.4, 0); P19 (2.2, 8.8, 4.4); P20 (6.6, 2.2, 0); P21 (4.4, 2.2, 0); P22 (4.4, 2.2, 8.8); P23 (0, 2.2, 2.2); P24 (2.2, 6.6, 0)
Struts: S1 P6-P15; S2 P13-P16; S3 P7-P12; S4 P24-P20; S5 P1-P3; S6 P22-P9; S7 P18-P19; S8 P1-P16; S9 P18-P4; S10 P10-P23; S11 P17-P2; S12 P2-P10; S13 P6-P21; S14 P24-P23; S15 P14-P21; S16 P3-P12; S17 P7-P20; S18 P9-P5; S19 P19-P11; S20 P13-P17; S21 P5-P8
Marked node: P5. Load axis: z. Marked strut: S10. Directions: A [0 1 1], B [0 1 -1], C [1 -1 -1], D [1 1 -1]

### Lattice V535 (drawn cell)
a = 240 um, r = 9.6 um
Points: P1 (180, 0, 0); P2 (240, 180, 120); P3 (120, 60, 240); P4 (60, 120, 60); P5 (180, 240, 240); P6 (0, 180, 120); P7 (180, 0, 60); P8 (180, 120, 240); P9 (0, 60, 180); P10 (0, 120, 180); P11 (60, 180, 120); P12 (180, 240, 0); P13 (240, 0, 180); P14 (180, 0, 240); P15 (180, 120, 60); P16 (120, 120, 120); P17 (60, 240, 180); P18 (180, 120, 0); P19 (0, 0, 180); P20 (0, 240, 180); P21 (180, 240, 60); P22 (180, 180, 120); P23 (60, 0, 180); P24 (180, 180, 240); P25 (240, 120, 180); P26 (60, 180, 240); P27 (240, 60, 60); P28 (120, 60, 60); P29 (120, 60, 180); P30 (120, 60, 0); P31 (240, 240, 180); P32 (240, 60, 180); P33 (60, 120, 180); P34 (180, 180, 0); P35 (0, 60, 60); P36 (60, 180, 0)
Struts: S1 P15-P22; S2 P9-P10; S3 P3-P23; S4 P29-P4; S5 P27-P25; S6 P18-P4; S7 P15-P1; S8 P16-P15; S9 P27-P7; S10 P27-P34; S11 P29-P13; S12 P1-P28; S13 P33-P20; S14 P21-P36; S15 P34-P28; S16 P4-P11; S17 P23-P35; S18 P9-P16; S19 P32-P13; S20 P28-P4; S21 P31-P24; S22 P4-P20; S23 P4-P22; S24 P29-P23; S25 P8-P23; S26 P4-P23; S27 P35-P10; S28 P11-P9; S29 P11-P21; S30 P4-P21; S31 P16-P33; S32 P10-P4; S33 P20-P11; S34 P26-P17; S35 P26-P8; S36 P3-P13; S37 P9-P26; S38 P23-P28; S39 P16-P34; S40 P35-P36; S41 P28-P18; S42 P8-P24; S43 P4-P6; S44 P25-P21; S45 P11-P24; S46 P11-P16; S47 P32-P14; S48 P7-P23; S49 P21-P22; S50 P11-P17; S51 P5-P2; S52 P36-P18; S53 P22-P24; S54 P1-P4; S55 P15-P34; S56 P25-P32; S57 P30-P4; S58 P27-P16; S59 P26-P16; S60 P19-P9; S61 P17-P21; S62 P34-P12; S63 P29-P32; S64 P28-P16; S65 P16-P12; S66 P34-P18; S67 P29-P33; S68 P27-P15; S69 P11-P10; S70 P33-P26; S71 P16-P19; S72 P24-P5; S73 P32-P28; S74 P21-P2; S75 P33-P9; S76 P22-P5; S77 P28-P7
Marked node: P19. Load axis: x. Marked strut: S68. Directions: A [1 0 0], B [1 0 -1], C [1 1 -1], D [1 1 1]

### Lattice B893 (drawn cell)
a = 720 um, r = 43.2 um
Points: P1 (180, 0, 540); P2 (360, 540, 540); P3 (540, 180, 720); P4 (0, 0, 0); P5 (180, 720, 540); P6 (360, 180, 720); P7 (540, 540, 360); P8 (360, 180, 180); P9 (540, 360, 720); P10 (0, 360, 540); P11 (540, 360, 0); P12 (540, 540, 540); P13 (540, 180, 540); P14 (360, 540, 180); P15 (360, 180, 0); P16 (720, 720, 720); P17 (720, 0, 0); P18 (720, 720, 0); P19 (720, 0, 720); P20 (360, 180, 540); P21 (360, 540, 0); P22 (0, 720, 0); P23 (540, 180, 360); P24 (540, 540, 720); P25 (720, 360, 540); P26 (360, 540, 720); P27 (540, 540, 0); P28 (540, 180, 0)
Struts: S1 P21-P15; S2 P6-P26; S3 P13-P12; S4 P20-P8; S5 P2-P20; S6 P21-P11; S7 P1-P3; S8 P15-P8; S9 P17-P11; S10 P25-P13; S11 P9-P16; S12 P22-P14; S13 P27-P7; S14 P11-P15; S15 P8-P11; S16 P8-P4; S17 P24-P5; S18 P7-P25; S19 P5-P10; S20 P20-P6; S21 P9-P6; S22 P9-P19; S23 P2-P14; S24 P11-P14; S25 P25-P12; S26 P25-P23; S27 P28-P23; S28 P23-P7; S29 P7-P12; S30 P25-P24; S31 P1-P10; S32 P2-P9; S33 P26-P2; S34 P3-P25; S35 P9-P20; S36 P11-P18; S37 P12-P24; S38 P9-P26; S39 P21-P14; S40 P13-P3; S41 P13-P23
Marked node: P4. Load axis: z. Marked strut: S25. Directions: A [0 0 1], B [0 1 -1], C [1 -1 -1], D [1 1 0]
