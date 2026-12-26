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

### Lattice R539 (offset list)
a = 720 um, r = 21.6 um
Nodes: N1 (360, 360, 0); N2 (360, 0, 360); N3 (0, 360, 0); N4 (0, 0, 0); N5 (360, 360, 360); N6 (0, 0, 360)
Struts: S1 N1-N2(0,1,-1); S2 N3-N1(-1,0,0); S3 N6-N5(-1,0,0); S4 N5-N3(0,0,0); S5 N3-N6(0,1,-1); S6 N4-N1(-1,0,0); S7 N1-N4(0,1,0); S8 N6-N3(0,0,0); S9 N3-N1(0,0,0); S10 N2-N5(0,-1,0); S11 N2-N4(1,0,1); S12 N2-N4(0,0,0); S13 N2-N5(0,0,0); S14 N1-N2(0,0,0); S15 N6-N5(0,-1,0); S16 N6-N4(0,0,0); S17 N3-N5(-1,0,-1); S18 N6-N4(0,0,1)
Marked node: N5. Load axis: y. Marked strut: S13. Directions: A [1 -1 1], B [1 -1 -1], C [1 0 1], D [0 1 1]

### Lattice B340 (offset list)
a = 5.6 mm, r = 0.168 mm
Nodes: N1 (4.2, 1.4, 4.2); N2 (0, 2.8, 1.4); N3 (1.4, 2.8, 0); N4 (0, 4.2, 2.8); N5 (1.4, 1.4, 1.4); N6 (2.8, 4.2, 0); N7 (2.8, 1.4, 2.8); N8 (4.2, 0, 0); N9 (0, 0, 4.2); N10 (0, 1.4, 0)
Struts: S1 N9-N6(-1,-1,1); S2 N9-N4(0,-1,0); S3 N7-N10(0,0,1); S4 N3-N7(0,0,0); S5 N2-N4(0,0,0); S6 N4-N5(0,0,0); S7 N7-N10(1,0,0); S8 N2-N6(0,0,0); S9 N1-N10(1,0,1); S10 N8-N7(0,0,-1); S11 N3-N7(0,0,-1); S12 N8-N10(1,0,0); S13 N7-N1(0,0,0); S14 N10-N2(0,0,0); S15 N7-N5(0,0,0); S16 N6-N8(0,1,0); S17 N4-N10(0,1,0); S18 N3-N6(0,0,0); S19 N9-N6(0,-1,1); S20 N10-N6(-1,0,0); S21 N5-N10(0,0,0); S22 N1-N4(1,0,0); S23 N10-N4(0,0,-1); S24 N7-N8(0,0,0); S25 N4-N5(0,1,0); S26 N10-N6(0,-1,0); S27 N10-N3(0,0,0); S28 N6-N2(1,0,0); S29 N10-N9(0,0,-1); S30 N1-N4(1,-1,0)
Marked node: N3. Load axis: z. Marked strut: S14. Directions: A [1 0 1], B [1 -1 1], C [0 1 0], D [1 0 -1]

### Lattice Q116 (offset list)
a = 4.8 mm, r = 0.192 mm
Nodes: N1 (1.2, 1.2, 1.2); N2 (2.4, 1.2, 1.2); N3 (2.4, 3.6, 1.2); N4 (2.4, 3.6, 0); N5 (2.4, 3.6, 2.4); N6 (0, 3.6, 2.4); N7 (1.2, 2.4, 1.2); N8 (2.4, 2.4, 0); N9 (1.2, 0, 2.4); N10 (1.2, 0, 1.2); N11 (3.6, 2.4, 2.4); N12 (3.6, 2.4, 1.2); N13 (2.4, 3.6, 3.6); N14 (0, 2.4, 2.4); N15 (1.2, 3.6, 3.6); N16 (1.2, 2.4, 2.4); N17 (1.2, 3.6, 1.2); N18 (2.4, 2.4, 2.4)
Struts: S1 N13-N15(0,0,0); S2 N12-N4(0,0,0); S3 N10-N14(0,0,0); S4 N2-N8(0,0,0); S5 N10-N9(0,0,0); S6 N5-N13(0,0,0); S7 N8-N7(0,0,0); S8 N12-N11(0,0,0); S9 N18-N1(0,0,0); S10 N3-N4(0,0,0); S11 N2-N11(0,0,0); S12 N2-N12(0,0,0); S13 N16-N6(0,0,0); S14 N3-N11(0,0,0); S15 N5-N15(0,0,0); S16 N16-N17(0,0,0); S17 N17-N5(0,0,0); S18 N16-N13(0,0,0); S19 N12-N8(0,0,0); S20 N11-N18(0,0,0); S21 N8-N1(0,0,0); S22 N7-N3(0,0,0); S23 N14-N16(0,0,0); S24 N2-N7(0,0,0); S25 N18-N2(0,0,0); S26 N10-N5(0,-1,0); S27 N16-N5(0,0,0); S28 N18-N12(0,0,0); S29 N6-N14(0,0,0); S30 N9-N5(0,-1,0); S31 N13-N9(0,1,0); S32 N17-N6(0,0,0); S33 N1-N11(-1,0,0); S34 N15-N14(0,0,0); S35 N10-N13(0,-1,-1); S36 N6-N10(0,1,0); S37 N3-N18(0,0,0); S38 N1-N7(0,0,0); S39 N17-N10(0,1,0); S40 N4-N8(0,0,0); S41 N3-N12(0,0,0); S42 N7-N18(0,0,0); S43 N14-N13(-1,0,0); S44 N1-N4(0,-1,0); S45 N6-N9(0,1,0); S46 N14-N17(0,0,0); S47 N8-N3(0,0,0); S48 N1-N2(0,0,0); S49 N4-N7(0,0,0); S50 N16-N15(0,0,0); S51 N11-N4(0,0,1); S52 N15-N6(0,0,0); S53 N9-N17(0,-1,0); S54 N15-N9(0,1,0)
Marked node: N1. Load axis: y. Marked strut: S16. Directions: A [0 1 -1], B [1 -1 1], C [1 -1 -1], D [0 1 0]

