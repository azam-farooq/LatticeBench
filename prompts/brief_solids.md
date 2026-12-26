# LatticeBench: questions about periodic solids with curved surfaces

Below you find descriptions of several solids. Answer the same five questions about each one. The solids are unrelated to each other.

## How a solid is described

- The cell is a cube with edge a. It is repeated without gaps along x, y and z, so the solid is infinite.
- F is a function of X, Y, Z, with X = 2 pi x / a, Y = 2 pi y / a and Z = 2 pi z / a. A product such as sin(X)cos(Y) is written without a sign.
- The solid fills all points that satisfy the given condition; the rest is void.

## The questions (always about the infinite structure)

1. VOLUME: the volume fraction of the solid in percent. An error of up to 3 percentage points counts as correct.
2. SOLIDNETS: the number of separate networks that the solid consists of. Two solid regions belong to one network if a path inside the solid joins them.
3. VOIDNETS: the same number for the void.
4. SYMMETRY: a cube has 48 symmetry operations (24 rotations, and 24 that include a reflection or an inversion). How many of them map the solid onto itself if a translation may be added to each of them?
5. SWAP: can the solid be mapped exactly onto the void by some combination of rotation, reflection, inversion and translation? Answer "yes" or "no".

## The answers

Write one line of JSON for each solid and nothing else:

{"id": "Q123", "ans": [VOLUME, SOLIDNETS, VOIDNETS, SYMMETRY, "SWAP"], "conf": [5 numbers]}

"conf" holds, for each answer, the probability in percent (0 to 100) that it is right. Answer every question of every solid, also where you have to guess; show doubt in "conf", not by leaving a gap.
