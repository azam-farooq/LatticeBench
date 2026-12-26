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

### Lattice J539 (drawn cell)
a = 240 um, r = 9.6 um
Points: P1 (0, 0, 0); P2 (240, 0, 240); P3 (240, 0, 0); P4 (240, 240, 0); P5 (0, 240, 240); P6 (240, 240, 240); P7 (0, 240, 0); P8 (120, 120, 120); P9 (0, 0, 240)
Struts: S1 P8-P6; S2 P7-P8; S3 P2-P9; S4 P5-P7; S5 P7-P4; S6 P2-P8; S7 P8-P1; S8 P8-P5; S9 P8-P3; S10 P3-P2; S11 P6-P4; S12 P5-P6; S13 P3-P1; S14 P8-P9; S15 P9-P1; S16 P8-P4
Marked node: P8. Load axis: z. Marked strut: S4. Directions: A [1 0 1], B [1 1 1], C [0 0 1], D [0 1 0]

### Lattice Q876 (drawn cell)
a = 240 um, r = 4.8 um
Points: P1 (120, 240, 240); P2 (120, 240, 120); P3 (240, 120, 0); P4 (240, 120, 120); P5 (0, 120, 240); P6 (120, 0, 120); P7 (120, 180, 60); P8 (60, 180, 120); P9 (120, 0, 0); P10 (120, 60, 180); P11 (120, 120, 240); P12 (240, 240, 120); P13 (240, 120, 240); P14 (60, 120, 60); P15 (120, 0, 240); P16 (240, 0, 120); P17 (120, 240, 0); P18 (0, 240, 120); P19 (0, 120, 0); P20 (180, 60, 120); P21 (180, 120, 180); P22 (120, 120, 0); P23 (0, 120, 120); P24 (0, 0, 120)
Struts: S1 P20-P10; S2 P10-P21; S3 P8-P2; S4 P22-P7; S5 P1-P11; S6 P24-P6; S7 P21-P4; S8 P11-P8; S9 P7-P17; S10 P13-P21; S11 P14-P19; S12 P7-P4; S13 P11-P10; S14 P4-P3; S15 P13-P4; S16 P15-P11; S17 P5-P23; S18 P16-P6; S19 P2-P21; S20 P22-P9; S21 P8-P14; S22 P10-P15; S23 P10-P23; S24 P19-P23; S25 P7-P14; S26 P14-P6; S27 P20-P6; S28 P20-P21; S29 P8-P7; S30 P20-P22; S31 P17-P22; S32 P16-P20; S33 P8-P18; S34 P18-P2; S35 P12-P2; S36 P23-P14
Marked node: P13. Load axis: x. Marked strut: S9. Directions: A [1 1 -1], B [0 1 -1], C [0 0 1], D [1 -1 1]

### Lattice J910 (drawn cell)
a = 640 um, r = 32 um
Points: P1 (640, 640, 0); P2 (640, 0, 0); P3 (640, 0, 640); P4 (0, 0, 0); P5 (320, 320, 640); P6 (0, 0, 640); P7 (320, 0, 320); P8 (320, 320, 0); P9 (0, 640, 0); P10 (320, 640, 320); P11 (0, 320, 320); P12 (0, 640, 640); P13 (640, 640, 640); P14 (640, 320, 320)
Struts: S1 P11-P10; S2 P10-P13; S3 P8-P10; S4 P12-P10; S5 P10-P5; S6 P9-P11; S7 P5-P11; S8 P12-P11; S9 P7-P4; S10 P8-P7; S11 P9-P8; S12 P1-P8; S13 P5-P7; S14 P14-P2; S15 P6-P5; S16 P8-P11; S17 P3-P14; S18 P7-P2; S19 P8-P2; S20 P4-P8; S21 P9-P10; S22 P14-P10; S23 P5-P13; S24 P1-P10; S25 P11-P6; S26 P3-P7; S27 P12-P5; S28 P8-P14; S29 P11-P7; S30 P14-P13; S31 P1-P14; S32 P5-P3; S33 P7-P14; S34 P6-P7; S35 P14-P5; S36 P11-P4
Marked node: P10. Load axis: y. Marked strut: S27. Directions: A [2 0 -1], B [1 -2 0], C [1 0 2], D [1 2 0]

