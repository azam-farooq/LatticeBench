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

### Lattice B912 (drawn cell)
a = 1, r = 0.06
Points: P1 (0, 0, 0); P2 (0, 0, 1); P3 (0, 0.25, 0.25); P4 (0, 0.25, 0.5); P5 (0, 0.25, 0.75); P6 (0, 0.5, 0.25); P7 (0, 0.5, 0.75); P8 (0.25, 0, 0.5); P9 (0.25, 0.25, 0.25); P10 (0.25, 0.25, 0.75); P11 (0.25, 0.5, 0.25); P12 (0.25, 0.5, 0.75); P13 (0.25, 0.75, 0); P14 (0.25, 0.75, 1); P15 (0.25, 1, 0.5); P16 (0.5, 0.25, 0.25); P17 (0.5, 0.25, 0.75); P18 (0.75, 0.5, 0.25); P19 (0.75, 0.5, 0.75); P20 (1, 0, 0); P21 (1, 0, 1); P22 (1, 0.25, 0.25); P23 (1, 0.25, 0.5); P24 (1, 0.25, 0.75); P25 (1, 0.5, 0.25); P26 (1, 0.5, 0.75); P27 (1, 1, 0); P28 (1, 1, 1)
Struts: S1 P1-P4; S2 P2-P4; S3 P3-P8; S4 P3-P9; S5 P3-P13; S6 P4-P6; S7 P4-P7; S8 P4-P11; S9 P4-P12; S10 P5-P8; S11 P5-P10; S12 P5-P14; S13 P6-P7; S14 P6-P11; S15 P7-P12; S16 P8-P9; S17 P8-P10; S18 P8-P16; S19 P8-P17; S20 P9-P10; S21 P9-P16; S22 P10-P17; S23 P11-P12; S24 P11-P18; S25 P12-P19; S26 P13-P15; S27 P14-P15; S28 P16-P17; S29 P16-P22; S30 P17-P24; S31 P18-P23; S32 P18-P25; S33 P18-P27; S34 P19-P23; S35 P19-P26; S36 P19-P28; S37 P20-P23; S38 P21-P23; S39 P23-P25; S40 P23-P26; S41 P25-P26
Marked node: P27. Load axis: x. Marked strut: S17. Directions: A [1 0 0], B [1 0 1], C [0 1 -1], D [1 -1 -1]

### Lattice W421 (drawn cell)
a = 1, r = 0.02
Points: P1 (0, 0, 0.5); P2 (0, 0.25, 0.75); P3 (0, 0.5, 0); P4 (0, 0.5, 0.5); P5 (0, 0.5, 1); P6 (0, 1, 0.5); P7 (0.25, 0.25, 0.75); P8 (0.25, 0.5, 0.25); P9 (0.25, 0.75, 0.5); P10 (0.5, 0, 0.5); P11 (0.5, 0, 0.75); P12 (0.5, 0.25, 0); P13 (0.5, 0.25, 0.75); P14 (0.5, 0.25, 1); P15 (0.5, 0.5, 0); P16 (0.5, 0.5, 0.5); P17 (0.5, 0.5, 1); P18 (0.5, 0.75, 0.25); P19 (0.5, 1, 0.5); P20 (0.5, 1, 0.75); P21 (0.75, 0, 0.5); P22 (0.75, 0.5, 0); P23 (0.75, 0.5, 1); P24 (0.75, 1, 0.5); P25 (1, 0, 0.5); P26 (1, 0.25, 0.75); P27 (1, 0.5, 0); P28 (1, 0.5, 0.5); P29 (1, 0.5, 1); P30 (1, 1, 0.5)
Struts: S1 P1-P4; S2 P1-P10; S3 P1-P11; S4 P1-P13; S5 P2-P4; S6 P2-P7; S7 P2-P16; S8 P3-P12; S9 P3-P15; S10 P4-P5; S11 P4-P10; S12 P4-P12; S13 P4-P16; S14 P4-P17; S15 P4-P18; S16 P4-P20; S17 P5-P13; S18 P5-P14; S19 P5-P17; S20 P6-P19; S21 P6-P20; S22 P7-P11; S23 P7-P13; S24 P7-P14; S25 P7-P16; S26 P8-P10; S27 P8-P12; S28 P8-P15; S29 P8-P18; S30 P8-P21; S31 P9-P17; S32 P9-P18; S33 P9-P19; S34 P9-P20; S35 P9-P23; S36 P10-P11; S37 P10-P12; S38 P10-P21; S39 P10-P26; S40 P11-P21; S41 P12-P15; S42 P12-P22; S43 P14-P17; S44 P14-P23; S45 P15-P16; S46 P15-P18; S47 P15-P22; S48 P16-P19; S49 P16-P21; S50 P16-P23; S51 P16-P26; S52 P16-P27; S53 P16-P30; S54 P17-P20; S55 P17-P23; S56 P17-P26; S57 P18-P19; S58 P18-P22; S59 P18-P24; S60 P19-P20; S61 P19-P24; S62 P20-P24; S63 P21-P22; S64 P21-P25; S65 P22-P27; S66 P23-P24; S67 P23-P29; S68 P24-P30; S69 P25-P28; S70 P26-P28; S71 P28-P29
Marked node: P22. Load axis: z. Marked strut: S52. Directions: A [1 0 0], B [0 0 1], C [1 1 -1], D [1 -1 1]

