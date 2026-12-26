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

### Lattice F489 (drawn cell)
a = 240 um, r = 12 um
Points: P1 (240, 0, 240); P2 (0, 240, 0); P3 (0, 0, 240); P4 (240, 240, 240); P5 (240, 0, 0); P6 (0, 0, 0); P7 (240, 240, 0); P8 (0, 240, 240)
Struts: S1 P4-P1; S2 P7-P5; S3 P5-P1; S4 P4-P8; S5 P2-P6; S6 P7-P2; S7 P2-P8; S8 P7-P4; S9 P5-P6; S10 P3-P6; S11 P1-P3; S12 P3-P8
Marked node: P8. Load axis: z. Marked strut: S3. Directions: A [0 0 1], B [1 0 -1], C [1 0 2], D [1 1 1]

### Lattice R551 (drawn cell)
a = 560 um, r = 28 um
Points: P1 (0, 560, 560); P2 (560, 560, 560); P3 (0, 0, 0); P4 (560, 0, 0); P5 (0, 560, 0); P6 (560, 560, 0); P7 (0, 0, 560); P8 (560, 0, 560); P9 (280, 280, 280)
Struts: S1 P4-P9; S2 P9-P2; S3 P6-P9; S4 P9-P1; S5 P9-P8; S6 P9-P5; S7 P3-P9; S8 P9-P7
Marked node: P9. Load axis: y. Marked strut: S1. Directions: A [0 1 2], B [0 1 0], C [1 1 1], D [1 1 0]

### Lattice M139 (drawn cell)
a = 4.8 mm, r = 0.096 mm
Points: P1 (4.8, 0, 4.8); P2 (4.8, 4.8, 0); P3 (0, 0, 4.8); P4 (2.4, 4.8, 2.4); P5 (2.4, 2.4, 4.8); P6 (4.8, 4.8, 4.8); P7 (4.8, 2.4, 2.4); P8 (0, 4.8, 4.8); P9 (2.4, 2.4, 0); P10 (0, 2.4, 2.4); P11 (0, 0, 0); P12 (2.4, 0, 2.4); P13 (4.8, 0, 0); P14 (0, 4.8, 0)
Struts: S1 P5-P6; S2 P9-P13; S3 P7-P13; S4 P12-P3; S5 P2-P7; S6 P9-P11; S7 P6-P4; S8 P4-P14; S9 P10-P3; S10 P3-P5; S11 P2-P4; S12 P1-P12; S13 P10-P14; S14 P8-P5; S15 P10-P11; S16 P1-P5; S17 P8-P10; S18 P4-P8; S19 P7-P1; S20 P11-P12; S21 P12-P13; S22 P7-P6; S23 P9-P2; S24 P14-P9
Marked node: P14. Load axis: x. Marked strut: S11. Directions: A [0 1 -1], B [1 1 1], C [2 0 -1], D [0 1 0]

### Lattice J910 (drawn cell)
a = 640 um, r = 32 um
Points: P1 (640, 640, 0); P2 (640, 0, 0); P3 (640, 0, 640); P4 (0, 0, 0); P5 (320, 320, 640); P6 (0, 0, 640); P7 (320, 0, 320); P8 (320, 320, 0); P9 (0, 640, 0); P10 (320, 640, 320); P11 (0, 320, 320); P12 (0, 640, 640); P13 (640, 640, 640); P14 (640, 320, 320)
Struts: S1 P11-P10; S2 P10-P13; S3 P8-P10; S4 P12-P10; S5 P10-P5; S6 P9-P11; S7 P5-P11; S8 P12-P11; S9 P7-P4; S10 P8-P7; S11 P9-P8; S12 P1-P8; S13 P5-P7; S14 P14-P2; S15 P6-P5; S16 P8-P11; S17 P3-P14; S18 P7-P2; S19 P8-P2; S20 P4-P8; S21 P9-P10; S22 P14-P10; S23 P5-P13; S24 P1-P10; S25 P11-P6; S26 P3-P7; S27 P12-P5; S28 P8-P14; S29 P11-P7; S30 P14-P13; S31 P1-P14; S32 P5-P3; S33 P7-P14; S34 P6-P7; S35 P14-P5; S36 P11-P4
Marked node: P10. Load axis: y. Marked strut: S27. Directions: A [2 0 -1], B [1 -2 0], C [1 0 2], D [1 2 0]

### Lattice Q358 (drawn cell)
a = 8.8 mm, r = 0.528 mm
Points: P1 (6.6, 0, 4.4); P2 (4.4, 2.2, 8.8); P3 (4.4, 0, 6.6); P4 (0, 6.6, 4.4); P5 (8.8, 4.4, 6.6); P6 (4.4, 6.6, 0); P7 (0, 2.2, 4.4); P8 (0, 4.4, 2.2); P9 (2.2, 8.8, 4.4); P10 (2.2, 4.4, 0); P11 (8.8, 2.2, 4.4); P12 (4.4, 8.8, 2.2); P13 (6.6, 4.4, 8.8); P14 (4.4, 2.2, 0); P15 (4.4, 0, 2.2); P16 (4.4, 6.6, 8.8); P17 (8.8, 4.4, 2.2); P18 (2.2, 4.4, 8.8); P19 (0, 4.4, 6.6); P20 (6.6, 8.8, 4.4); P21 (6.6, 4.4, 0); P22 (8.8, 6.6, 4.4); P23 (4.4, 8.8, 6.6); P24 (2.2, 0, 4.4)
Struts: S1 P23-P9; S2 P17-P22; S3 P24-P3; S4 P19-P7; S5 P4-P19; S6 P5-P13; S7 P8-P10; S8 P14-P15; S9 P16-P18; S10 P22-P20; S11 P8-P4; S12 P9-P12; S13 P7-P24; S14 P3-P1; S15 P23-P20; S16 P13-P2; S17 P5-P11; S18 P15-P1; S19 P12-P6; S20 P2-P3; S21 P16-P13; S22 P15-P24; S23 P2-P18; S24 P23-P16; S25 P21-P14; S26 P10-P6; S27 P17-P11; S28 P9-P4; S29 P6-P21; S30 P17-P21; S31 P5-P22; S32 P19-P18; S33 P7-P8; S34 P20-P12; S35 P10-P14; S36 P11-P1
Marked node: P2. Load axis: x. Marked strut: S5. Directions: A [0 0 1], B [2 0 1], C [1 1 1], D [0 1 1]

