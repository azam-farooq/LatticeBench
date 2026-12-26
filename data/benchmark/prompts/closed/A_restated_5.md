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

### Lattice M703 (drawn cell)
a = 2.4 mm, r = 0.144 mm
Points: P1 (1.2, 0, 1.2); P2 (0, 0, 0); P3 (0, 2.4, 0); P4 (2.4, 0, 0); P5 (1.8, 0.6, 1.8); P6 (2.4, 0, 2.4); P7 (1.8, 1.8, 0.6); P8 (0.6, 0.6, 0.6); P9 (0, 2.4, 2.4); P10 (2.4, 1.2, 1.2); P11 (0, 1.2, 1.2); P12 (0.6, 1.8, 1.8); P13 (2.4, 2.4, 2.4); P14 (1.2, 1.2, 2.4); P15 (2.4, 2.4, 0); P16 (1.2, 2.4, 1.2); P17 (0, 0, 2.4); P18 (1.2, 1.2, 0)
Struts: S1 P11-P2; S2 P14-P5; S3 P1-P8; S4 P10-P4; S5 P5-P10; S6 P6-P5; S7 P7-P16; S8 P18-P8; S9 P11-P12; S10 P15-P7; S11 P14-P17; S12 P6-P10; S13 P9-P14; S14 P17-P11; S15 P18-P2; S16 P3-P18; S17 P9-P11; S18 P9-P12; S19 P10-P7; S20 P15-P10; S21 P16-P12; S22 P8-P2; S23 P18-P15; S24 P7-P18; S25 P13-P14; S26 P14-P6; S27 P1-P5; S28 P11-P8; S29 P10-P13; S30 P18-P4; S31 P3-P11; S32 P14-P12
Marked node: P14. Load axis: z. Marked strut: S2. Directions: A [0 1 1], B [1 1 0], C [1 -1 0], D [0 1 -1]

### Lattice V940 (drawn cell)
a = 480 um, r = 24 um
Points: P1 (360, 480, 0); P2 (480, 480, 360); P3 (0, 480, 360); P4 (240, 240, 480); P5 (360, 0, 480); P6 (0, 0, 360); P7 (240, 0, 240); P8 (0, 360, 0); P9 (480, 0, 360); P10 (360, 480, 480); P11 (480, 360, 0); P12 (0, 240, 240); P13 (360, 0, 0); P14 (0, 360, 480); P15 (240, 240, 0); P16 (240, 480, 240); P17 (480, 240, 240); P18 (480, 360, 480)
Struts: S1 P13-P15; S2 P11-P17; S3 P17-P13; S4 P9-P4; S5 P3-P16; S6 P5-P4; S7 P18-P2; S8 P16-P14; S9 P9-P17; S10 P8-P16; S11 P13-P7; S12 P9-P5; S13 P6-P4; S14 P11-P1; S15 P12-P6; S16 P15-P8; S17 P8-P12; S18 P4-P14; S19 P17-P1; S20 P1-P16; S21 P10-P2; S22 P7-P6; S23 P18-P10; S24 P14-P3
Marked node: P4. Load axis: y. Marked strut: S1. Directions: A [1 0 1], B [1 0 -1], C [1 0 0], D [1 1 1]

### Lattice M667 (drawn cell)
a = 640 um, r = 25.6 um
Points: P1 (160, 0, 160); P2 (320, 0, 160); P3 (160, 320, 0); P4 (160, 640, 160); P5 (160, 160, 0); P6 (480, 480, 0); P7 (160, 640, 320); P8 (480, 0, 480); P9 (640, 160, 160); P10 (480, 640, 480); P11 (480, 480, 640); P12 (0, 480, 480); P13 (0, 160, 160); P14 (160, 0, 320); P15 (640, 480, 0); P16 (0, 320, 160); P17 (0, 480, 640); P18 (640, 480, 480); P19 (320, 480, 320); P20 (160, 160, 640); P21 (160, 320, 640); P22 (640, 320, 160); P23 (640, 480, 640); P24 (320, 640, 160)
Struts: S1 P18-P9; S2 P8-P9; S3 P19-P21; S4 P12-P20; S5 P15-P24; S6 P14-P21; S7 P19-P23; S8 P22-P19; S9 P13-P12; S10 P12-P4; S11 P16-P14; S12 P3-P2; S13 P8-P20; S14 P22-P2; S15 P6-P4; S16 P6-P5; S17 P9-P6; S18 P20-P11; S19 P1-P8; S20 P7-P17; S21 P4-P10
Marked node: P6. Load axis: z. Marked strut: S11. Directions: A [1 1 1], B [0 1 0], C [1 -1 0], D [1 -1 -1]