### Lattice R659 (drawn cell)
a = 1, r = 0.04
Points: P1 (0, 0.25, 0); P2 (0, 0.25, 0.25); P3 (0, 0.25, 0.5); P4 (0, 0.25, 1); P5 (0, 0.5, 0.75); P6 (0, 0.75, 0.25); P7 (0.25, 0, 0.75); P8 (0.25, 0.25, 0); P9 (0.25, 0.25, 0.5); P10 (0.25, 0.25, 1); P11 (0.25, 0.5, 0.75); P12 (0.25, 0.75, 0.5); P13 (0.25, 1, 0.75); P14 (0.5, 0, 0.25); P15 (0.5, 0.25, 0.25); P16 (0.5, 0.5, 0.5); P17 (0.5, 0.75, 0.25); P18 (0.5, 1, 0.25); P19 (0.75, 0, 0); P20 (0.75, 0, 0.5); P21 (0.75, 0, 0.75); P22 (0.75, 0, 1); P23 (0.75, 0.5, 0.75); P24 (0.75, 0.75, 0); P25 (0.75, 0.75, 0.5); P26 (0.75, 0.75, 1); P27 (0.75, 1, 0); P28 (0.75, 1, 0.5); P29 (0.75, 1, 0.75); P30 (0.75, 1, 1); P31 (1, 0.25, 0); P32 (1, 0.25, 0.25); P33 (1, 0.25, 0.5); P34 (1, 0.25, 1); P35 (1, 0.5, 0.75); P36 (1, 0.75, 0.25)
Struts: S1 P1-P2; S2 P1-P16; S3 P2-P3; S4 P2-P7; S5 P2-P9; S6 P2-P11; S7 P2-P16; S8 P3-P6; S9 P3-P11; S10 P3-P12; S11 P4-P9; S12 P4-P11; S13 P4-P12; S14 P5-P12; S15 P6-P8; S16 P6-P13; S17 P7-P9; S18 P7-P10; S19 P7-P16; S20 P7-P20; S21 P8-P12; S22 P8-P14; S23 P8-P15; S24 P8-P17; S25 P8-P20; S26 P8-P24; S27 P9-P15; S28 P9-P16; S29 P10-P11; S30 P10-P26; S31 P11-P12; S32 P11-P16; S33 P11-P21; S34 P11-P26; S35 P12-P15; S36 P12-P17; S37 P12-P18; S38 P12-P23; S39 P12-P26; S40 P12-P27; S41 P12-P28; S42 P13-P26; S43 P13-P28; S44 P14-P31; S45 P15-P31; S46 P15-P32; S47 P16-P17; S48 P16-P25; S49 P16-P29; S50 P16-P30; S51 P16-P36; S52 P17-P24; S53 P17-P27; S54 P17-P28; S55 P17-P29; S56 P17-P32; S57 P19-P32; S58 P20-P21; S59 P21-P22; S60 P21-P23; S61 P21-P34; S62 P22-P23; S63 P22-P35; S64 P23-P25; S65 P23-P26; S66 P24-P36; S67 P25-P27; S68 P25-P29; S69 P25-P36; S70 P26-P33; S71 P26-P35; S72 P28-P29; S73 P29-P30; S74 P29-P36; S75 P31-P32; S76 P32-P33; S77 P33-P36
Marked node: P1. Load axis: x. Marked strut: S69. Directions: A [1 0 0], B [1 1 0], C [1 1 1], D [1 -1 1]