### Lattice K778 (drawn cell)
a = 240 um, r = 14.4 um
Points: P1 (0, 240, 0); P2 (0, 0, 240); P3 (120, 120, 0); P4 (60, 60, 180); P5 (240, 120, 120); P6 (120, 120, 240); P7 (180, 180, 180); P8 (60, 180, 60); P9 (240, 240, 240); P10 (240, 0, 0); P11 (120, 0, 120); P12 (120, 240, 120); P13 (180, 60, 60); P14 (0, 120, 120)
Struts: S1 P12-P8; S2 P7-P12; S3 P5-P13; S4 P4-P11; S5 P13-P3; S6 P4-P14; S7 P4-P2; S8 P7-P5; S9 P7-P9; S10 P10-P13; S11 P6-P4; S12 P13-P11; S13 P8-P3; S14 P14-P8; S15 P7-P6; S16 P1-P8
Marked node: P4. Load axis: z. Marked strut: S4. Directions: A [1 1 0], B [1 -1 0], C [0 1 -1], D [0 1 1]

### Lattice K627 (drawn cell)
a = 8.8 mm, r = 0.528 mm
Points: P1 (8.8, 8.8, 0); P2 (0, 0, 0); P3 (0, 0, 8.8); P4 (8.8, 0, 0); P5 (0, 8.8, 0); P6 (8.8, 8.8, 8.8); P7 (8.8, 0, 8.8); P8 (0, 8.8, 8.8)
Struts: S1 P4-P5; S2 P8-P2; S3 P6-P8; S4 P5-P1; S5 P6-P7; S6 P3-P2; S7 P8-P3; S8 P1-P8; S9 P3-P4; S10 P2-P5; S11 P1-P6; S12 P8-P5; S13 P2-P4; S14 P7-P3; S15 P7-P8; S16 P4-P6; S17 P4-P1; S18 P7-P4
Marked node: P4. Load axis: y. Marked strut: S5. Directions: A [1 -1 -1], B [0 0 1], C [0 1 1], D [1 1 1]

### Lattice J539 (drawn cell)
a = 240 um, r = 9.6 um
Points: P1 (0, 0, 0); P2 (240, 0, 240); P3 (240, 0, 0); P4 (240, 240, 0); P5 (0, 240, 240); P6 (240, 240, 240); P7 (0, 240, 0); P8 (120, 120, 120); P9 (0, 0, 240)
Struts: S1 P8-P6; S2 P7-P8; S3 P2-P9; S4 P5-P7; S5 P7-P4; S6 P2-P8; S7 P8-P1; S8 P8-P5; S9 P8-P3; S10 P3-P2; S11 P6-P4; S12 P5-P6; S13 P3-P1; S14 P8-P9; S15 P9-P1; S16 P8-P4
Marked node: P8. Load axis: z. Marked strut: S4. Directions: A [1 0 1], B [1 1 1], C [0 0 1], D [0 1 0]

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

### Lattice H700 (drawn cell)
a = 2.4 mm, r = 0.12 mm
Points: P1 (1.8, 0, 1.2); P2 (2.4, 1.8, 1.2); P3 (1.2, 2.4, 1.8); P4 (2.4, 0.6, 1.2); P5 (2.4, 1.2, 1.8); P6 (0, 1.8, 1.2); P7 (1.8, 1.2, 0); P8 (2.4, 1.2, 0.6); P9 (1.2, 0, 0.6); P10 (1.2, 0.6, 0); P11 (0.6, 1.2, 2.4); P12 (0.6, 1.2, 0); P13 (0.6, 2.4, 1.2); P14 (1.2, 0, 1.8); P15 (0, 0.6, 1.2); P16 (1.2, 0.6, 2.4); P17 (0.6, 0, 1.2); P18 (1.8, 2.4, 1.2); P19 (0, 1.2, 0.6); P20 (0, 1.2, 1.8); P21 (1.2, 1.8, 0); P22 (1.2, 1.8, 2.4); P23 (1.2, 2.4, 0.6); P24 (1.8, 1.2, 2.4)
Struts: S1 P2-P8; S2 P1-P4; S3 P9-P17; S4 P7-P21; S5 P18-P23; S6 P21-P12; S7 P12-P7; S8 P3-P13; S9 P15-P17; S10 P1-P9; S11 P22-P24; S12 P19-P15; S13 P24-P11; S14 P8-P4; S15 P7-P8; S16 P6-P13; S17 P10-P9; S18 P22-P11; S19 P20-P11; S20 P18-P2; S21 P11-P16; S22 P5-P8; S23 P5-P4; S24 P24-P5; S25 P17-P14; S26 P20-P15; S27 P10-P7; S28 P23-P21; S29 P12-P10; S30 P22-P3; S31 P14-P1; S32 P18-P3; S33 P6-P19; S34 P19-P20; S35 P6-P20; S36 P23-P13; S37 P12-P19; S38 P14-P16; S39 P5-P2; S40 P16-P24
Marked node: P10. Load axis: y. Marked strut: S28. Directions: A [0 1 0], B [1 0 1], C [1 -1 1], D [0 1 1]

