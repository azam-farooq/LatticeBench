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

### Lattice J884 (drawn cell)
The file name says that this cell is the diamond lattice.
a = 2.4 mm, r = 0.144 mm
Points: P1 (1.2, 0, 1.2); P2 (0, 0, 0); P3 (0, 2.4, 0); P4 (2.4, 0, 0); P5 (1.8, 0.6, 1.8); P6 (2.4, 0, 2.4); P7 (1.8, 1.8, 0.6); P8 (0.6, 0.6, 0.6); P9 (0, 2.4, 2.4); P10 (2.4, 1.2, 1.2); P11 (0, 1.2, 1.2); P12 (0.6, 1.8, 1.8); P13 (2.4, 2.4, 2.4); P14 (1.2, 1.2, 2.4); P15 (2.4, 2.4, 0); P16 (1.2, 2.4, 1.2); P17 (0, 0, 2.4); P18 (1.2, 1.2, 0)
Struts: S1 P11-P2; S2 P14-P5; S3 P1-P8; S4 P10-P4; S5 P5-P10; S6 P6-P5; S7 P7-P16; S8 P18-P8; S9 P11-P12; S10 P15-P7; S11 P14-P17; S12 P6-P10; S13 P9-P14; S14 P17-P11; S15 P18-P2; S16 P3-P18; S17 P9-P11; S18 P9-P12; S19 P10-P7; S20 P15-P10; S21 P16-P12; S22 P8-P2; S23 P18-P15; S24 P7-P18; S25 P13-P14; S26 P14-P6; S27 P1-P5; S28 P11-P8; S29 P10-P13; S30 P18-P4; S31 P3-P11; S32 P14-P12
Marked node: P14. Load axis: z. Marked strut: S2. Directions: A [0 1 1], B [1 1 0], C [1 -1 0], D [0 1 -1]

### Lattice Q931 (drawn cell)
The file name says that this cell is the simple cubic lattice.
a = 8.8 mm, r = 0.528 mm
Points: P1 (8.8, 8.8, 0); P2 (0, 0, 0); P3 (0, 0, 8.8); P4 (8.8, 0, 0); P5 (0, 8.8, 0); P6 (8.8, 8.8, 8.8); P7 (8.8, 0, 8.8); P8 (0, 8.8, 8.8)
Struts: S1 P4-P5; S2 P8-P2; S3 P6-P8; S4 P5-P1; S5 P6-P7; S6 P3-P2; S7 P8-P3; S8 P1-P8; S9 P3-P4; S10 P2-P5; S11 P1-P6; S12 P8-P5; S13 P2-P4; S14 P7-P3; S15 P7-P8; S16 P4-P6; S17 P4-P1; S18 P7-P4
Marked node: P4. Load axis: y. Marked strut: S5. Directions: A [1 -1 -1], B [0 0 1], C [0 1 1], D [1 1 1]

### Lattice K844 (drawn cell)
The file name says that this cell is the octet truss lattice.
a = 960 um, r = 57.6 um
Points: P1 (480, 960, 480); P2 (0, 960, 960); P3 (480, 480, 960); P4 (960, 960, 0); P5 (480, 480, 0); P6 (480, 0, 480); P7 (960, 960, 960); P8 (960, 0, 960); P9 (0, 0, 0); P10 (0, 0, 960); P11 (0, 480, 480); P12 (960, 0, 0); P13 (0, 960, 0); P14 (960, 480, 480)
Struts: S1 P14-P12; S2 P3-P7; S3 P11-P5; S4 P5-P9; S5 P3-P10; S6 P1-P7; S7 P1-P4; S8 P9-P11; S9 P1-P13; S10 P2-P11; S11 P8-P14; S12 P11-P13; S13 P14-P3; S14 P14-P7; S15 P1-P3; S16 P2-P1; S17 P14-P6; S18 P1-P11; S19 P14-P4; S20 P9-P6; S21 P10-P11; S22 P5-P1; S23 P6-P10; S24 P14-P5; S25 P4-P5; S26 P11-P3; S27 P6-P8; S28 P6-P5; S29 P6-P3; S30 P6-P12
Marked node: P3. Load axis: z. Marked strut: S22. Directions: A [0 0 1], B [1 -1 0], C [1 1 0], D [1 -1 1]