### Lattice H106 (drawn cell)
a = 1, r = 0.05
Points: P1 (0, 0.25, 0.5); P2 (0, 0.75, 0.5); P3 (0.25, 0.5, 0); P4 (0.25, 0.5, 1); P5 (0.5, 0, 0.25); P6 (0.5, 0, 0.75); P7 (0.5, 1, 0.25); P8 (0.5, 1, 0.75); P9 (0.75, 0.5, 0); P10 (0.75, 0.5, 1); P11 (1, 0.25, 0.5); P12 (1, 0.75, 0.5)
Struts: S1 P1-P2; S2 P1-P4; S3 P1-P6; S4 P2-P3; S5 P2-P8; S6 P3-P5; S7 P3-P9; S8 P4-P6; S9 P4-P10; S10 P5-P6; S11 P5-P11; S12 P7-P8; S13 P7-P9; S14 P7-P12; S15 P8-P10; S16 P9-P12; S17 P10-P11; S18 P11-P12
Marked node: P8. Load axis: x. Marked strut: S7. Directions: A [0 0 1], B [1 0 -1], C [1 1 -1], D [1 -1 1]

### Lattice J608 (drawn cell)
a = 1, r = 0.04
Points: P1 (0, 0.25, 0.75); P2 (0, 0.5, 0.25); P3 (0, 0.75, 0.25); P4 (0, 0.75, 0.5); P5 (0.25, 0, 0); P6 (0.25, 0, 0.75); P7 (0.25, 0, 1); P8 (0.25, 0.25, 0); P9 (0.25, 0.25, 1); P10 (0.25, 0.5, 0.5); P11 (0.25, 1, 0.75); P12 (0.25, 1, 1); P13 (0.5, 0, 0.25); P14 (0.5, 0.75, 0); P15 (0.5, 0.75, 1); P16 (0.5, 1, 0.25); P17 (0.75, 0, 0.25); P18 (0.75, 0.75, 0); P19 (0.75, 0.75, 1); P20 (0.75, 1, 0.25); P21 (1, 0.25, 0.75); P22 (1, 0.5, 0.25); P23 (1, 0.75, 0.25); P24 (1, 0.75, 0.5)
Struts: S1 P1-P3; S2 P2-P5; S3 P3-P8; S4 P3-P11; S5 P4-P12; S6 P6-P17; S7 P7-P10; S8 P8-P17; S9 P8-P18; S10 P9-P19; S11 P10-P13; S12 P10-P15; S13 P11-P19; S14 P11-P20; S15 P13-P22; S16 P14-P22; S17 P15-P24; S18 P16-P24; S19 P17-P21; S20 P19-P21; S21 P21-P23
Marked node: P11. Load axis: y. Marked strut: S16. Directions: A [1 0 0], B [1 0 1], C [1 1 1], D [1 1 -1]