### Lattice M703 (drawn cell)
a = 2.4 mm, r = 0.144 mm
Points: P1 (1.2, 0, 1.2); P2 (0, 0, 0); P3 (0, 2.4, 0); P4 (2.4, 0, 0); P5 (1.8, 0.6, 1.8); P6 (2.4, 0, 2.4); P7 (1.8, 1.8, 0.6); P8 (0.6, 0.6, 0.6); P9 (0, 2.4, 2.4); P10 (2.4, 1.2, 1.2); P11 (0, 1.2, 1.2); P12 (0.6, 1.8, 1.8); P13 (2.4, 2.4, 2.4); P14 (1.2, 1.2, 2.4); P15 (2.4, 2.4, 0); P16 (1.2, 2.4, 1.2); P17 (0, 0, 2.4); P18 (1.2, 1.2, 0)
Struts: S1 P11-P2; S2 P14-P5; S3 P1-P8; S4 P10-P4; S5 P5-P10; S6 P6-P5; S7 P7-P16; S8 P18-P8; S9 P11-P12; S10 P15-P7; S11 P14-P17; S12 P6-P10; S13 P9-P14; S14 P17-P11; S15 P18-P2; S16 P3-P18; S17 P9-P11; S18 P9-P12; S19 P10-P7; S20 P15-P10; S21 P16-P12; S22 P8-P2; S23 P18-P15; S24 P7-P18; S25 P13-P14; S26 P14-P6; S27 P1-P5; S28 P11-P8; S29 P10-P13; S30 P18-P4; S31 P3-P11; S32 P14-P12
Marked node: P14. Load axis: z. Marked strut: S2. Directions: A [0 1 1], B [1 1 0], C [1 -1 0], D [0 1 -1]

### Lattice G955 (drawn cell)
a = 3.2 mm, r = 0.096 mm
Points: P1 (1.6, 0, 1.6); P2 (3.2, 3.2, 1.6); P3 (1.6, 1.6, 3.2); P4 (0, 1.6, 1.6); P5 (0, 1.6, 0); P6 (1.6, 3.2, 1.6); P7 (3.2, 1.6, 3.2); P8 (1.6, 1.6, 0); P9 (1.6, 3.2, 3.2); P10 (0, 1.6, 3.2); P11 (1.6, 0, 0); P12 (3.2, 1.6, 0); P13 (1.6, 0, 3.2); P14 (3.2, 0, 1.6); P15 (0, 0, 1.6); P16 (0, 3.2, 1.6); P17 (3.2, 1.6, 1.6); P18 (1.6, 3.2, 0)
Struts: S1 P6-P18; S2 P8-P5; S3 P1-P17; S4 P9-P2; S5 P4-P6; S6 P8-P12; S7 P7-P2; S8 P13-P14; S9 P1-P8; S10 P7-P13; S11 P18-P5; S12 P6-P3; S13 P8-P4; S14 P16-P10; S15 P18-P16; S16 P1-P13; S17 P4-P15; S18 P15-P5; S19 P9-P6; S20 P10-P9; S21 P17-P3; S22 P3-P7; S23 P11-P15; S24 P14-P12; S25 P2-P17; S26 P10-P3; S27 P14-P17; S28 P11-P12; S29 P11-P1; S30 P16-P4
Marked node: P18. Load axis: z. Marked strut: S16. Directions: A [1 -1 -1], B [0 1 1], C [1 1 -1], D [1 1 0]

### Lattice V940 (drawn cell)
a = 480 um, r = 24 um
Points: P1 (360, 480, 0); P2 (480, 480, 360); P3 (0, 480, 360); P4 (240, 240, 480); P5 (360, 0, 480); P6 (0, 0, 360); P7 (240, 0, 240); P8 (0, 360, 0); P9 (480, 0, 360); P10 (360, 480, 480); P11 (480, 360, 0); P12 (0, 240, 240); P13 (360, 0, 0); P14 (0, 360, 480); P15 (240, 240, 0); P16 (240, 480, 240); P17 (480, 240, 240); P18 (480, 360, 480)
Struts: S1 P13-P15; S2 P11-P17; S3 P17-P13; S4 P9-P4; S5 P3-P16; S6 P5-P4; S7 P18-P2; S8 P16-P14; S9 P9-P17; S10 P8-P16; S11 P13-P7; S12 P9-P5; S13 P6-P4; S14 P11-P1; S15 P12-P6; S16 P15-P8; S17 P8-P12; S18 P4-P14; S19 P17-P1; S20 P1-P16; S21 P10-P2; S22 P7-P6; S23 P18-P10; S24 P14-P3
Marked node: P4. Load axis: y. Marked strut: S1. Directions: A [1 0 1], B [1 0 -1], C [1 0 0], D [1 1 1]

### Lattice G151 (drawn cell)
a = 720 um, r = 36 um
Points: P1 (0, 360, 180); P2 (720, 360, 540); P3 (360, 180, 0); P4 (0, 360, 540); P5 (360, 180, 720); P6 (360, 540, 0); P7 (180, 720, 360); P8 (540, 720, 360); P9 (720, 360, 180); P10 (360, 540, 720); P11 (540, 0, 360); P12 (180, 0, 360)
Struts: S1 P3-P1; S2 P9-P2; S3 P2-P8; S4 P8-P7; S5 P4-P1; S6 P6-P3; S7 P9-P11; S8 P6-P9; S9 P3-P12; S10 P7-P4; S11 P5-P11; S12 P1-P12; S13 P8-P10; S14 P10-P2; S15 P7-P6; S16 P5-P10; S17 P5-P4; S18 P12-P11
Marked node: P5. Load axis: x. Marked strut: S4. Directions: A [1 1 1], B [1 1 0], C [1 -1 -1], D [0 1 0]

