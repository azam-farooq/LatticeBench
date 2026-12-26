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

### Lattice H700 (drawn cell)
a = 2.4 mm, r = 0.12 mm
Points: P1 (1.8, 0, 1.2); P2 (2.4, 1.8, 1.2); P3 (1.2, 2.4, 1.8); P4 (2.4, 0.6, 1.2); P5 (2.4, 1.2, 1.8); P6 (0, 1.8, 1.2); P7 (1.8, 1.2, 0); P8 (2.4, 1.2, 0.6); P9 (1.2, 0, 0.6); P10 (1.2, 0.6, 0); P11 (0.6, 1.2, 2.4); P12 (0.6, 1.2, 0); P13 (0.6, 2.4, 1.2); P14 (1.2, 0, 1.8); P15 (0, 0.6, 1.2); P16 (1.2, 0.6, 2.4); P17 (0.6, 0, 1.2); P18 (1.8, 2.4, 1.2); P19 (0, 1.2, 0.6); P20 (0, 1.2, 1.8); P21 (1.2, 1.8, 0); P22 (1.2, 1.8, 2.4); P23 (1.2, 2.4, 0.6); P24 (1.8, 1.2, 2.4)
Struts: S1 P2-P8; S2 P1-P4; S3 P9-P17; S4 P7-P21; S5 P18-P23; S6 P21-P12; S7 P12-P7; S8 P3-P13; S9 P15-P17; S10 P1-P9; S11 P22-P24; S12 P19-P15; S13 P24-P11; S14 P8-P4; S15 P7-P8; S16 P6-P13; S17 P10-P9; S18 P22-P11; S19 P20-P11; S20 P18-P2; S21 P11-P16; S22 P5-P8; S23 P5-P4; S24 P24-P5; S25 P17-P14; S26 P20-P15; S27 P10-P7; S28 P23-P21; S29 P12-P10; S30 P22-P3; S31 P14-P1; S32 P18-P3; S33 P6-P19; S34 P19-P20; S35 P6-P20; S36 P23-P13; S37 P12-P19; S38 P14-P16; S39 P5-P2; S40 P16-P24
Marked node: P10. Load axis: y. Marked strut: S28. Directions: A [0 1 0], B [1 0 1], C [1 -1 1], D [0 1 1]

### Lattice W380 (drawn cell)
a = 2.4 mm, r = 0.096 mm
Points: P1 (0.6, 0.6, 0); P2 (1.8, 0, 2.4); P3 (1.8, 1.8, 2.4); P4 (1.8, 0, 0); P5 (0.6, 1.2, 0.6); P6 (1.8, 2.4, 2.4); P7 (0, 1.8, 0); P8 (2.4, 1.8, 0); P9 (1.8, 1.8, 0); P10 (1.8, 1.2, 0.6); P11 (0.6, 0.6, 2.4); P12 (1.8, 2.4, 0); P13 (1.2, 0.6, 0.6); P14 (0, 1.8, 2.4); P15 (0.6, 0.6, 1.8); P16 (1.2, 1.8, 0.6); P17 (2.4, 1.8, 2.4)
Struts: S1 P4-P1; S2 P9-P1; S3 P16-P5; S4 P4-P13; S5 P15-P3; S6 P15-P11; S7 P5-P1; S8 P1-P15; S9 P14-P11; S10 P12-P5; S11 P8-P12; S12 P16-P12; S13 P11-P2; S14 P10-P16; S15 P13-P5; S16 P10-P13; S17 P1-P16; S18 P16-P7; S19 P1-P13; S20 P16-P15; S21 P5-P7; S22 P10-P4; S23 P7-P1; S24 P10-P9; S25 P1-P10; S26 P10-P15; S27 P8-P13; S28 P16-P9; S29 P6-P17; S30 P3-P11; S31 P8-P10
Marked node: P14. Load axis: z. Marked strut: S8. Directions: A [0 0 1], B [1 1 0], C [0 1 0], D [1 1 -1]

### Lattice K778 (drawn cell)
a = 240 um, r = 14.4 um
Points: P1 (0, 240, 0); P2 (0, 0, 240); P3 (120, 120, 0); P4 (60, 60, 180); P5 (240, 120, 120); P6 (120, 120, 240); P7 (180, 180, 180); P8 (60, 180, 60); P9 (240, 240, 240); P10 (240, 0, 0); P11 (120, 0, 120); P12 (120, 240, 120); P13 (180, 60, 60); P14 (0, 120, 120)
Struts: S1 P12-P8; S2 P7-P12; S3 P5-P13; S4 P4-P11; S5 P13-P3; S6 P4-P14; S7 P4-P2; S8 P7-P5; S9 P7-P9; S10 P10-P13; S11 P6-P4; S12 P13-P11; S13 P8-P3; S14 P14-P8; S15 P7-P6; S16 P1-P8
Marked node: P4. Load axis: z. Marked strut: S4. Directions: A [1 1 0], B [1 -1 0], C [0 1 -1], D [0 1 1]

