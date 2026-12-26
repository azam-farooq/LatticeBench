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

### Lattice R537 (drawn cell)
a = 640 um, r = 25.6 um
Points: P1 (160, 0, 160); P2 (320, 0, 160); P3 (160, 320, 0); P4 (160, 640, 160); P5 (160, 160, 0); P6 (480, 480, 0); P7 (160, 640, 320); P8 (480, 0, 480); P9 (640, 160, 160); P10 (480, 640, 480); P11 (480, 480, 640); P12 (0, 480, 480); P13 (0, 160, 160); P14 (160, 0, 320); P15 (640, 480, 0); P16 (0, 320, 160); P17 (0, 480, 640); P18 (640, 480, 480); P19 (320, 480, 320); P20 (160, 160, 640); P21 (160, 320, 640); P22 (640, 320, 160); P23 (640, 480, 640); P24 (320, 640, 160)
Struts: S1 P18-P9; S2 P8-P9; S3 P19-P21; S4 P12-P20; S5 P15-P24; S6 P14-P21; S7 P19-P23; S8 P22-P19; S9 P13-P12; S10 P12-P4; S11 P16-P14; S12 P3-P2; S13 P8-P20; S14 P22-P2; S15 P6-P4; S16 P6-P5; S17 P9-P6; S18 P20-P11; S19 P1-P8; S20 P7-P17; S21 P4-P10
Marked node: P6. Load axis: z. Marked strut: S11. Directions: A [1 1 1], B [0 1 0], C [1 -1 0], D [1 -1 -1]

### Lattice K780 (drawn cell)
a = 240 um, r = 4.8 um
Points: P1 (120, 240, 240); P2 (120, 240, 120); P3 (240, 120, 0); P4 (240, 120, 120); P5 (0, 120, 240); P6 (120, 0, 120); P7 (120, 180, 60); P8 (60, 180, 120); P9 (120, 0, 0); P10 (120, 60, 180); P11 (120, 120, 240); P12 (240, 240, 120); P13 (240, 120, 240); P14 (60, 120, 60); P15 (120, 0, 240); P16 (240, 0, 120); P17 (120, 240, 0); P18 (0, 240, 120); P19 (0, 120, 0); P20 (180, 60, 120); P21 (180, 120, 180); P22 (120, 120, 0); P23 (0, 120, 120); P24 (0, 0, 120)
Struts: S1 P20-P10; S2 P10-P21; S3 P8-P2; S4 P22-P7; S5 P1-P11; S6 P24-P6; S7 P21-P4; S8 P11-P8; S9 P7-P17; S10 P13-P21; S11 P14-P19; S12 P7-P4; S13 P11-P10; S14 P4-P3; S15 P13-P4; S16 P15-P11; S17 P5-P23; S18 P16-P6; S19 P2-P21; S20 P22-P9; S21 P8-P14; S22 P10-P15; S23 P10-P23; S24 P19-P23; S25 P7-P14; S26 P14-P6; S27 P20-P6; S28 P20-P21; S29 P8-P7; S30 P20-P22; S31 P17-P22; S32 P16-P20; S33 P8-P18; S34 P18-P2; S35 P12-P2; S36 P23-P14
Marked node: P13. Load axis: x. Marked strut: S9. Directions: A [1 1 -1], B [0 1 -1], C [0 0 1], D [1 -1 1]

### Lattice D727 (drawn cell)
a = 720 um, r = 36 um
Points: P1 (0, 360, 180); P2 (720, 360, 540); P3 (360, 180, 0); P4 (0, 360, 540); P5 (360, 180, 720); P6 (360, 540, 0); P7 (180, 720, 360); P8 (540, 720, 360); P9 (720, 360, 180); P10 (360, 540, 720); P11 (540, 0, 360); P12 (180, 0, 360)
Struts: S1 P3-P1; S2 P9-P2; S3 P2-P8; S4 P8-P7; S5 P4-P1; S6 P6-P3; S7 P9-P11; S8 P6-P9; S9 P3-P12; S10 P7-P4; S11 P5-P11; S12 P1-P12; S13 P8-P10; S14 P10-P2; S15 P7-P6; S16 P5-P10; S17 P5-P4; S18 P12-P11
Marked node: P5. Load axis: x. Marked strut: S4. Directions: A [1 1 1], B [1 1 0], C [1 -1 -1], D [0 1 0]

