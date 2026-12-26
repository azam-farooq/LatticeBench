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

### Lattice K623 (offset list)
a = 240 um, r = 12 um
Nodes: N1 (0, 60, 120); N2 (0, 120, 0); N3 (180, 180, 0); N4 (120, 60, 0); N5 (120, 180, 120); N6 (0, 180, 180)
Struts: S1 N5-N6(0,0,0); S2 N4-N6(0,0,-1); S3 N2-N1(0,0,0); S4 N3-N5(0,0,0); S5 N1-N6(0,-1,0); S6 N3-N4(0,1,0); S7 N2-N6(0,0,-1); S8 N1-N3(-1,-1,0); S9 N6-N4(0,1,1); S10 N1-N3(-1,-1,1); S11 N2-N4(0,0,0); S12 N6-N3(-1,0,1); S13 N5-N2(1,0,0); S14 N2-N5(0,0,0); S15 N3-N2(1,0,0)
Marked node: N1. Load axis: y. Marked strut: S5. Directions: A [1 0 -1], B [1 1 1], C [1 0 1], D [0 0 1]

### Lattice F913 (offset list)
a = 9.6 mm, r = 0.192 mm
Nodes: N1 (4.8, 7.2, 2.4); N2 (7.2, 0, 7.2); N3 (0, 2.4, 2.4); N4 (2.4, 4.8, 2.4); N5 (4.8, 4.8, 4.8); N6 (7.2, 7.2, 4.8); N7 (2.4, 4.8, 7.2); N8 (0, 4.8, 0); N9 (7.2, 0, 2.4); N10 (7.2, 4.8, 7.2); N11 (7.2, 2.4, 0); N12 (2.4, 0, 2.4)
Struts: S1 N9-N1(0,-1,0); S2 N5-N6(0,0,0); S3 N5-N9(0,0,0); S4 N2-N10(0,0,0); S5 N8-N9(-1,1,0); S6 N2-N6(0,-1,0); S7 N8-N4(0,0,0); S8 N1-N5(0,0,0); S9 N4-N6(-1,0,0); S10 N7-N4(0,0,1); S11 N3-N12(0,0,0); S12 N9-N12(1,0,0); S13 N7-N5(0,0,0); S14 N3-N9(-1,0,0); S15 N9-N12(0,0,0); S16 N11-N10(0,0,-1); S17 N4-N5(0,0,0); S18 N4-N7(0,0,0); S19 N10-N1(0,0,1); S20 N11-N2(0,0,-1); S21 N6-N10(0,0,0); S22 N3-N8(0,0,0); S23 N8-N11(-1,0,0); S24 N6-N1(0,0,0); S25 N8-N7(0,0,-1); S26 N3-N10(-1,0,0); S27 N2-N10(0,-1,0); S28 N11-N4(0,0,0); S29 N1-N12(0,1,0); S30 N11-N3(1,0,0)
Marked node: N2. Load axis: z. Marked strut: S29. Directions: A [1 -1 -1], B [1 -1 0], C [1 -1 1], D [0 1 0]

### Lattice H458 (offset list)
a = 2.4 mm, r = 0.12 mm
Nodes: N1 (1.8, 1.8, 0.6); N2 (1.2, 0.6, 1.2); N3 (1.8, 1.8, 1.8); N4 (0.6, 1.2, 0); N5 (0.6, 0, 0); N6 (0, 0.6, 1.2)
Struts: S1 N6-N1(-1,-1,0); S2 N2-N1(0,0,0); S3 N5-N1(-1,-1,0); S4 N5-N4(0,0,0); S5 N6-N4(0,0,1); S6 N6-N5(0,0,0); S7 N3-N6(1,1,0); S8 N6-N2(-1,0,0); S9 N1-N3(0,0,-1); S10 N3-N5(0,1,1); S11 N2-N4(0,0,1); S12 N4-N1(-1,0,0); S13 N3-N4(0,0,1); S14 N3-N2(0,0,0); S15 N2-N5(0,0,0)
Marked node: N2. Load axis: y. Marked strut: S4. Directions: A [1 1 1], B [1 -1 1], C [1 -1 0], D [1 0 0]

