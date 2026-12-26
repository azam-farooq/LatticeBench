# LatticeBench: numbers for periodic strut lattices

Below you find descriptions of several lattices. Answer the same three questions about each one. The lattices are unrelated to each other.

## How a lattice is described

- The cell is a cube with edge a. It is repeated without gaps along x, y and z, so the lattice is infinite.
- All struts are straight, solid and round, have the same radius r and consist of the same elastic material with a Poisson's ratio of 0.3.
- "drawn cell": the list shows everything that can be seen in one closed cell, including what lies on its faces, edges and corners. When the cell is repeated, points that coincide are one node, and struts that coincide are one strut.
- Coordinates, a and r of one lattice share one unit of length.
- Each description ends with the objects that the questions refer to: a load axis and a marked strut.

## The questions (always about the infinite lattice)

All joints are welded, and the struts behave as slender elastic beams. The radius of all struts is scaled so that the relative density is 1 %, that is, the summed volume of the distinct struts of a cell is one hundredth of the cell volume, ignoring overlap at the nodes. The load is a uniaxial stress along the load axis; the sides are free to move.

1. MODULUS: the effective Young's modulus along the load axis, in millionths of the Young's modulus of the solid. An error of up to 10 % counts as correct.
2. POISSON: minus the strain along the next axis divided by the strain along the load axis. The next axis is y if the load axis is x, z if it is y, and x if it is z. An error of up to 0.05 counts as correct.
3. SHARE: the marked strut is removed together with all its periodic copies, and the other struts keep their radius. How many percent of MODULUS are left? An error of up to 5 percentage points counts as correct.

## The answers

Write one line of JSON for each lattice and nothing else:

{"id": "K123", "ans": [MODULUS, POISSON, SHARE], "conf": [3 numbers]}

"conf" holds, for each answer, the probability in percent (0 to 100) that it is right. Answer every question of every lattice, also where you have to guess; show doubt in "conf", not by leaving a gap.
