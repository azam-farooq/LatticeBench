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

### Lattice G978 (drawn cell)
a = 1, r = 0.06
Points: P1 (0, 0, 0.5); P2 (0, 0.5, 0); P3 (0, 0.5, 1); P4 (0, 1, 0.5); P5 (0.5, 0, 0); P6 (0.5, 0, 1); P7 (0.5, 1, 0); P8 (0.5, 1, 1); P9 (1, 0, 0.5); P10 (1, 0.5, 0); P11 (1, 0.5, 1); P12 (1, 1, 0.5)
Struts: S1 P1-P2; S2 P1-P6; S3 P1-P7; S4 P1-P8; S5 P2-P4; S6 P2-P5; S7 P2-P7; S8 P2-P9; S9 P3-P6; S10 P3-P8; S11 P3-P9; S12 P4-P8; S13 P4-P10; S14 P4-P11; S15 P5-P10; S16 P5-P12; S17 P6-P9; S18 P6-P11; S19 P6-P12; S20 P7-P10; S21 P8-P11; S22 P8-P12; S23 P9-P10; S24 P10-P12
Marked node: P4. Load axis: z. Marked strut: S4. Directions: A [1 0 0], B [0 0 1], C [1 1 0], D [1 -1 -1]

### Lattice F786 (drawn cell)
a = 480 um, r = 28.8 um
Points: P1 (240, 360, 480); P2 (120, 480, 240); P3 (480, 240, 360); P4 (0, 240, 120); P5 (480, 240, 120); P6 (240, 360, 0); P7 (120, 0, 240); P8 (240, 120, 480); P9 (0, 240, 360); P10 (360, 480, 240); P11 (240, 120, 0); P12 (360, 0, 240)
Struts: S1 P5-P7; S2 P10-P9; S3 P4-P7; S4 P5-P1; S5 P1-P2; S6 P6-P5; S7 P11-P12; S8 P11-P10; S9 P8-P9; S10 P10-P3; S11 P11-P9; S12 P1-P7
Marked node: P11. Load axis: x. Marked strut: S5. Directions: A [0 1 0], B [1 -1 1], C [1 -1 -1], D [1 -1 0]

### Lattice D716 (offset list)
a = 3.2 mm, r = 0.064 mm
Nodes: N1 (1.6, 1.6, 2.4); N2 (0, 0, 2.4); N3 (1.6, 2.4, 1.6); N4 (2.4, 0, 1.6); N5 (0.8, 0, 1.6); N6 (0, 0, 0.8); N7 (1.6, 1.6, 0.8); N8 (1.6, 0.8, 1.6)
Struts: S1 N1-N3(0,0,0); S2 N8-N6(1,1,1); S3 N4-N2(1,0,0); S4 N7-N3(0,0,0); S5 N6-N3(-1,-1,0); S6 N5-N7(0,-1,0); S7 N6-N5(0,0,0); S8 N4-N7(0,0,0); S9 N5-N7(-1,0,1); S10 N8-N6(0,0,0); S11 N5-N2(0,0,0); S12 N8-N1(0,0,0); S13 N4-N6(1,0,0); S14 N7-N1(0,0,-1); S15 N6-N3(0,0,-1); S16 N6-N2(0,0,-1); S17 N8-N7(0,0,0); S18 N7-N4(-1,1,-1)
Marked node: N3. Load axis: x. Marked strut: S5. Directions: A [1 -1 1], B [1 0 -1], C [0 0 1], D [1 0 0]

### Lattice C127 (drawn cell)
a = 1, r = 0.06
Points: P1 (0, 0.5, 0.25); P2 (0, 0.5, 0.75); P3 (0.25, 0, 0.5); P4 (0.25, 1, 0.5); P5 (0.5, 0.25, 0); P6 (0.5, 0.25, 1); P7 (0.5, 0.75, 0); P8 (0.5, 0.75, 1); P9 (0.75, 0, 0.5); P10 (0.75, 1, 0.5); P11 (1, 0.5, 0.25); P12 (1, 0.5, 0.75)
Struts: S1 P1-P2; S2 P1-P4; S3 P1-P7; S4 P2-P3; S5 P2-P8; S6 P3-P5; S7 P3-P9; S8 P4-P7; S9 P4-P10; S10 P5-P7; S11 P5-P11; S12 P6-P8; S13 P6-P9; S14 P6-P12; S15 P8-P10; S16 P9-P12; S17 P10-P11; S18 P11-P12
Marked node: P2. Load axis: x. Marked strut: S3. Directions: A [0 0 1], B [0 1 -1], C [1 1 -1], D [1 -1 1]

### Lattice G662 (drawn cell)
a = 960 um, r = 57.6 um
Points: P1 (480, 0, 960); P2 (0, 480, 960); P3 (0, 480, 0); P4 (0, 0, 480); P5 (0, 960, 480); P6 (480, 0, 0); P7 (960, 960, 480); P8 (960, 480, 960); P9 (480, 960, 0); P10 (480, 960, 960); P11 (960, 480, 0); P12 (960, 0, 480)
Struts: S1 P2-P5; S2 P3-P4; S3 P11-P9; S4 P4-P6; S5 P2-P4; S6 P6-P3; S7 P5-P3; S8 P8-P7; S9 P7-P11; S10 P2-P10; S11 P7-P10; S12 P11-P6; S13 P9-P5; S14 P2-P1; S15 P12-P8; S16 P1-P8; S17 P9-P3; S18 P1-P12; S19 P10-P8; S20 P12-P11
Marked node: P4. Load axis: z. Marked strut: S17. Directions: A [1 0 1], B [0 1 0], C [1 -1 1], D [1 0 -1]

### Lattice C944 (offset list)
a = 720 um, r = 43.2 um
Nodes: N1 (540, 540, 0); N2 (180, 180, 540); N3 (0, 540, 180); N4 (540, 0, 180); N5 (540, 540, 360); N6 (540, 360, 180); N7 (360, 540, 180)
Struts: S1 N2-N7(0,-1,0); S2 N2-N1(0,0,1); S3 N3-N5(-1,0,0); S4 N1-N2(1,1,-1); S5 N4-N2(0,0,0); S6 N4-N3(1,-1,0); S7 N1-N7(0,0,0); S8 N5-N2(0,1,0); S9 N2-N5(-1,0,0); S10 N2-N3(0,-1,1); S11 N4-N2(1,0,-1); S12 N6-N2(0,0,-1); S13 N7-N4(0,1,0); S14 N4-N5(0,-1,0); S15 N3-N1(-1,0,0); S16 N1-N6(0,0,0); S17 N4-N1(0,-1,0); S18 N6-N2(1,0,0); S19 N7-N2(0,0,-1); S20 N6-N7(0,0,0); S21 N5-N6(0,0,0); S22 N3-N6(-1,0,0); S23 N5-N7(0,0,0); S24 N3-N2(0,0,0)
Marked node: N2. Load axis: y. Marked strut: S22. Directions: A [0 1 1], B [0 0 1], C [1 -1 1], D [1 -2 0]