### Lattice D503 (drawn cell)
a = 8.8 mm, r = 0.264 mm
Points: P1 (8.8, 6.6, 6.6); P2 (2.2, 8.8, 2.2); P3 (8.8, 2.2, 2.2); P4 (0, 2.2, 4.4); P5 (4.4, 8.8, 6.6); P6 (8.8, 2.2, 4.4); P7 (2.2, 0, 2.2); P8 (2.2, 4.4, 8.8); P9 (8.8, 4.4, 6.6); P10 (0, 6.6, 6.6); P11 (0, 4.4, 6.6); P12 (6.6, 0, 6.6); P13 (2.2, 6.6, 8.8); P14 (2.2, 0, 4.4); P15 (4.4, 0, 6.6); P16 (6.6, 2.2, 8.8); P17 (6.6, 8.8, 6.6); P18 (2.2, 4.4, 0); P19 (2.2, 8.8, 4.4); P20 (6.6, 2.2, 0); P21 (4.4, 2.2, 0); P22 (4.4, 2.2, 8.8); P23 (0, 2.2, 2.2); P24 (2.2, 6.6, 0)
Struts: S1 P6-P15; S2 P13-P16; S3 P7-P12; S4 P24-P20; S5 P1-P3; S6 P22-P9; S7 P18-P19; S8 P1-P16; S9 P18-P4; S10 P10-P23; S11 P17-P2; S12 P2-P10; S13 P6-P21; S14 P24-P23; S15 P14-P21; S16 P3-P12; S17 P7-P20; S18 P9-P5; S19 P19-P11; S20 P13-P17; S21 P5-P8
Marked node: P5. Load axis: z. Marked strut: S10. Directions: A [0 1 1], B [0 1 -1], C [1 -1 -1], D [1 1 -1]

### Lattice M667 (drawn cell)
a = 640 um, r = 25.6 um
Points: P1 (160, 0, 160); P2 (320, 0, 160); P3 (160, 320, 0); P4 (160, 640, 160); P5 (160, 160, 0); P6 (480, 480, 0); P7 (160, 640, 320); P8 (480, 0, 480); P9 (640, 160, 160); P10 (480, 640, 480); P11 (480, 480, 640); P12 (0, 480, 480); P13 (0, 160, 160); P14 (160, 0, 320); P15 (640, 480, 0); P16 (0, 320, 160); P17 (0, 480, 640); P18 (640, 480, 480); P19 (320, 480, 320); P20 (160, 160, 640); P21 (160, 320, 640); P22 (640, 320, 160); P23 (640, 480, 640); P24 (320, 640, 160)
Struts: S1 P18-P9; S2 P8-P9; S3 P19-P21; S4 P12-P20; S5 P15-P24; S6 P14-P21; S7 P19-P23; S8 P22-P19; S9 P13-P12; S10 P12-P4; S11 P16-P14; S12 P3-P2; S13 P8-P20; S14 P22-P2; S15 P6-P4; S16 P6-P5; S17 P9-P6; S18 P20-P11; S19 P1-P8; S20 P7-P17; S21 P4-P10
Marked node: P6. Load axis: z. Marked strut: S11. Directions: A [1 1 1], B [0 1 0], C [1 -1 0], D [1 -1 -1]

### Lattice K853 (drawn cell)
a = 8.8 mm, r = 0.264 mm
Points: P1 (8.8, 0, 8.8); P2 (0, 0, 0); P3 (8.8, 4.4, 4.4); P4 (0, 0, 8.8); P5 (2.2, 2.2, 8.8); P6 (6.6, 6.6, 0); P7 (4.4, 4.4, 0); P8 (8.8, 8.8, 0); P9 (0, 4.4, 4.4); P10 (4.4, 4.4, 8.8); P11 (2.2, 2.2, 0); P12 (0, 8.8, 0); P13 (8.8, 0, 0); P14 (2.2, 8.8, 2.2); P15 (0, 6.6, 6.6); P16 (4.4, 0, 4.4); P17 (0, 2.2, 2.2); P18 (8.8, 2.2, 2.2); P19 (8.8, 8.8, 8.8); P20 (0, 8.8, 8.8); P21 (4.4, 8.8, 4.4); P22 (8.8, 6.6, 6.6); P23 (6.6, 6.6, 8.8); P24 (2.2, 0, 2.2); P25 (6.6, 0, 6.6); P26 (6.6, 8.8, 6.6)
Struts: S1 P16-P11; S2 P7-P18; S3 P7-P6; S4 P1-P3; S5 P15-P9; S6 P4-P5; S7 P9-P14; S8 P9-P24; S9 P14-P12; S10 P3-P26; S11 P19-P23; S12 P10-P22; S13 P21-P14; S14 P21-P8; S15 P9-P12; S16 P21-P20; S17 P17-P9; S18 P6-P21; S19 P13-P16; S20 P11-P7; S21 P15-P10; S22 P25-P16; S23 P17-P7; S24 P15-P20; S25 P8-P6; S26 P25-P1; S27 P7-P13; S28 P26-P19; S29 P23-P10; S30 P26-P21; S31 P9-P4; S32 P5-P16; S33 P22-P3; S34 P25-P3; S35 P7-P12; S36 P4-P16; S37 P10-P20; S38 P5-P10; S39 P24-P2; S40 P13-P18; S41 P22-P19; S42 P21-P23; S43 P2-P17; S44 P1-P10; S45 P8-P3; S46 P18-P3; S47 P16-P24; S48 P2-P11
Marked node: P26. Load axis: y. Marked strut: S25. Directions: A [1 -1 -1], B [0 1 -1], C [1 0 0], D [0 1 1]