### Lattice K853 (drawn cell)
a = 8.8 mm, r = 0.264 mm
Points: P1 (8.8, 0, 8.8); P2 (0, 0, 0); P3 (8.8, 4.4, 4.4); P4 (0, 0, 8.8); P5 (2.2, 2.2, 8.8); P6 (6.6, 6.6, 0); P7 (4.4, 4.4, 0); P8 (8.8, 8.8, 0); P9 (0, 4.4, 4.4); P10 (4.4, 4.4, 8.8); P11 (2.2, 2.2, 0); P12 (0, 8.8, 0); P13 (8.8, 0, 0); P14 (2.2, 8.8, 2.2); P15 (0, 6.6, 6.6); P16 (4.4, 0, 4.4); P17 (0, 2.2, 2.2); P18 (8.8, 2.2, 2.2); P19 (8.8, 8.8, 8.8); P20 (0, 8.8, 8.8); P21 (4.4, 8.8, 4.4); P22 (8.8, 6.6, 6.6); P23 (6.6, 6.6, 8.8); P24 (2.2, 0, 2.2); P25 (6.6, 0, 6.6); P26 (6.6, 8.8, 6.6)
Struts: S1 P16-P11; S2 P7-P18; S3 P7-P6; S4 P1-P3; S5 P15-P9; S6 P4-P5; S7 P9-P14; S8 P9-P24; S9 P14-P12; S10 P3-P26; S11 P19-P23; S12 P10-P22; S13 P21-P14; S14 P21-P8; S15 P9-P12; S16 P21-P20; S17 P17-P9; S18 P6-P21; S19 P13-P16; S20 P11-P7; S21 P15-P10; S22 P25-P16; S23 P17-P7; S24 P15-P20; S25 P8-P6; S26 P25-P1; S27 P7-P13; S28 P26-P19; S29 P23-P10; S30 P26-P21; S31 P9-P4; S32 P5-P16; S33 P22-P3; S34 P25-P3; S35 P7-P12; S36 P4-P16; S37 P10-P20; S38 P5-P10; S39 P24-P2; S40 P13-P18; S41 P22-P19; S42 P21-P23; S43 P2-P17; S44 P1-P10; S45 P8-P3; S46 P18-P3; S47 P16-P24; S48 P2-P11
Marked node: P26. Load axis: y. Marked strut: S25. Directions: A [1 -1 -1], B [0 1 -1], C [1 0 0], D [0 1 1]

### Lattice Q398 (drawn cell)
a = 3.2 mm, r = 0.064 mm
Points: P1 (1.6, 0.8, 0); P2 (0, 0.8, 0.8); P3 (1.6, 1.6, 3.2); P4 (0, 1.6, 3.2); P5 (1.6, 0.8, 0.8); P6 (1.6, 3.2, 0.8); P7 (1.6, 1.6, 1.6); P8 (0, 1.6, 0); P9 (3.2, 0, 1.6); P10 (2.4, 1.6, 3.2); P11 (1.6, 3.2, 1.6); P12 (1.6, 0, 1.6); P13 (0.8, 2.4, 1.6); P14 (2.4, 1.6, 0); P15 (0, 0, 1.6); P16 (1.6, 2.4, 2.4); P17 (0.8, 1.6, 2.4); P18 (3.2, 0.8, 0.8); P19 (3.2, 3.2, 1.6); P20 (3.2, 1.6, 0); P21 (1.6, 1.6, 0); P22 (1.6, 0, 0.8); P23 (1.6, 0.8, 3.2); P24 (0.8, 0.8, 0.8); P25 (3.2, 1.6, 1.6); P26 (3.2, 1.6, 3.2); P27 (0, 1.6, 1.6); P28 (0, 3.2, 1.6); P29 (2.4, 3.2, 1.6); P30 (2.4, 0, 1.6)
Struts: S1 P27-P8; S2 P24-P22; S3 P16-P27; S4 P5-P8; S5 P2-P27; S6 P11-P16; S7 P7-P18; S8 P18-P25; S9 P23-P10; S10 P11-P6; S11 P23-P3; S12 P12-P18; S13 P15-P5; S14 P2-P24; S15 P20-P14; S16 P27-P7; S17 P9-P25; S18 P16-P13; S19 P3-P16; S20 P30-P17; S21 P4-P23; S22 P29-P11; S23 P3-P10; S24 P21-P14; S25 P6-P29; S26 P14-P29; S27 P6-P27; S28 P19-P29; S29 P14-P1; S30 P3-P7; S31 P7-P2; S32 P12-P27; S33 P16-P10; S34 P7-P19; S35 P17-P3; S36 P12-P30; S37 P27-P21; S38 P27-P23; S39 P5-P24; S40 P15-P27; S41 P20-P25; S42 P21-P8; S43 P13-P6; S44 P13-P14; S45 P12-P22; S46 P21-P18; S47 P15-P12; S48 P23-P12; S49 P21-P13; S50 P23-P17; S51 P26-P7; S52 P7-P24; S53 P16-P29; S54 P28-P11; S55 P30-P10; S56 P8-P1; S57 P21-P6; S58 P16-P17; S59 P13-P11; S60 P22-P30; S61 P7-P30; S62 P15-P22; S63 P7-P11; S64 P4-P3; S65 P10-P26; S66 P14-P7; S67 P28-P6; S68 P12-P17; S69 P21-P1; S70 P9-P30; S71 P1-P24
Marked node: P10. Load axis: z. Marked strut: S51. Directions: A [1 -1 -1], B [1 1 1], C [1 0 0], D [0 0 1]
