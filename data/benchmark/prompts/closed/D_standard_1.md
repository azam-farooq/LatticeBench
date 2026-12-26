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

### Lattice J789 (drawn cell)
a = 1, r = 0.03
Points: P1 (0, 0, 0); P2 (0, 0, 0.25); P3 (0, 0, 1); P4 (0, 1, 0); P5 (0, 1, 0.25); P6 (0, 1, 1); P7 (0.25, 0, 0.5); P8 (0.25, 0.25, 0.25); P9 (0.25, 0.25, 0.75); P10 (0.25, 0.5, 0.75); P11 (0.25, 1, 0.5); P12 (0.5, 0, 0); P13 (0.5, 0, 1); P14 (0.5, 0.25, 0.25); P15 (0.5, 0.5, 0.25); P16 (0.5, 1, 0); P17 (0.5, 1, 1); P18 (0.75, 0, 0.5); P19 (0.75, 0.25, 0.25); P20 (0.75, 0.25, 0.75); P21 (0.75, 0.5, 0.75); P22 (0.75, 1, 0.5); P23 (1, 0, 0); P24 (1, 0, 0.25); P25 (1, 0, 1); P26 (1, 1, 0); P27 (1, 1, 0.25); P28 (1, 1, 1)
Struts: S1 P1-P2; S2 P1-P7; S3 P1-P8; S4 P1-P12; S5 P2-P3; S6 P2-P7; S7 P2-P8; S8 P2-P9; S9 P3-P9; S10 P3-P13; S11 P4-P5; S12 P4-P11; S13 P4-P15; S14 P4-P16; S15 P5-P6; S16 P5-P10; S17 P5-P11; S18 P5-P15; S19 P6-P17; S20 P7-P8; S21 P7-P9; S22 P7-P13; S23 P7-P14; S24 P7-P18; S25 P8-P9; S26 P8-P12; S27 P8-P15; S28 P9-P10; S29 P9-P13; S30 P9-P20; S31 P10-P13; S32 P10-P14; S33 P10-P15; S34 P10-P21; S35 P11-P17; S36 P11-P22; S37 P12-P14; S38 P12-P15; S39 P12-P19; S40 P12-P23; S41 P13-P18; S42 P13-P20; S43 P13-P21; S44 P13-P25; S45 P14-P15; S46 P14-P18; S47 P14-P21; S48 P15-P19; S49 P15-P21; S50 P15-P26; S51 P15-P27; S52 P16-P26; S53 P17-P22; S54 P17-P28; S55 P18-P19; S56 P18-P20; S57 P18-P23; S58 P18-P24; S59 P19-P20; S60 P19-P23; S61 P19-P24; S62 P20-P21; S63 P20-P24; S64 P20-P25; S65 P21-P27; S66 P22-P26; S67 P22-P27; S68 P23-P24; S69 P24-P25; S70 P26-P27; S71 P27-P28
Marked node: P26. Load axis: x. Marked strut: S48. Directions: A [1 0 0], B [0 0 1], C [0 1 -1], D [1 1 -1]

### Lattice J183 (drawn cell)
a = 1, r = 0.04
Points: P1 (0, 0, 0.75); P2 (0, 0.25, 0.25); P3 (0, 0.75, 0); P4 (0, 0.75, 0.75); P5 (0, 0.75, 1); P6 (0, 1, 0.75); P7 (0.25, 0.25, 0.25); P8 (0.75, 0.25, 0.5); P9 (0.75, 0.5, 0.25); P10 (0.75, 0.5, 0.75); P11 (0.75, 0.75, 0.5); P12 (1, 0, 0.75); P13 (1, 0.25, 0.25); P14 (1, 0.75, 0); P15 (1, 0.75, 0.75); P16 (1, 0.75, 1); P17 (1, 1, 0.75)
Struts: S1 P1-P2; S2 P2-P3; S3 P2-P4; S4 P2-P7; S5 P4-P7; S6 P5-P6; S7 P7-P10; S8 P7-P11; S9 P7-P13; S10 P8-P9; S11 P8-P10; S12 P8-P12; S13 P8-P13; S14 P8-P16; S15 P9-P11; S16 P9-P13; S17 P9-P14; S18 P9-P17; S19 P10-P11; S20 P10-P12; S21 P10-P13; S22 P10-P15; S23 P10-P16; S24 P11-P13; S25 P11-P14; S26 P11-P15; S27 P11-P17; S28 P12-P13; S29 P13-P14; S30 P13-P15; S31 P16-P17
Marked node: P3. Load axis: x. Marked strut: S9. Directions: A [1 0 0], B [0 1 0], C [0 1 1], D [1 1 1]