### Lattice Q876 (drawn cell)
a = 240 um, r = 4.8 um
Points: P1 (120, 240, 240); P2 (120, 240, 120); P3 (240, 120, 0); P4 (240, 120, 120); P5 (0, 120, 240); P6 (120, 0, 120); P7 (120, 180, 60); P8 (60, 180, 120); P9 (120, 0, 0); P10 (120, 60, 180); P11 (120, 120, 240); P12 (240, 240, 120); P13 (240, 120, 240); P14 (60, 120, 60); P15 (120, 0, 240); P16 (240, 0, 120); P17 (120, 240, 0); P18 (0, 240, 120); P19 (0, 120, 0); P20 (180, 60, 120); P21 (180, 120, 180); P22 (120, 120, 0); P23 (0, 120, 120); P24 (0, 0, 120)
Struts: S1 P20-P10; S2 P10-P21; S3 P8-P2; S4 P22-P7; S5 P1-P11; S6 P24-P6; S7 P21-P4; S8 P11-P8; S9 P7-P17; S10 P13-P21; S11 P14-P19; S12 P7-P4; S13 P11-P10; S14 P4-P3; S15 P13-P4; S16 P15-P11; S17 P5-P23; S18 P16-P6; S19 P2-P21; S20 P22-P9; S21 P8-P14; S22 P10-P15; S23 P10-P23; S24 P19-P23; S25 P7-P14; S26 P14-P6; S27 P20-P6; S28 P20-P21; S29 P8-P7; S30 P20-P22; S31 P17-P22; S32 P16-P20; S33 P8-P18; S34 P18-P2; S35 P12-P2; S36 P23-P14
Marked node: P13. Load axis: x. Marked strut: S9. Directions: A [1 1 -1], B [0 1 -1], C [0 0 1], D [1 -1 1]

### Lattice W380 (drawn cell)
a = 2.4 mm, r = 0.096 mm
Points: P1 (0.6, 0.6, 0); P2 (1.8, 0, 2.4); P3 (1.8, 1.8, 2.4); P4 (1.8, 0, 0); P5 (0.6, 1.2, 0.6); P6 (1.8, 2.4, 2.4); P7 (0, 1.8, 0); P8 (2.4, 1.8, 0); P9 (1.8, 1.8, 0); P10 (1.8, 1.2, 0.6); P11 (0.6, 0.6, 2.4); P12 (1.8, 2.4, 0); P13 (1.2, 0.6, 0.6); P14 (0, 1.8, 2.4); P15 (0.6, 0.6, 1.8); P16 (1.2, 1.8, 0.6); P17 (2.4, 1.8, 2.4)
Struts: S1 P4-P1; S2 P9-P1; S3 P16-P5; S4 P4-P13; S5 P15-P3; S6 P15-P11; S7 P5-P1; S8 P1-P15; S9 P14-P11; S10 P12-P5; S11 P8-P12; S12 P16-P12; S13 P11-P2; S14 P10-P16; S15 P13-P5; S16 P10-P13; S17 P1-P16; S18 P16-P7; S19 P1-P13; S20 P16-P15; S21 P5-P7; S22 P10-P4; S23 P7-P1; S24 P10-P9; S25 P1-P10; S26 P10-P15; S27 P8-P13; S28 P16-P9; S29 P6-P17; S30 P3-P11; S31 P8-P10
Marked node: P14. Load axis: z. Marked strut: S8. Directions: A [0 0 1], B [1 1 0], C [0 1 0], D [1 1 -1]

### Lattice F749 (drawn cell)
a = 8.8 mm, r = 0.264 mm
Points: P1 (2.2, 0, 8.8); P2 (8.8, 6.6, 6.6); P3 (6.6, 8.8, 6.6); P4 (8.8, 0, 2.2); P5 (6.6, 0, 6.6); P6 (6.6, 6.6, 0); P7 (8.8, 2.2, 0); P8 (0, 6.6, 6.6); P9 (2.2, 0, 0); P10 (2.2, 2.2, 0); P11 (8.8, 2.2, 8.8); P12 (8.8, 8.8, 2.2); P13 (0, 2.2, 2.2); P14 (2.2, 0, 2.2); P15 (8.8, 2.2, 2.2); P16 (6.6, 6.6, 8.8); P17 (2.2, 8.8, 8.8); P18 (2.2, 4.4, 4.4); P19 (0, 8.8, 2.2); P20 (4.4, 4.4, 2.2); P21 (0, 2.2, 8.8); P22 (2.2, 8.8, 2.2); P23 (2.2, 8.8, 0); P24 (2.2, 2.2, 8.8); P25 (0, 0, 2.2); P26 (4.4, 2.2, 4.4); P27 (0, 2.2, 0)
Struts: S1 P17-P18; S2 P24-P5; S3 P6-P10; S4 P8-P22; S5 P3-P2; S6 P12-P20; S7 P18-P26; S8 P5-P14; S9 P2-P16; S10 P8-P13; S11 P26-P11; S12 P23-P19; S13 P14-P13; S14 P20-P18; S15 P16-P24; S16 P21-P18; S17 P5-P15; S18 P26-P4; S19 P26-P20; S20 P27-P25; S21 P18-P19; S22 P1-P21; S23 P14-P10; S24 P20-P7; S25 P15-P6; S26 P4-P7; S27 P23-P20; S28 P9-P27; S29 P22-P3; S30 P25-P9; S31 P8-P24; S32 P15-P2; S33 P1-P26; S34 P10-P13; S35 P6-P22; S36 P16-P3
Marked node: P16. Load axis: z. Marked strut: S21. Directions: A [1 -1 1], B [1 1 1], C [1 0 1], D [0 1 -1]