### Lattice R400 (offset list)
a = 720 um, r = 21.6 um
Nodes: N1 (180, 0, 180); N2 (360, 540, 0); N3 (0, 180, 180); N4 (540, 540, 540); N5 (360, 180, 540); N6 (360, 360, 360); N7 (0, 0, 360); N8 (180, 360, 360); N9 (360, 180, 360); N10 (540, 360, 0); N11 (180, 180, 540); N12 (180, 360, 540)
Struts: S1 N8-N4(-1,0,0); S2 N10-N2(0,0,0); S3 N8-N10(-1,0,0); S4 N9-N2(0,-1,0); S5 N4-N10(0,0,1); S6 N5-N3(1,0,1); S7 N11-N10(-1,0,1); S8 N3-N6(-1,0,0); S9 N5-N12(0,0,0); S10 N2-N4(0,0,-1); S11 N2-N11(0,1,-1); S12 N3-N1(0,0,0); S13 N1-N6(0,-1,0); S14 N11-N8(0,0,0); S15 N9-N11(0,0,0); S16 N8-N9(0,0,0); S17 N12-N1(0,1,1); S18 N3-N7(0,0,0); S19 N3-N12(0,0,-1); S20 N12-N7(0,1,0); S21 N4-N9(0,1,0); S22 N1-N7(0,0,0); S23 N6-N7(1,1,0); S24 N12-N6(0,0,0); S25 N2-N8(0,0,0); S26 N5-N1(0,0,1); S27 N10-N9(0,0,0); S28 N6-N5(0,0,0); S29 N4-N11(1,1,0); S30 N7-N5(-1,0,0)
Marked node: N10. Load axis: y. Marked strut: S30. Directions: A [1 -1 -1], B [1 -1 0], C [0 1 1], D [1 1 1]

### Lattice T226 (offset list)
a = 8.8 mm, r = 0.264 mm
Nodes: N1 (0, 4.4, 6.6); N2 (2.2, 4.4, 0); N3 (6.6, 2.2, 0); N4 (0, 0, 4.4); N5 (6.6, 4.4, 4.4); N6 (2.2, 2.2, 0); N7 (4.4, 0, 6.6); N8 (0, 0, 6.6); N9 (4.4, 4.4, 6.6); N10 (4.4, 0, 4.4); N11 (0, 6.6, 0); N12 (4.4, 6.6, 0); N13 (6.6, 4.4, 6.6)
Struts: S1 N10-N3(0,0,1); S2 N11-N12(-1,0,0); S3 N13-N12(0,0,1); S4 N8-N1(0,-1,0); S5 N9-N5(0,0,0); S6 N2-N5(0,0,0); S7 N10-N13(0,-1,0); S8 N7-N2(0,-1,1); S9 N2-N9(0,0,-1); S10 N2-N4(0,1,0); S11 N11-N13(-1,0,-1); S12 N3-N5(0,0,-1); S13 N3-N1(1,0,-1); S14 N7-N8(1,0,0); S15 N5-N4(1,1,0); S16 N5-N10(0,1,0); S17 N2-N6(0,0,0); S18 N4-N13(-1,-1,0); S19 N4-N3(-1,0,1); S20 N3-N11(1,-1,0); S21 N10-N2(0,-1,0); S22 N4-N8(0,0,0); S23 N6-N12(0,0,0); S24 N1-N6(0,0,1); S25 N1-N2(0,0,1); S26 N11-N6(0,0,0); S27 N10-N7(0,0,0); S28 N3-N8(1,0,-1); S29 N2-N8(0,1,-1); S30 N1-N11(0,0,1); S31 N11-N8(0,1,-1); S32 N12-N3(0,1,0); S33 N12-N2(0,0,0); S34 N1-N5(-1,0,0); S35 N7-N3(0,0,1); S36 N6-N9(0,0,-1); S37 N4-N10(-1,0,0); S38 N6-N8(0,0,-1); S39 N6-N3(-1,0,0); S40 N5-N2(1,0,0); S41 N3-N13(0,0,-1); S42 N5-N6(0,0,0); S43 N2-N11(0,0,0); S44 N13-N5(0,0,0); S45 N2-N6(0,1,0); S46 N6-N5(-1,0,0); S47 N6-N3(0,0,0); S48 N9-N12(0,0,1); S49 N12-N7(0,1,-1); S50 N6-N7(0,0,-1); S51 N7-N9(0,-1,0); S52 N9-N3(0,0,1)
Marked node: N6. Load axis: x. Marked strut: S34. Directions: A [0 1 1], B [0 1 0], C [1 -1 -1], D [1 0 0]