### Lattice J416 (drawn cell)
a = 2.4 mm, r = 0.096 mm
Points: P1 (0.6, 0.6, 0); P2 (1.8, 0, 2.4); P3 (1.8, 1.8, 2.4); P4 (1.8, 0, 0); P5 (0.6, 1.2, 0.6); P6 (1.8, 2.4, 2.4); P7 (0, 1.8, 0); P8 (2.4, 1.8, 0); P9 (1.8, 1.8, 0); P10 (1.8, 1.2, 0.6); P11 (0.6, 0.6, 2.4); P12 (1.8, 2.4, 0); P13 (1.2, 0.6, 0.6); P14 (0, 1.8, 2.4); P15 (0.6, 0.6, 1.8); P16 (1.2, 1.8, 0.6); P17 (2.4, 1.8, 2.4)
Struts: S1 P4-P1; S2 P9-P1; S3 P16-P5; S4 P4-P13; S5 P15-P3; S6 P15-P11; S7 P5-P1; S8 P1-P15; S9 P14-P11; S10 P12-P5; S11 P8-P12; S12 P16-P12; S13 P11-P2; S14 P10-P16; S15 P13-P5; S16 P10-P13; S17 P1-P16; S18 P16-P7; S19 P1-P13; S20 P16-P15; S21 P5-P7; S22 P10-P4; S23 P7-P1; S24 P10-P9; S25 P1-P10; S26 P10-P15; S27 P8-P13; S28 P16-P9; S29 P6-P17; S30 P3-P11; S31 P8-P10
Marked node: P14. Load axis: z. Marked strut: S8. Directions: A [0 0 1], B [1 1 0], C [0 1 0], D [1 1 -1]

### Lattice R812 (drawn cell)
a = 8.8 mm, r = 0.264 mm
Points: P1 (8.8, 0, 8.8); P2 (0, 0, 0); P3 (8.8, 4.4, 4.4); P4 (0, 0, 8.8); P5 (2.2, 2.2, 8.8); P6 (6.6, 6.6, 0); P7 (4.4, 4.4, 0); P8 (8.8, 8.8, 0); P9 (0, 4.4, 4.4); P10 (4.4, 4.4, 8.8); P11 (2.2, 2.2, 0); P12 (0, 8.8, 0); P13 (8.8, 0, 0); P14 (2.2, 8.8, 2.2); P15 (0, 6.6, 6.6); P16 (4.4, 0, 4.4); P17 (0, 2.2, 2.2); P18 (8.8, 2.2, 2.2); P19 (8.8, 8.8, 8.8); P20 (0, 8.8, 8.8); P21 (4.4, 8.8, 4.4); P22 (8.8, 6.6, 6.6); P23 (6.6, 6.6, 8.8); P24 (2.2, 0, 2.2); P25 (6.6, 0, 6.6); P26 (6.6, 8.8, 6.6)
Struts: S1 P16-P11; S2 P7-P18; S3 P7-P6; S4 P1-P3; S5 P15-P9; S6 P4-P5; S7 P9-P14; S8 P9-P24; S9 P14-P12; S10 P3-P26; S11 P19-P23; S12 P10-P22; S13 P21-P14; S14 P21-P8; S15 P9-P12; S16 P21-P20; S17 P17-P9; S18 P6-P21; S19 P13-P16; S20 P11-P7; S21 P15-P10; S22 P25-P16; S23 P17-P7; S24 P15-P20; S25 P8-P6; S26 P25-P1; S27 P7-P13; S28 P26-P19; S29 P23-P10; S30 P26-P21; S31 P9-P4; S32 P5-P16; S33 P22-P3; S34 P25-P3; S35 P7-P12; S36 P4-P16; S37 P10-P20; S38 P5-P10; S39 P24-P2; S40 P13-P18; S41 P22-P19; S42 P21-P23; S43 P2-P17; S44 P1-P10; S45 P8-P3; S46 P18-P3; S47 P16-P24; S48 P2-P11
Marked node: P26. Load axis: y. Marked strut: S25. Directions: A [1 -1 -1], B [0 1 -1], C [1 0 0], D [0 1 1]