### Lattice B893 (drawn cell)
a = 720 um, r = 43.2 um
Points: P1 (180, 0, 540); P2 (360, 540, 540); P3 (540, 180, 720); P4 (0, 0, 0); P5 (180, 720, 540); P6 (360, 180, 720); P7 (540, 540, 360); P8 (360, 180, 180); P9 (540, 360, 720); P10 (0, 360, 540); P11 (540, 360, 0); P12 (540, 540, 540); P13 (540, 180, 540); P14 (360, 540, 180); P15 (360, 180, 0); P16 (720, 720, 720); P17 (720, 0, 0); P18 (720, 720, 0); P19 (720, 0, 720); P20 (360, 180, 540); P21 (360, 540, 0); P22 (0, 720, 0); P23 (540, 180, 360); P24 (540, 540, 720); P25 (720, 360, 540); P26 (360, 540, 720); P27 (540, 540, 0); P28 (540, 180, 0)
Struts: S1 P21-P15; S2 P6-P26; S3 P13-P12; S4 P20-P8; S5 P2-P20; S6 P21-P11; S7 P1-P3; S8 P15-P8; S9 P17-P11; S10 P25-P13; S11 P9-P16; S12 P22-P14; S13 P27-P7; S14 P11-P15; S15 P8-P11; S16 P8-P4; S17 P24-P5; S18 P7-P25; S19 P5-P10; S20 P20-P6; S21 P9-P6; S22 P9-P19; S23 P2-P14; S24 P11-P14; S25 P25-P12; S26 P25-P23; S27 P28-P23; S28 P23-P7; S29 P7-P12; S30 P25-P24; S31 P1-P10; S32 P2-P9; S33 P26-P2; S34 P3-P25; S35 P9-P20; S36 P11-P18; S37 P12-P24; S38 P9-P26; S39 P21-P14; S40 P13-P3; S41 P13-P23
Marked node: P4. Load axis: z. Marked strut: S25. Directions: A [0 0 1], B [0 1 -1], C [1 -1 -1], D [1 1 0]

### Lattice F981 (drawn cell)
a = 4.8 mm, r = 0.144 mm
Points: P1 (3.6, 1.2, 2.4); P2 (4.8, 0, 2.4); P3 (0, 0, 0); P4 (0, 4.8, 2.4); P5 (0, 4.8, 4.8); P6 (3.6, 1.2, 1.2); P7 (1.2, 2.4, 1.2); P8 (3.6, 4.8, 0); P9 (3.6, 4.8, 4.8); P10 (4.8, 0, 4.8); P11 (2.4, 4.8, 3.6); P12 (4.8, 4.8, 4.8); P13 (3.6, 0, 0); P14 (2.4, 0, 1.2); P15 (3.6, 0, 4.8); P16 (2.4, 0, 3.6); P17 (4.8, 0, 0); P18 (2.4, 4.8, 1.2); P19 (3.6, 1.2, 3.6); P20 (3.6, 2.4, 2.4); P21 (1.2, 2.4, 3.6); P22 (0, 0, 2.4); P23 (4.8, 4.8, 2.4); P24 (0, 4.8, 0); P25 (4.8, 4.8, 0); P26 (1.2, 1.2, 3.6); P27 (0, 0, 4.8); P28 (1.2, 1.2, 1.2)
Struts: S1 P16-P26; S2 P20-P9; S3 P18-P8; S4 P6-P28; S5 P10-P15; S6 P20-P1; S7 P26-P22; S8 P9-P5; S9 P11-P18; S10 P21-P1; S11 P28-P7; S12 P4-P24; S13 P25-P20; S14 P21-P20; S15 P18-P25; S16 P20-P19; S17 P20-P6; S18 P13-P14; S19 P12-P23; S20 P26-P28; S21 P7-P8; S22 P28-P22; S23 P24-P8; S24 P7-P22; S25 P3-P22; S26 P6-P2; S27 P11-P4; S28 P6-P14; S29 P20-P8; S30 P14-P1; S31 P7-P20; S32 P19-P26; S33 P13-P28; S34 P22-P27; S35 P2-P17; S36 P14-P17; S37 P1-P16; S38 P15-P27; S39 P25-P23; S40 P21-P26; S41 P26-P15; S42 P22-P14; S43 P20-P12; S44 P22-P16; S45 P21-P9; S46 P14-P28; S47 P9-P12; S48 P15-P19; S49 P6-P17; S50 P26-P27; S51 P7-P1; S52 P1-P2; S53 P13-P17; S54 P19-P2; S55 P22-P21; S56 P16-P15; S57 P10-P2; S58 P6-P13; S59 P4-P5; S60 P10-P16; S61 P7-P21; S62 P20-P2; S63 P12-P11; S64 P13-P3; S65 P10-P19; S66 P16-P14; S67 P28-P3; S68 P4-P18; S69 P19-P16; S70 P9-P11; S71 P8-P25
Marked node: P25. Load axis: z. Marked strut: S17. Directions: A [1 1 -1], B [0 0 1], C [1 0 0], D [1 1 0]

### Lattice Q398 (drawn cell)
a = 3.2 mm, r = 0.064 mm
Points: P1 (1.6, 0.8, 0); P2 (0, 0.8, 0.8); P3 (1.6, 1.6, 3.2); P4 (0, 1.6, 3.2); P5 (1.6, 0.8, 0.8); P6 (1.6, 3.2, 0.8); P7 (1.6, 1.6, 1.6); P8 (0, 1.6, 0); P9 (3.2, 0, 1.6); P10 (2.4, 1.6, 3.2); P11 (1.6, 3.2, 1.6); P12 (1.6, 0, 1.6); P13 (0.8, 2.4, 1.6); P14 (2.4, 1.6, 0); P15 (0, 0, 1.6); P16 (1.6, 2.4, 2.4); P17 (0.8, 1.6, 2.4); P18 (3.2, 0.8, 0.8); P19 (3.2, 3.2, 1.6); P20 (3.2, 1.6, 0); P21 (1.6, 1.6, 0); P22 (1.6, 0, 0.8); P23 (1.6, 0.8, 3.2); P24 (0.8, 0.8, 0.8); P25 (3.2, 1.6, 1.6); P26 (3.2, 1.6, 3.2); P27 (0, 1.6, 1.6); P28 (0, 3.2, 1.6); P29 (2.4, 3.2, 1.6); P30 (2.4, 0, 1.6)
Struts: S1 P27-P8; S2 P24-P22; S3 P16-P27; S4 P5-P8; S5 P2-P27; S6 P11-P16; S7 P7-P18; S8 P18-P25; S9 P23-P10; S10 P11-P6; S11 P23-P3; S12 P12-P18; S13 P15-P5; S14 P2-P24; S15 P20-P14; S16 P27-P7; S17 P9-P25; S18 P16-P13; S19 P3-P16; S20 P30-P17; S21 P4-P23; S22 P29-P11; S23 P3-P10; S24 P21-P14; S25 P6-P29; S26 P14-P29; S27 P6-P27; S28 P19-P29; S29 P14-P1; S30 P3-P7; S31 P7-P2; S32 P12-P27; S33 P16-P10; S34 P7-P19; S35 P17-P3; S36 P12-P30; S37 P27-P21; S38 P27-P23; S39 P5-P24; S40 P15-P27; S41 P20-P25; S42 P21-P8; S43 P13-P6; S44 P13-P14; S45 P12-P22; S46 P21-P18; S47 P15-P12; S48 P23-P12; S49 P21-P13; S50 P23-P17; S51 P26-P7; S52 P7-P24; S53 P16-P29; S54 P28-P11; S55 P30-P10; S56 P8-P1; S57 P21-P6; S58 P16-P17; S59 P13-P11; S60 P22-P30; S61 P7-P30; S62 P15-P22; S63 P7-P11; S64 P4-P3; S65 P10-P26; S66 P14-P7; S67 P28-P6; S68 P12-P17; S69 P21-P1; S70 P9-P30; S71 P1-P24
Marked node: P10. Load axis: z. Marked strut: S51. Directions: A [1 -1 -1], B [1 1 1], C [1 0 0], D [0 0 1]