### Lattice K567 (offset list)
a = 240 um, r = 4.8 um
Nodes: N1 (60, 120, 0); N2 (60, 0, 0); N3 (60, 0, 120); N4 (180, 120, 120); N5 (180, 0, 120); N6 (60, 180, 0); N7 (0, 120, 60); N8 (60, 60, 60); N9 (180, 120, 180); N10 (120, 60, 180); N11 (60, 120, 120); N12 (120, 120, 180); N13 (120, 120, 0); N14 (180, 180, 120); N15 (0, 60, 120); N16 (120, 0, 180)
Struts: S1 N11-N16(0,0,0); S2 N6-N11(0,0,-1); S3 N3-N16(0,0,0); S4 N15-N4(-1,0,0); S5 N12-N10(0,0,0); S6 N9-N4(0,0,0); S7 N4-N13(0,0,0); S8 N10-N13(0,0,1); S9 N2-N3(0,0,-1); S10 N3-N7(0,0,0); S11 N14-N8(0,0,0); S12 N6-N13(0,0,0); S13 N14-N7(1,0,0); S14 N10-N16(0,0,0); S15 N14-N4(0,0,0); S16 N14-N5(0,1,0); S17 N7-N8(0,0,0); S18 N16-N11(0,-1,0); S19 N1-N16(0,1,-1); S20 N5-N11(1,-1,0); S21 N11-N4(-1,0,0); S22 N4-N7(1,0,0); S23 N12-N2(0,0,1); S24 N11-N2(0,1,0); S25 N1-N3(0,0,-1); S26 N1-N9(-1,0,-1); S27 N14-N6(0,0,0); S28 N5-N4(0,0,0); S29 N9-N3(1,0,0); S30 N15-N6(0,0,1); S31 N6-N2(0,1,0); S32 N15-N9(-1,0,0); S33 N7-N15(0,0,0); S34 N14-N11(0,0,0); S35 N13-N8(0,0,0); S36 N11-N3(0,0,0); S37 N8-N4(0,0,0); S38 N7-N6(0,0,0); S39 N10-N9(0,0,0); S40 N1-N2(0,0,0); S41 N1-N7(0,0,0); S42 N13-N3(0,0,0); S43 N10-N11(0,0,0); S44 N5-N3(0,0,0); S45 N3-N4(0,0,0); S46 N9-N14(0,0,0); S47 N5-N12(0,0,0); S48 N11-N1(0,0,0); S49 N1-N8(0,0,0); S50 N1-N15(0,0,-1); S51 N4-N16(0,1,0); S52 N14-N6(1,0,1); S53 N13-N2(0,0,0); S54 N1-N13(0,0,0); S55 N6-N1(0,0,0); S56 N9-N5(0,0,0)
Marked node: N6. Load axis: z. Marked strut: S24. Directions: A [0 0 1], B [1 -1 1], C [0 1 0], D [1 1 1]

### Lattice T417 (offset list)
a = 3.2 mm, r = 0.096 mm
Nodes: N1 (0, 2.4, 0); N2 (2.4, 1.6, 1.6); N3 (1.6, 0, 0.8); N4 (0, 1.6, 0); N5 (0, 1.6, 2.4); N6 (0, 0.8, 0); N7 (1.6, 1.6, 1.6); N8 (1.6, 0, 0); N9 (2.4, 0, 0); N10 (1.6, 2.4, 1.6); N11 (1.6, 0, 1.6); N12 (0.8, 0, 0); N13 (0.8, 1.6, 1.6); N14 (0, 0, 0); N15 (1.6, 0.8, 1.6); N16 (0, 1.6, 0.8); N17 (1.6, 0, 2.4); N18 (0, 1.6, 1.6)
Struts: S1 N8-N13(0,-1,0); S2 N7-N1(0,0,0); S3 N7-N6(1,0,1); S4 N13-N1(0,0,0); S5 N9-N5(1,-1,-1); S6 N8-N13(0,0,0); S7 N7-N13(0,0,0); S8 N3-N13(0,0,0); S9 N1-N4(0,0,0); S10 N14-N15(-1,0,0); S11 N4-N17(0,1,-1); S12 N11-N16(0,0,0); S13 N12-N18(0,-1,0); S14 N10-N14(0,1,1); S15 N17-N4(0,0,1); S16 N15-N16(1,0,0); S17 N8-N17(0,0,-1); S18 N6-N7(-1,0,0); S19 N18-N9(-1,1,0); S20 N14-N12(0,0,0); S21 N3-N8(0,0,0); S22 N11-N5(0,-1,0); S23 N6-N7(0,0,-1); S24 N4-N17(-1,1,-1); S25 N15-N9(0,0,1); S26 N7-N1(1,0,0); S27 N11-N5(1,-1,0); S28 N18-N12(0,0,1); S29 N18-N12(0,0,0); S30 N1-N17(0,1,-1); S31 N13-N8(0,0,1); S32 N12-N10(0,-1,0); S33 N3-N4(0,0,0); S34 N15-N11(0,0,0); S35 N17-N2(0,-1,0); S36 N10-N11(0,1,0); S37 N8-N2(0,0,-1); S38 N6-N2(-1,0,-1); S39 N6-N4(0,0,0); S40 N3-N4(1,0,0); S41 N14-N10(0,-1,0); S42 N18-N16(0,0,0); S43 N1-N7(0,0,-1); S44 N9-N14(1,0,0); S45 N9-N18(1,0,-1); S46 N18-N5(0,0,0); S47 N14-N15(-1,0,-1); S48 N2-N8(0,1,0); S49 N14-N10(-1,-1,0); S50 N8-N2(0,-1,-1); S51 N18-N9(-1,1,1); S52 N7-N2(0,0,0); S53 N3-N4(1,-1,0); S54 N11-N16(1,0,0); S55 N11-N5(0,0,0); S56 N11-N16(1,-1,0); S57 N14-N15(0,0,-1); S58 N16-N12(0,0,0); S59 N10-N5(0,0,0); S60 N6-N3(-1,0,0)
Marked node: N13. Load axis: y. Marked strut: S25. Directions: A [1 1 0], B [1 0 -1], C [1 1 -1], D [0 1 0]