### Lattice V357 (drawn cell)
a = 1, r = 0.03
Points: P1 (0, 0.25, 0.5); P2 (0, 0.25, 0.75); P3 (0, 0.5, 0.25); P4 (0, 0.75, 0.25); P5 (0.25, 0, 0.5); P6 (0.25, 0, 0.75); P7 (0.25, 0.5, 0); P8 (0.25, 0.5, 1); P9 (0.25, 0.75, 0); P10 (0.25, 0.75, 1); P11 (0.25, 1, 0.5); P12 (0.25, 1, 0.75); P13 (0.5, 0, 0.25); P14 (0.5, 0.25, 0); P15 (0.5, 0.25, 1); P16 (0.5, 1, 0.25); P17 (0.75, 0, 0.25); P18 (0.75, 0.25, 0); P19 (0.75, 0.25, 1); P20 (0.75, 1, 0.25); P21 (1, 0.25, 0.5); P22 (1, 0.25, 0.75); P23 (1, 0.5, 0.25); P24 (1, 0.75, 0.25)
Struts: S1 P1-P8; S2 P2-P4; S3 P2-P10; S4 P3-P11; S5 P4-P12; S6 P5-P15; S7 P6-P17; S8 P6-P19; S9 P7-P16; S10 P8-P11; S11 P9-P18; S12 P9-P20; S13 P10-P19; S14 P12-P20; S15 P13-P21; S16 P14-P23; S17 P15-P21; S18 P16-P23; S19 P17-P22; S20 P18-P24; S21 P22-P24
Marked node: P15. Load axis: y. Marked strut: S2. Directions: A [0 1 1], B [0 1 -1], C [1 1 1], D [1 1 -1]