### Lattice K102 (drawn cell)
The file name says that this cell is the Kelvin lattice.
a = 2.4 mm, r = 0.12 mm
Points: P1 (1.8, 0, 1.2); P2 (2.4, 1.8, 1.2); P3 (1.2, 2.4, 1.8); P4 (2.4, 0.6, 1.2); P5 (2.4, 1.2, 1.8); P6 (0, 1.8, 1.2); P7 (1.8, 1.2, 0); P8 (2.4, 1.2, 0.6); P9 (1.2, 0, 0.6); P10 (1.2, 0.6, 0); P11 (0.6, 1.2, 2.4); P12 (0.6, 1.2, 0); P13 (0.6, 2.4, 1.2); P14 (1.2, 0, 1.8); P15 (0, 0.6, 1.2); P16 (1.2, 0.6, 2.4); P17 (0.6, 0, 1.2); P18 (1.8, 2.4, 1.2); P19 (0, 1.2, 0.6); P20 (0, 1.2, 1.8); P21 (1.2, 1.8, 0); P22 (1.2, 1.8, 2.4); P23 (1.2, 2.4, 0.6); P24 (1.8, 1.2, 2.4)
Struts: S1 P2-P8; S2 P1-P4; S3 P9-P17; S4 P7-P21; S5 P18-P23; S6 P21-P12; S7 P12-P7; S8 P3-P13; S9 P15-P17; S10 P1-P9; S11 P22-P24; S12 P19-P15; S13 P24-P11; S14 P8-P4; S15 P7-P8; S16 P6-P13; S17 P10-P9; S18 P22-P11; S19 P20-P11; S20 P18-P2; S21 P11-P16; S22 P5-P8; S23 P5-P4; S24 P24-P5; S25 P17-P14; S26 P20-P15; S27 P10-P7; S28 P23-P21; S29 P12-P10; S30 P22-P3; S31 P14-P1; S32 P18-P3; S33 P6-P19; S34 P19-P20; S35 P6-P20; S36 P23-P13; S37 P12-P19; S38 P14-P16; S39 P5-P2; S40 P16-P24
Marked node: P10. Load axis: y. Marked strut: S28. Directions: A [0 1 0], B [1 0 1], C [1 -1 1], D [0 1 1]

### Lattice J737 (drawn cell)
The file name says that this cell is the face-centred cubic lattice.
a = 720 um, r = 28.8 um
Points: P1 (720, 0, 0); P2 (360, 360, 0); P3 (0, 0, 0); P4 (0, 720, 0); P5 (720, 720, 0); P6 (720, 0, 720); P7 (0, 720, 720); P8 (0, 360, 360); P9 (360, 360, 720); P10 (0, 0, 720); P11 (720, 360, 360); P12 (720, 720, 720)
Struts: S1 P11-P1; S2 P11-P6; S3 P8-P3; S4 P9-P7; S5 P11-P12; S6 P2-P4; S7 P6-P9; S8 P2-P3; S9 P11-P5; S10 P7-P8; S11 P4-P8; S12 P9-P12; S13 P8-P10; S14 P2-P1; S15 P9-P10; S16 P5-P2
Marked node: P7. Load axis: x. Marked strut: S15. Directions: A [0 1 0], B [1 -1 -1], C [1 1 0], D [1 0 -1]

### Lattice C236 (drawn cell)
The file name says that this cell is the body-centred cubic lattice.
a = 240 um, r = 9.6 um
Points: P1 (0, 0, 0); P2 (240, 0, 240); P3 (240, 0, 0); P4 (240, 240, 0); P5 (0, 240, 240); P6 (240, 240, 240); P7 (0, 240, 0); P8 (120, 120, 120); P9 (0, 0, 240)
Struts: S1 P8-P6; S2 P7-P8; S3 P2-P9; S4 P5-P7; S5 P7-P4; S6 P2-P8; S7 P8-P1; S8 P8-P5; S9 P8-P3; S10 P3-P2; S11 P6-P4; S12 P5-P6; S13 P3-P1; S14 P8-P9; S15 P9-P1; S16 P8-P4
Marked node: P8. Load axis: z. Marked strut: S4. Directions: A [1 0 1], B [1 1 1], C [0 0 1], D [0 1 0]
