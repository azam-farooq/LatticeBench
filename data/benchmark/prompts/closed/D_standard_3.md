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

### Lattice B938 (drawn cell)
a = 1, r = 0.03
Points: P1 (0, 0, 0.25); P2 (0, 0.25, 0); P3 (0, 0.25, 0.25); P4 (0, 0.25, 1); P5 (0, 0.75, 0.75); P6 (0, 1, 0.25); P7 (0.25, 0, 0); P8 (0.25, 0, 0.25); P9 (0.25, 0, 1); P10 (0.25, 0.25, 0); P11 (0.25, 0.25, 1); P12 (0.25, 0.5, 0.5); P13 (0.25, 1, 0); P14 (0.25, 1, 0.25); P15 (0.25, 1, 1); P16 (0.5, 0.25, 0.5); P17 (0.5, 0.5, 0.25); P18 (0.75, 0, 0.75); P19 (0.75, 0.75, 0); P20 (0.75, 0.75, 1); P21 (0.75, 1, 0.75); P22 (1, 0, 0.25); P23 (1, 0.25, 0); P24 (1, 0.25, 0.25); P25 (1, 0.25, 1); P26 (1, 0.75, 0.75); P27 (1, 1, 0.25)
Struts: S1 P1-P2; S2 P1-P7; S3 P2-P7; S4 P3-P5; S5 P3-P8; S6 P3-P10; S7 P4-P9; S8 P4-P12; S9 P5-P11; S10 P5-P14; S11 P6-P12; S12 P6-P13; S13 P8-P10; S14 P8-P18; S15 P9-P16; S16 P10-P19; S17 P11-P18; S18 P11-P20; S19 P12-P15; S20 P12-P16; S21 P12-P17; S22 P13-P17; S23 P14-P19; S24 P14-P21; S25 P16-P17; S26 P16-P22; S27 P16-P25; S28 P17-P23; S29 P17-P27; S30 P18-P24; S31 P19-P24; S32 P20-P21; S33 P20-P26; S34 P21-P26; S35 P22-P23; S36 P24-P26
Marked node: P26. Load axis: x. Marked strut: S22. Directions: A [1 0 1], B [1 -1 0], C [1 1 1], D [1 -1 1]

### Lattice B680 (drawn cell)
a = 1, r = 0.03
Points: P1 (0, 0, 0.5); P2 (0, 0.25, 0.5); P3 (0, 0.5, 0); P4 (0, 0.5, 0.25); P5 (0, 0.5, 0.5); P6 (0, 0.5, 0.75); P7 (0, 0.5, 1); P8 (0, 0.75, 0.5); P9 (0, 1, 0.5); P10 (0.25, 0, 0.5); P11 (0.25, 0.5, 0); P12 (0.25, 0.5, 1); P13 (0.25, 1, 0.5); P14 (0.5, 0, 0); P15 (0.5, 0, 0.25); P16 (0.5, 0, 0.5); P17 (0.5, 0, 0.75); P18 (0.5, 0, 1); P19 (0.5, 0.25, 0); P20 (0.5, 0.25, 1); P21 (0.5, 0.5, 0); P22 (0.5, 0.5, 1); P23 (0.5, 0.75, 0); P24 (0.5, 0.75, 1); P25 (0.5, 1, 0); P26 (0.5, 1, 0.25); P27 (0.5, 1, 0.5); P28 (0.5, 1, 0.75); P29 (0.5, 1, 1); P30 (0.75, 0, 0.5); P31 (0.75, 0.5, 0); P32 (0.75, 0.5, 1); P33 (0.75, 1, 0.5); P34 (1, 0, 0.5); P35 (1, 0.25, 0.5); P36 (1, 0.5, 0); P37 (1, 0.5, 0.25); P38 (1, 0.5, 0.5); P39 (1, 0.5, 0.75); P40 (1, 0.5, 1); P41 (1, 0.75, 0.5); P42 (1, 1, 0.5)
Struts: S1 P1-P10; S2 P1-P19; S3 P2-P5; S4 P2-P21; S5 P3-P4; S6 P3-P10; S7 P4-P14; S8 P4-P23; S9 P4-P25; S10 P5-P8; S11 P5-P15; S12 P5-P17; S13 P5-P26; S14 P6-P7; S15 P6-P10; S16 P6-P18; S17 P7-P10; S18 P7-P13; S19 P8-P12; S20 P8-P21; S21 P8-P22; S22 P8-P26; S23 P9-P13; S24 P9-P23; S25 P9-P24; S26 P11-P16; S27 P11-P21; S28 P12-P16; S29 P12-P17; S30 P12-P22; S31 P12-P27; S32 P13-P24; S33 P14-P19; S34 P15-P16; S35 P16-P17; S36 P16-P31; S37 P17-P35; S38 P17-P38; S39 P18-P20; S40 P18-P39; S41 P19-P30; S42 P19-P34; S43 P20-P34; S44 P20-P39; S45 P21-P31; S46 P21-P35; S47 P22-P32; S48 P22-P35; S49 P22-P41; S50 P23-P25; S51 P24-P29; S52 P24-P42; S53 P25-P37; S54 P26-P27; S55 P26-P31; S56 P26-P38; S57 P27-P28; S58 P27-P31; S59 P27-P32; S60 P28-P38; S61 P29-P39; S62 P30-P34; S63 P30-P36; S64 P31-P35; S65 P33-P36; S66 P33-P37; S67 P33-P40; S68 P33-P42; S69 P35-P38; S70 P36-P37; S71 P38-P41; S72 P39-P40
Marked node: P39. Load axis: x. Marked strut: S55. Directions: A [1 0 0], B [1 0 1], C [0 1 -1], D [1 -1 1]