### Lattice V535 (drawn cell)
a = 240 um, r = 9.6 um
Points: P1 (180, 0, 0); P2 (240, 180, 120); P3 (120, 60, 240); P4 (60, 120, 60); P5 (180, 240, 240); P6 (0, 180, 120); P7 (180, 0, 60); P8 (180, 120, 240); P9 (0, 60, 180); P10 (0, 120, 180); P11 (60, 180, 120); P12 (180, 240, 0); P13 (240, 0, 180); P14 (180, 0, 240); P15 (180, 120, 60); P16 (120, 120, 120); P17 (60, 240, 180); P18 (180, 120, 0); P19 (0, 0, 180); P20 (0, 240, 180); P21 (180, 240, 60); P22 (180, 180, 120); P23 (60, 0, 180); P24 (180, 180, 240); P25 (240, 120, 180); P26 (60, 180, 240); P27 (240, 60, 60); P28 (120, 60, 60); P29 (120, 60, 180); P30 (120, 60, 0); P31 (240, 240, 180); P32 (240, 60, 180); P33 (60, 120, 180); P34 (180, 180, 0); P35 (0, 60, 60); P36 (60, 180, 0)
Struts: S1 P15-P22; S2 P9-P10; S3 P3-P23; S4 P29-P4; S5 P27-P25; S6 P18-P4; S7 P15-P1; S8 P16-P15; S9 P27-P7; S10 P27-P34; S11 P29-P13; S12 P1-P28; S13 P33-P20; S14 P21-P36; S15 P34-P28; S16 P4-P11; S17 P23-P35; S18 P9-P16; S19 P32-P13; S20 P28-P4; S21 P31-P24; S22 P4-P20; S23 P4-P22; S24 P29-P23; S25 P8-P23; S26 P4-P23; S27 P35-P10; S28 P11-P9; S29 P11-P21; S30 P4-P21; S31 P16-P33; S32 P10-P4; S33 P20-P11; S34 P26-P17; S35 P26-P8; S36 P3-P13; S37 P9-P26; S38 P23-P28; S39 P16-P34; S40 P35-P36; S41 P28-P18; S42 P8-P24; S43 P4-P6; S44 P25-P21; S45 P11-P24; S46 P11-P16; S47 P32-P14; S48 P7-P23; S49 P21-P22; S50 P11-P17; S51 P5-P2; S52 P36-P18; S53 P22-P24; S54 P1-P4; S55 P15-P34; S56 P25-P32; S57 P30-P4; S58 P27-P16; S59 P26-P16; S60 P19-P9; S61 P17-P21; S62 P34-P12; S63 P29-P32; S64 P28-P16; S65 P16-P12; S66 P34-P18; S67 P29-P33; S68 P27-P15; S69 P11-P10; S70 P33-P26; S71 P16-P19; S72 P24-P5; S73 P32-P28; S74 P21-P2; S75 P33-P9; S76 P22-P5; S77 P28-P7
Marked node: P19. Load axis: x. Marked strut: S68. Directions: A [1 0 0], B [1 0 -1], C [1 1 -1], D [1 1 1]