### Lattice Q358 (drawn cell)
a = 8.8 mm, r = 0.528 mm
Points: P1 (6.6, 0, 4.4); P2 (4.4, 2.2, 8.8); P3 (4.4, 0, 6.6); P4 (0, 6.6, 4.4); P5 (8.8, 4.4, 6.6); P6 (4.4, 6.6, 0); P7 (0, 2.2, 4.4); P8 (0, 4.4, 2.2); P9 (2.2, 8.8, 4.4); P10 (2.2, 4.4, 0); P11 (8.8, 2.2, 4.4); P12 (4.4, 8.8, 2.2); P13 (6.6, 4.4, 8.8); P14 (4.4, 2.2, 0); P15 (4.4, 0, 2.2); P16 (4.4, 6.6, 8.8); P17 (8.8, 4.4, 2.2); P18 (2.2, 4.4, 8.8); P19 (0, 4.4, 6.6); P20 (6.6, 8.8, 4.4); P21 (6.6, 4.4, 0); P22 (8.8, 6.6, 4.4); P23 (4.4, 8.8, 6.6); P24 (2.2, 0, 4.4)
Struts: S1 P23-P9; S2 P17-P22; S3 P24-P3; S4 P19-P7; S5 P4-P19; S6 P5-P13; S7 P8-P10; S8 P14-P15; S9 P16-P18; S10 P22-P20; S11 P8-P4; S12 P9-P12; S13 P7-P24; S14 P3-P1; S15 P23-P20; S16 P13-P2; S17 P5-P11; S18 P15-P1; S19 P12-P6; S20 P2-P3; S21 P16-P13; S22 P15-P24; S23 P2-P18; S24 P23-P16; S25 P21-P14; S26 P10-P6; S27 P17-P11; S28 P9-P4; S29 P6-P21; S30 P17-P21; S31 P5-P22; S32 P19-P18; S33 P7-P8; S34 P20-P12; S35 P10-P14; S36 P11-P1
Marked node: P2. Load axis: x. Marked strut: S5. Directions: A [0 0 1], B [2 0 1], C [1 1 1], D [0 1 1]

### Lattice F981 (drawn cell)
a = 4.8 mm, r = 0.144 mm
Points: P1 (3.6, 1.2, 2.4); P2 (4.8, 0, 2.4); P3 (0, 0, 0); P4 (0, 4.8, 2.4); P5 (0, 4.8, 4.8); P6 (3.6, 1.2, 1.2); P7 (1.2, 2.4, 1.2); P8 (3.6, 4.8, 0); P9 (3.6, 4.8, 4.8); P10 (4.8, 0, 4.8); P11 (2.4, 4.8, 3.6); P12 (4.8, 4.8, 4.8); P13 (3.6, 0, 0); P14 (2.4, 0, 1.2); P15 (3.6, 0, 4.8); P16 (2.4, 0, 3.6); P17 (4.8, 0, 0); P18 (2.4, 4.8, 1.2); P19 (3.6, 1.2, 3.6); P20 (3.6, 2.4, 2.4); P21 (1.2, 2.4, 3.6); P22 (0, 0, 2.4); P23 (4.8, 4.8, 2.4); P24 (0, 4.8, 0); P25 (4.8, 4.8, 0); P26 (1.2, 1.2, 3.6); P27 (0, 0, 4.8); P28 (1.2, 1.2, 1.2)
Struts: S1 P16-P26; S2 P20-P9; S3 P18-P8; S4 P6-P28; S5 P10-P15; S6 P20-P1; S7 P26-P22; S8 P9-P5; S9 P11-P18; S10 P21-P1; S11 P28-P7; S12 P4-P24; S13 P25-P20; S14 P21-P20; S15 P18-P25; S16 P20-P19; S17 P20-P6; S18 P13-P14; S19 P12-P23; S20 P26-P28; S21 P7-P8; S22 P28-P22; S23 P24-P8; S24 P7-P22; S25 P3-P22; S26 P6-P2; S27 P11-P4; S28 P6-P14; S29 P20-P8; S30 P14-P1; S31 P7-P20; S32 P19-P26; S33 P13-P28; S34 P22-P27; S35 P2-P17; S36 P14-P17; S37 P1-P16; S38 P15-P27; S39 P25-P23; S40 P21-P26; S41 P26-P15; S42 P22-P14; S43 P20-P12; S44 P22-P16; S45 P21-P9; S46 P14-P28; S47 P9-P12; S48 P15-P19; S49 P6-P17; S50 P26-P27; S51 P7-P1; S52 P1-P2; S53 P13-P17; S54 P19-P2; S55 P22-P21; S56 P16-P15; S57 P10-P2; S58 P6-P13; S59 P4-P5; S60 P10-P16; S61 P7-P21; S62 P20-P2; S63 P12-P11; S64 P13-P3; S65 P10-P19; S66 P16-P14; S67 P28-P3; S68 P4-P18; S69 P19-P16; S70 P9-P11; S71 P8-P25
Marked node: P25. Load axis: z. Marked strut: S17. Directions: A [1 1 -1], B [0 0 1], C [1 0 0], D [1 1 0]

### Lattice F489 (drawn cell)
a = 240 um, r = 12 um
Points: P1 (240, 0, 240); P2 (0, 240, 0); P3 (0, 0, 240); P4 (240, 240, 240); P5 (240, 0, 0); P6 (0, 0, 0); P7 (240, 240, 0); P8 (0, 240, 240)
Struts: S1 P4-P1; S2 P7-P5; S3 P5-P1; S4 P4-P8; S5 P2-P6; S6 P7-P2; S7 P2-P8; S8 P7-P4; S9 P5-P6; S10 P3-P6; S11 P1-P3; S12 P3-P8
Marked node: P8. Load axis: z. Marked strut: S3. Directions: A [0 0 1], B [1 0 -1], C [1 0 2], D [1 1 1]