### Lattice V242 (drawn cell)
a = 6.4 mm, r = 0.192 mm
Points: P1 (1.6, 6.4, 3.2); P2 (4.8, 3.2, 0); P3 (1.6, 3.2, 0); P4 (0, 4.8, 3.2); P5 (6.4, 1.6, 3.2); P6 (3.2, 6.4, 4.8); P7 (0, 3.2, 4.8); P8 (3.2, 3.2, 6.4); P9 (3.2, 0, 4.8); P10 (6.4, 6.4, 3.2); P11 (0, 6.4, 3.2); P12 (6.4, 3.2, 1.6); P13 (6.4, 3.2, 0); P14 (3.2, 6.4, 6.4); P15 (3.2, 0, 3.2); P16 (3.2, 6.4, 0); P17 (6.4, 3.2, 6.4); P18 (6.4, 4.8, 3.2); P19 (3.2, 0, 0); P20 (1.6, 0, 3.2); P21 (3.2, 3.2, 0); P22 (3.2, 4.8, 0); P23 (6.4, 3.2, 4.8); P24 (3.2, 1.6, 6.4); P25 (0, 3.2, 1.6); P26 (3.2, 0, 6.4); P27 (0, 0, 3.2); P28 (3.2, 6.4, 3.2); P29 (4.8, 6.4, 3.2); P30 (0, 3.2, 3.2); P31 (0, 1.6, 3.2); P32 (4.8, 0, 3.2); P33 (4.8, 3.2, 6.4); P34 (0, 3.2, 0); P35 (3.2, 1.6, 0); P36 (0, 3.2, 6.4); P37 (3.2, 6.4, 1.6); P38 (6.4, 0, 3.2); P39 (6.4, 3.2, 3.2); P40 (3.2, 0, 1.6); P41 (3.2, 4.8, 6.4); P42 (1.6, 3.2, 6.4)
Struts: S1 P30-P35; S2 P7-P30; S3 P23-P39; S4 P3-P4; S5 P2-P40; S6 P25-P30; S7 P32-P8; S8 P18-P16; S9 P19-P40; S10 P27-P3; S11 P38-P5; S12 P12-P15; S13 P27-P31; S14 P37-P18; S15 P9-P26; S16 P41-P39; S17 P28-P29; S18 P28-P23; S19 P20-P21; S20 P24-P30; S21 P19-P31; S22 P4-P16; S23 P8-P1; S24 P5-P33; S25 P34-P40; S26 P26-P31; S27 P9-P36; S28 P21-P35; S29 P28-P12; S30 P11-P4; S31 P22-P1; S32 P15-P7; S33 P29-P8; S34 P17-P6; S35 P18-P14; S36 P2-P38; S37 P11-P3; S38 P20-P15; S39 P42-P11; S40 P7-P24; S41 P12-P32; S42 P41-P8; S43 P31-P9; S44 P22-P21; S45 P2-P13; S46 P21-P1; S47 P17-P33; S48 P39-P22; S49 P7-P1; S50 P39-P12; S51 P24-P8; S52 P6-P36; S53 P16-P37; S54 P21-P32; S55 P13-P40; S56 P13-P37; S57 P33-P10; S58 P38-P33; S59 P7-P28; S60 P24-P32; S61 P24-P39; S62 P42-P36; S63 P15-P32; S64 P10-P18; S65 P28-P1; S66 P6-P42; S67 P15-P25; S68 P12-P22; S69 P3-P34; S70 P6-P14; S71 P5-P26; S72 P30-P22
Marked node: P33. Load axis: z. Marked strut: S49. Directions: A [1 -1 1], B [0 0 1], C [1 0 1], D [1 -1 0]

### Lattice M139 (drawn cell)
a = 4.8 mm, r = 0.096 mm
Points: P1 (4.8, 0, 4.8); P2 (4.8, 4.8, 0); P3 (0, 0, 4.8); P4 (2.4, 4.8, 2.4); P5 (2.4, 2.4, 4.8); P6 (4.8, 4.8, 4.8); P7 (4.8, 2.4, 2.4); P8 (0, 4.8, 4.8); P9 (2.4, 2.4, 0); P10 (0, 2.4, 2.4); P11 (0, 0, 0); P12 (2.4, 0, 2.4); P13 (4.8, 0, 0); P14 (0, 4.8, 0)
Struts: S1 P5-P6; S2 P9-P13; S3 P7-P13; S4 P12-P3; S5 P2-P7; S6 P9-P11; S7 P6-P4; S8 P4-P14; S9 P10-P3; S10 P3-P5; S11 P2-P4; S12 P1-P12; S13 P10-P14; S14 P8-P5; S15 P10-P11; S16 P1-P5; S17 P8-P10; S18 P4-P8; S19 P7-P1; S20 P11-P12; S21 P12-P13; S22 P7-P6; S23 P9-P2; S24 P14-P9
Marked node: P14. Load axis: x. Marked strut: S11. Directions: A [0 1 -1], B [1 1 1], C [2 0 -1], D [0 1 0]