### Lattice V242 (drawn cell)
a = 6.4 mm, r = 0.192 mm
Points: P1 (1.6, 6.4, 3.2); P2 (4.8, 3.2, 0); P3 (1.6, 3.2, 0); P4 (0, 4.8, 3.2); P5 (6.4, 1.6, 3.2); P6 (3.2, 6.4, 4.8); P7 (0, 3.2, 4.8); P8 (3.2, 3.2, 6.4); P9 (3.2, 0, 4.8); P10 (6.4, 6.4, 3.2); P11 (0, 6.4, 3.2); P12 (6.4, 3.2, 1.6); P13 (6.4, 3.2, 0); P14 (3.2, 6.4, 6.4); P15 (3.2, 0, 3.2); P16 (3.2, 6.4, 0); P17 (6.4, 3.2, 6.4); P18 (6.4, 4.8, 3.2); P19 (3.2, 0, 0); P20 (1.6, 0, 3.2); P21 (3.2, 3.2, 0); P22 (3.2, 4.8, 0); P23 (6.4, 3.2, 4.8); P24 (3.2, 1.6, 6.4); P25 (0, 3.2, 1.6); P26 (3.2, 0, 6.4); P27 (0, 0, 3.2); P28 (3.2, 6.4, 3.2); P29 (4.8, 6.4, 3.2); P30 (0, 3.2, 3.2); P31 (0, 1.6, 3.2); P32 (4.8, 0, 3.2); P33 (4.8, 3.2, 6.4); P34 (0, 3.2, 0); P35 (3.2, 1.6, 0); P36 (0, 3.2, 6.4); P37 (3.2, 6.4, 1.6); P38 (6.4, 0, 3.2); P39 (6.4, 3.2, 3.2); P40 (3.2, 0, 1.6); P41 (3.2, 4.8, 6.4); P42 (1.6, 3.2, 6.4)
Struts: S1 P30-P35; S2 P7-P30; S3 P23-P39; S4 P3-P4; S5 P2-P40; S6 P25-P30; S7 P32-P8; S8 P18-P16; S9 P19-P40; S10 P27-P3; S11 P38-P5; S12 P12-P15; S13 P27-P31; S14 P37-P18; S15 P9-P26; S16 P41-P39; S17 P28-P29; S18 P28-P23; S19 P20-P21; S20 P24-P30; S21 P19-P31; S22 P4-P16; S23 P8-P1; S24 P5-P33; S25 P34-P40; S26 P26-P31; S27 P9-P36; S28 P21-P35; S29 P28-P12; S30 P11-P4; S31 P22-P1; S32 P15-P7; S33 P29-P8; S34 P17-P6; S35 P18-P14; S36 P2-P38; S37 P11-P3; S38 P20-P15; S39 P42-P11; S40 P7-P24; S41 P12-P32; S42 P41-P8; S43 P31-P9; S44 P22-P21; S45 P2-P13; S46 P21-P1; S47 P17-P33; S48 P39-P22; S49 P7-P1; S50 P39-P12; S51 P24-P8; S52 P6-P36; S53 P16-P37; S54 P21-P32; S55 P13-P40; S56 P13-P37; S57 P33-P10; S58 P38-P33; S59 P7-P28; S60 P24-P32; S61 P24-P39; S62 P42-P36; S63 P15-P32; S64 P10-P18; S65 P28-P1; S66 P6-P42; S67 P15-P25; S68 P12-P22; S69 P3-P34; S70 P6-P14; S71 P5-P26; S72 P30-P22
Marked node: P33. Load axis: z. Marked strut: S49. Directions: A [1 -1 1], B [0 0 1], C [1 0 1], D [1 -1 0]

### Lattice F150 (drawn cell)
a = 9.6 mm, r = 0.384 mm
Points: P1 (2.4, 4.8, 7.2); P2 (0, 9.6, 7.2); P3 (0, 0, 7.2); P4 (4.8, 2.4, 0); P5 (9.6, 2.4, 7.2); P6 (0, 2.4, 0); P7 (0, 7.2, 0); P8 (2.4, 9.6, 9.6); P9 (2.4, 9.6, 2.4); P10 (2.4, 0, 7.2); P11 (2.4, 2.4, 4.8); P12 (2.4, 9.6, 7.2); P13 (7.2, 9.6, 9.6); P14 (4.8, 2.4, 7.2); P15 (7.2, 9.6, 0); P16 (9.6, 7.2, 9.6); P17 (0, 7.2, 9.6); P18 (0, 2.4, 9.6); P19 (7.2, 0, 9.6); P20 (7.2, 2.4, 0); P21 (9.6, 2.4, 9.6); P22 (9.6, 7.2, 7.2); P23 (9.6, 0, 7.2); P24 (2.4, 9.6, 0); P25 (0, 7.2, 7.2); P26 (2.4, 2.4, 0); P27 (9.6, 9.6, 7.2); P28 (9.6, 0, 2.4); P29 (2.4, 0, 4.8); P30 (2.4, 9.6, 4.8); P31 (9.6, 4.8, 7.2); P32 (0, 0, 2.4); P33 (2.4, 2.4, 9.6); P34 (4.8, 2.4, 9.6); P35 (7.2, 0, 0); P36 (9.6, 7.2, 0); P37 (0, 4.8, 7.2); P38 (0, 2.4, 7.2); P39 (7.2, 2.4, 9.6); P40 (9.6, 2.4, 0); P41 (2.4, 0, 9.6); P42 (2.4, 0, 0); P43 (9.6, 9.6, 2.4); P44 (0, 9.6, 2.4); P45 (2.4, 0, 2.4)
Struts: S1 P11-P37; S2 P14-P29; S3 P37-P38; S4 P39-P23; S5 P25-P2; S6 P45-P42; S7 P9-P24; S8 P38-P1; S9 P1-P34; S10 P33-P10; S11 P27-P13; S12 P44-P9; S13 P7-P9; S14 P4-P29; S15 P10-P29; S16 P14-P11; S17 P17-P8; S18 P3-P41; S19 P37-P30; S20 P6-P42; S21 P14-P10; S22 P33-P1; S23 P1-P37; S24 P32-P6; S25 P23-P21; S26 P13-P16; S27 P45-P6; S28 P38-P33; S29 P44-P7; S30 P10-P38; S31 P14-P34; S32 P16-P22; S33 P36-P43; S34 P37-P33; S35 P39-P19; S36 P45-P32; S37 P22-P13; S38 P15-P43; S39 P11-P38; S40 P34-P10; S41 P22-P39; S42 P36-P15; S43 P4-P26; S44 P10-P11; S45 P29-P38; S46 P2-P17; S47 P40-P28; S48 P9-P25; S49 P16-P27; S50 P14-P1; S51 P21-P19; S52 P45-P20; S53 P35-P20; S54 P31-P5; S55 P34-P33; S56 P32-P42; S57 P1-P11; S58 P22-P27; S59 P7-P24; S60 P23-P19; S61 P17-P25; S62 P20-P28; S63 P30-P12; S64 P39-P21; S65 P3-P18; S66 P2-P8; S67 P35-P40; S68 P40-P20; S69 P34-P31; S70 P25-P8; S71 P29-P11; S72 P41-P18; S73 P35-P28; S74 P33-P14; S75 P44-P24
Marked node: P9. Load axis: z. Marked strut: S10. Directions: A [1 1 -1], B [0 1 1], C [0 0 1], D [1 -1 -1]