### Lattice H721 (drawn cell)
a = 1, r = 0.04
Points: P1 (0, 0, 0.25); P2 (0, 0, 0.75); P3 (0, 0.25, 0); P4 (0, 0.25, 1); P5 (0, 0.75, 0); P6 (0, 0.75, 0.25); P7 (0, 0.75, 0.5); P8 (0, 0.75, 0.75); P9 (0, 0.75, 1); P10 (0, 1, 0.25); P11 (0, 1, 0.75); P12 (0.25, 0, 0); P13 (0.25, 0, 0.25); P14 (0.25, 0, 1); P15 (0.25, 1, 0); P16 (0.25, 1, 0.25); P17 (0.25, 1, 1); P18 (0.5, 0, 0.25); P19 (0.5, 0.75, 0.25); P20 (0.5, 1, 0.25); P21 (0.75, 0, 0); P22 (0.75, 0, 0.25); P23 (0.75, 0, 1); P24 (0.75, 0.25, 0); P25 (0.75, 0.25, 1); P26 (0.75, 0.5, 0); P27 (0.75, 0.5, 0.25); P28 (0.75, 0.5, 1); P29 (0.75, 0.75, 0); P30 (0.75, 0.75, 0.5); P31 (0.75, 0.75, 1); P32 (0.75, 1, 0); P33 (0.75, 1, 0.25); P34 (0.75, 1, 1); P35 (1, 0, 0.25); P36 (1, 0, 0.75); P37 (1, 0.25, 0); P38 (1, 0.25, 1); P39 (1, 0.75, 0); P40 (1, 0.75, 0.25); P41 (1, 0.75, 0.5); P42 (1, 0.75, 0.75); P43 (1, 0.75, 1); P44 (1, 1, 0.25); P45 (1, 1, 0.75)
Struts: S1 P1-P3; S2 P1-P12; S3 P1-P13; S4 P2-P4; S5 P2-P14; S6 P3-P12; S7 P3-P13; S8 P4-P14; S9 P5-P10; S10 P5-P15; S11 P5-P16; S12 P6-P7; S13 P7-P20; S14 P8-P9; S15 P8-P11; S16 P8-P16; S17 P8-P17; S18 P9-P11; S19 P9-P17; S20 P10-P15; S21 P10-P16; S22 P11-P17; S23 P12-P13; S24 P13-P24; S25 P15-P16; S26 P18-P22; S27 P18-P26; S28 P19-P20; S29 P19-P26; S30 P19-P27; S31 P19-P29; S32 P19-P30; S33 P19-P33; S34 P20-P29; S35 P20-P30; S36 P20-P33; S37 P21-P24; S38 P21-P35; S39 P21-P37; S40 P23-P25; S41 P23-P36; S42 P23-P38; S43 P24-P35; S44 P24-P37; S45 P25-P36; S46 P25-P38; S47 P25-P42; S48 P26-P27; S49 P26-P29; S50 P26-P40; S51 P27-P29; S52 P27-P30; S53 P27-P40; S54 P27-P41; S55 P28-P31; S56 P28-P41; S57 P29-P33; S58 P29-P40; S59 P30-P33; S60 P30-P40; S61 P30-P41; S62 P32-P39; S63 P32-P44; S64 P33-P40; S65 P33-P41; S66 P34-P42; S67 P34-P43; S68 P34-P45; S69 P35-P37; S70 P36-P38; S71 P39-P44; S72 P40-P41; S73 P42-P43; S74 P42-P45; S75 P43-P45
Marked node: P13. Load axis: x. Marked strut: S64. Directions: A [1 0 0], B [1 -1 0], C [1 1 -1], D [1 -1 -1]

### Lattice F619 (drawn cell)
a = 1, r = 0.03
Points: P1 (0, 0, 0.5); P2 (0, 0.5, 0); P3 (0, 0.5, 0.5); P4 (0, 0.5, 1); P5 (0, 1, 0.5); P6 (0.5, 0, 0); P7 (0.5, 0, 0.5); P8 (0.5, 0, 1); P9 (0.5, 0.5, 0); P10 (0.5, 0.5, 1); P11 (0.5, 1, 0); P12 (0.5, 1, 0.5); P13 (0.5, 1, 1); P14 (1, 0, 0.5); P15 (1, 0.5, 0); P16 (1, 0.5, 0.5); P17 (1, 0.5, 1); P18 (1, 1, 0.5)
Struts: S1 P1-P2; S2 P1-P3; S3 P1-P6; S4 P2-P9; S5 P2-P11; S6 P3-P5; S7 P3-P9; S8 P3-P12; S9 P4-P5; S10 P4-P10; S11 P4-P13; S12 P5-P11; S13 P6-P7; S14 P6-P15; S15 P7-P8; S16 P7-P9; S17 P7-P16; S18 P8-P14; S19 P8-P17; S20 P9-P15; S21 P10-P12; S22 P10-P16; S23 P10-P17; S24 P11-P12; S25 P12-P13; S26 P13-P18; S27 P14-P15; S28 P14-P16; S29 P16-P18; S30 P17-P18
Marked node: P8. Load axis: z. Marked strut: S24. Directions: A [1 1 0], B [0 1 1], C [1 1 -1], D [1 -1 -1]