### Lattice Q452 (drawn cell)
a = 1, r = 0.05
Points: P1 (0, 0, 0.25); P2 (0, 0.25, 0); P3 (0, 0.25, 1); P4 (0, 0.5, 0.5); P5 (0, 1, 0.25); P6 (0.25, 0, 0); P7 (0.25, 0, 1); P8 (0.25, 1, 0); P9 (0.25, 1, 1); P10 (0.5, 0, 0.5); P11 (0.5, 0.5, 0); P12 (0.5, 0.5, 1); P13 (0.5, 1, 0.5); P14 (1, 0, 0.25); P15 (1, 0.25, 0); P16 (1, 0.25, 1); P17 (1, 0.5, 0.5); P18 (1, 1, 0.25)
Struts: S1 P1-P2; S2 P1-P6; S3 P2-P6; S4 P3-P4; S5 P3-P7; S6 P3-P10; S7 P4-P5; S8 P4-P8; S9 P4-P9; S10 P5-P8; S11 P7-P10; S12 P8-P11; S13 P9-P12; S14 P9-P13; S15 P10-P14; S16 P10-P16; S17 P11-P14; S18 P11-P15; S19 P11-P18; S20 P12-P16; S21 P13-P18; S22 P14-P15; S23 P16-P17; S24 P17-P18
Marked node: P10. Load axis: z. Marked strut: S14. Directions: A [1 0 0], B [1 1 0], C [1 -1 0], D [1 1 1]

### Lattice R205 (drawn cell)
a = 1, r = 0.03
Points: P1 (0, 0, 0); P2 (0, 0, 1); P3 (0, 0.25, 0.25); P4 (0, 0.5, 0.5); P5 (0, 0.75, 0.75); P6 (0, 1, 0); P7 (0, 1, 1); P8 (0.25, 0, 0.75); P9 (0.25, 0.75, 0); P10 (0.25, 0.75, 1); P11 (0.25, 1, 0.75); P12 (0.5, 0, 0.5); P13 (0.5, 0.5, 0); P14 (0.5, 0.5, 1); P15 (0.5, 1, 0.5); P16 (0.75, 0, 0.25); P17 (0.75, 0.25, 0); P18 (0.75, 0.25, 1); P19 (0.75, 1, 0.25); P20 (1, 0, 0); P21 (1, 0, 1); P22 (1, 0.25, 0.25); P23 (1, 0.5, 0.5); P24 (1, 0.75, 0.75); P25 (1, 1, 0); P26 (1, 1, 1)
Struts: S1 P1-P3; S2 P1-P12; S3 P1-P13; S4 P2-P4; S5 P2-P8; S6 P2-P14; S7 P3-P4; S8 P3-P13; S9 P4-P5; S10 P4-P6; S11 P4-P8; S12 P4-P11; S13 P5-P7; S14 P5-P14; S15 P6-P9; S16 P6-P15; S17 P7-P10; S18 P7-P11; S19 P8-P12; S20 P9-P13; S21 P9-P15; S22 P10-P14; S23 P10-P15; S24 P11-P15; S25 P12-P16; S26 P12-P17; S27 P12-P18; S28 P12-P21; S29 P13-P17; S30 P13-P22; S31 P13-P25; S32 P14-P18; S33 P14-P24; S34 P14-P26; S35 P15-P19; S36 P15-P26; S37 P16-P20; S38 P16-P23; S39 P17-P20; S40 P18-P21; S41 P19-P23; S42 P19-P25; S43 P20-P22; S44 P21-P23; S45 P22-P23; S46 P23-P24; S47 P23-P25; S48 P24-P26
Marked node: P17. Load axis: z. Marked strut: S1. Directions: A [0 1 0], B [1 0 1], C [1 0 -1], D [1 1 -1]

### Lattice B659 (drawn cell)
a = 1, r = 0.02
Points: P1 (0, 0, 0.5); P2 (0, 0.5, 0); P3 (0, 0.5, 0.5); P4 (0, 0.5, 1); P5 (0, 1, 0.5); P6 (0.25, 0.5, 0.75); P7 (0.25, 0.75, 0.5); P8 (0.5, 0, 0); P9 (0.5, 0, 0.5); P10 (0.5, 0, 1); P11 (0.5, 0.25, 0.25); P12 (0.5, 0.5, 0); P13 (0.5, 0.5, 1); P14 (0.5, 0.75, 0.75); P15 (0.5, 1, 0); P16 (0.5, 1, 0.5); P17 (0.5, 1, 1); P18 (0.75, 0.25, 0.5); P19 (0.75, 0.5, 0.25); P20 (1, 0, 0.5); P21 (1, 0.5, 0); P22 (1, 0.5, 0.5); P23 (1, 0.5, 1); P24 (1, 1, 0.5)
Struts: S1 P1-P9; S2 P2-P3; S3 P3-P4; S4 P3-P6; S5 P3-P11; S6 P4-P6; S7 P5-P7; S8 P5-P16; S9 P6-P7; S10 P6-P9; S11 P6-P14; S12 P7-P12; S13 P7-P14; S14 P7-P16; S15 P8-P11; S16 P8-P12; S17 P9-P18; S18 P9-P20; S19 P10-P13; S20 P11-P12; S21 P11-P18; S22 P11-P19; S23 P12-P15; S24 P13-P14; S25 P13-P17; S26 P13-P18; S27 P14-P17; S28 P14-P22; S29 P16-P19; S30 P16-P24; S31 P18-P19; S32 P18-P20; S33 P19-P21; S34 P19-P22; S35 P21-P22; S36 P22-P23
Marked node: P4. Load axis: x. Marked strut: S15. Directions: A [0 0 1], B [0 1 1], C [1 1 1], D [1 -1 -1]
