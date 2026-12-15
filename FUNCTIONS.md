# Function library and pipelines

Every transformation link in `knowledge-graph.json` is written as calls to a small set of basic functions, in the spirit of basic Grasshopper components. Each built case can then be read as a short program: 2D prototype → steps → In-Between States → Materialize → built case.

- **Eleven functions in three kinds.** *Collective way* (Divide, AddNode, Connect, Remove, Split, Duplicate, Merge) decides what connects to what; *parameter* (Move, Rotate, Flip) decides where the nodes are; *force* (Load) puts loads in.
- **No CEM step.** Every circle is a state in equilibrium, checked by CEM (Combinatorial Equilibrium Modeling). Signs (+ tension, − compression) and curved shapes are results written on the circle.
- **Five types of collective way**, each a fixed chain (only the nodes and values change): 1 *Subdivide* (Divide → Connect, or Connect alone), 2 *Extend* ((Load or Divide →) AddNode → Connect), 3 *Open* (Split or Divide → Move → Connect), 4 *Reconnect* (Remove → Connect or Merge), 5 *Combine* (Duplicate → Move, Rotate or Flip → Connect or Merge).
- **One function per link**, or one collective-way change of up to three functions in order: Divide → Connect; Connect alone; Split → Move → Connect; Divide → Move → Connect; AddNode → Connect, or Divide → AddNode → Connect (every support: `AddNode(Xg: from X, −Z, to ground) → Connect(X-Xg)`); Remove → Connect or Merge; Duplicate → Move, Rotate or Flip → Connect or Merge. A new Load may come first when it is the reason for the change (Load → AddNode → Connect). One call can act on several objects, separated by `;`.
- **Same template:** the same function with the same parameter names, so equal templates show the family across cases.
- `?` is a value still to fill; `≈` is a measured value. `[intent: type]` marks a step chosen for an architectural reason.
- `on` names the circles a step starts from; `+=` means a circle has a second incoming link. Where parts join, the part that stays in place says `base`; every other part comes in with Merge. Each step has a `why:` line: what it does in that case.
- **Related links** (thin lines) are relations, not steps, e.g. `Flip(XY, loads)` between the basic shapes. **Alternative routes** (dashed links) reach a circle another way and are listed after their pipeline.
- The page's **Copy pipelines for an LLM** button produces this same text for the graph as it currently stands.

```text
# Knowledge Graph pipelines: 2D prototype → transformations → In-Between States → Materialize → built case

Axes and node names: X = span, Y = depth, Z = up (as in Rhino). 2D prototypes are drawn in the XZ plane, so a turn inside the drawing is a rotation about Y. Node names are fixed from the prototypes and kept through every step: apex or tip A, supports or base corners B (left) and C (right). Members are named by their end nodes (AB, AC, BC). Divide numbers its nodes from the first-named end (BC1, BC2 …; BCi = each of them); copies get primes (A′, A″); a ground node takes the name of the node above it with g (Ag).

How a link is written: 1. Three kinds of function. Collective way decides what connects to what; parameter decides where the nodes are; force puts loads in. 2. Every circle is a state in equilibrium, checked by CEM. Signs (+ tension, − compression) and curved shapes are CEM results, written on the circle; they are not a step. 3. There are five types of collective way: 1 Subdivide (Divide → Connect, or Connect alone), 2 Extend ((Load or Divide →) AddNode → Connect), 3 Open (Split or Divide → Move → Connect), 4 Reconnect (Remove → Connect or Merge), 5 Combine (Duplicate → Move, Rotate or Flip → Connect or Merge). A collective-way change is one link made of up to three basic functions in order: Divide → Connect (divide and connect between a top and a bottom, or fan out to one node); Connect alone (close or brace a basic shape); Split → Move → Connect (split a node, move the copies apart and join them, e.g. cut an apex off); Divide → Move → Connect (a new node on a member moves out, with what hangs from it, and is joined, e.g. a tie moved under the roof); AddNode → Connect, or Divide → AddNode → Connect (a new node from the reaction direction, e.g. every support); Remove → Connect or Merge (take members out and tie or join in a new way, e.g. a ring); Duplicate → Move, Rotate or Flip, then Connect or Merge (copies in 3D). A new Load may come first in such a link when it is the reason for the change (Load → AddNode → Connect). Every other link has one function. 4. One call can act on several objects, each with its own values, separated by ;  e.g. Move(A, d1=?; A′, d2=?). 5. A special case is the same function with a special value (Divide n=2 = the middle node; Rotate θ=180°), so equal templates show the family across cases. 6. Order: the symmetric collective way first, then the asymmetry, then what closes it. 7. [intent: type] after a function marks a step chosen for an architectural reason (use, span, light, form, site, construction). 8. Write ? for a value still to fill and ≈ for a measured one; name every number (n=, θ=, d=, s=, F=). 9. Where parts join, the link from the part that stays in place says base (or one function done to it); every other part comes in with Merge. 10. Each link has a note: what this step does in this case. 11. An alternative route (dashed link) reaches the same circle another way; it is a substitute, not a step, and is listed after the pipeline.

## Functions
### Collective way
F1 Divide(member, n): Add new nodes on a member, any number: n − 1 nodes split it into n parts. The first step of most collective-way changes: the new nodes are then connected, moved or loaded.
   1. Pick the member by its end nodes, e.g. BC (or AB, AC for two at once).
   2. Add the nodes BC1 … BC(n−1), numbered from the first-named end (B). BCi means each of them.
   3. Special value: n = 2 gives one node, BC1, the midpoint.
   Grasshopper: Divide Curve. Equilibrium: The new nodes are straight-through joints until they are connected or loaded.
   Values used so far: n: 2 ×3, 8, ? ×3, 3
F2 AddNode(new: from node, direction, d | to ground): Add a node, placed from an existing node along the direction of its reaction force (or another named direction) at distance d, or down to the ground as a support. The Connect that follows gives it its members.
   1. Name the new node and where it starts from, e.g. AddNode(Bg: from B, −Z, to ground) or AddNode(B′: from B, −Z, d=?).
   2. A node on the ground is a support; its name is the node above it with g (Ag).
   3. Several nodes are separated by ;.
   Grasshopper: Point + Vector. Equilibrium: A free node carries nothing until Connect gives it members.
   Values used so far: d: ? ×3
F3 Connect(path; path …): Add members between existing nodes. It closes a basic shape (^ → triangle), braces one (a rectangle along the bottom or with a diagonal), fans nodes out to one node, ties a loop, or joins new nodes and copies.
   1. Write each path as node names joined by -, e.g. A-BC1 or B-C.
   2. ring: a, b, c … closes the path back to its first node (a loop, as in Khudi Bari and Sendai).
   3. Several paths are separated by ;. A support is added first with AddNode(… to ground), then connected.
   Grasshopper: Line / Polyline (closed). Equilibrium: A new member is a new load path: in CEM a path from a loaded node to a support is a trail; a member between two trails is a deviation edge.
F4 Remove(members): Delete members (or nodes with their members). Usually followed by Connect, which puts back what the structure needs in a new way.
   1. Pick the members by their end nodes (e.g. BC) or by a short name (cross ties).
   2. Delete them; a node left with no members is deleted too.
   Grasshopper: Cull. Equilibrium: The structure may become a mechanism until the Connect that follows.
F5 Split(node, k): Turn one node into k nodes at the same place, so they can move apart. Each member stays with one copy or is copied to each. Split → Move → Connect truncates a shape or makes a branch.
   1. Pick the node and name the copies: A′, A″ (a copy that a later step uses can get its own name, e.g. T).
   2. Say which members each copy keeps: a member goes with one copy, or is copied to each. The note of the link says it for that case.
   3. The Move that follows says where each copy goes; a Connect after it joins them (P1 → T1: the top becomes a short member).
   Grasshopper: Duplicate point. Equilibrium: The copies no longer pass force between them until a member joins them or each has its own support.
   Values used so far: k: 2 ×4
F6 Duplicate(part, n): Make copies of a part (or of the whole diagram), n in all with the original. The parameter function after it places them: Move for a row (an array), Rotate for copies around an axis, Flip for a mirror image.
   1. Name the part (default: everything) and n.
   2. The copies get primes: A′, A″ … for the nodes of each copy.
   3. Then Move, Rotate or Flip places them; Connect or Merge joins them when they should act together.
   Grasshopper: Duplicate (Copy). Equilibrium: Copies side by side work independently until they are joined; nodes that land on each other become one.
   Values used so far: n: 2 ×9, 6, ? ×7, 7, 13
F7 Merge(part: a=A, b=B): Put several subsystems together into one structure: place a part so its named nodes land on the target nodes, then make each pair one node. Unlike Connect, which adds members, Merge joins whole parts.
   1. Name the part, then pairs part node = target node, e.g. Merge(T2: A1=A1, A2=A2).
   2. One pair moves the part; two pairs move, turn and scale it.
   3. Each pair becomes one node; loads and forces at it add up.
   4. The link from the part that stays in place is written base. Several parts come in on their own links.
   Grasshopper: Orient (2 points) + Combine & Clean. Equilibrium: Forces add at the merged nodes, and where two systems share nodes the signs can alternate.
   Values used so far: A: A · KB6: ?: ? · ?: ? ×2 · T2: A1: A1 · A2: A2 · T1′: B: B · C: C, B′ ×2, C′, last · MA2: C: lens end B · MA2′: C: lens end C · KB7: ?: ? · B: B′ · BCi: BCi′ · SP4e: feet: wall corners · IG2: B: first · SP1b row: side: ? · SP1c row: side: ? · SP1c row′: side: ?
### Parameter
F8 Move(nodes, vector, d): Translate chosen nodes; the members attached to them follow. Making a member longer is Move of its end node along it; making a shape wider or flatter is Move of its nodes.
   1. Pick the nodes.
   2. Give the direction and distance (e.g. −X, d=?), or along a member (along AC, d=?).
   3. Several nodes with their own values are separated by ;.
   Grasshopper: Move. Equilibrium: Member directions change, so forces change and a sign can flip.
   Values used so far: d: ? ×26 · d1: ? · d2: ?
F9 Rotate(part, axis, θ, gravity): Turn the diagram, or the part named first, about an axis by θ. After Duplicate it places copies around the axis.
   1. Pick what turns (default: everything), the axis and θ.
   2. Loads turn with the shape; write gravity when they stay vertical.
   Grasshopper: Rotate / Rotate Axis. Equilibrium: Kept when the loads turn too; with gravity a sign can flip.
   Values used so far: θ: 90° ×3, +?, −?, 60°, ? ×2, ±?
F10 Flip(part, plane, loads): Reflect the diagram, or a part, in a plane (a mirror image). After Duplicate it gives a mirrored copy. Write loads when the loads turn with it.
   1. Pick the part and the plane, e.g. XY (the horizontal plane).
   2. Without loads the loads keep their direction, so every sign flips (Hooke: an arch becomes a cable). With loads they reflect too, and signs stay.
   Grasshopper: Mirror. Equilibrium: With the loads reflected signs stay; with the loads kept every member changes sign.
### Force
F11 Load(nodes, F, direction): Add or change a load at nodes. An extra load on one side is how asymmetry enters.
   1. Pick the node(s), e.g. C or roof nodes.
   2. Write the size F = ? and the direction (−Z = down).
   Grasshopper: Vector (CEM load). Equilibrium: The form follows the loads: a funicular curve, a tilted column.
   Values used so far: F: ? ×8, 0 ×2
Materialize: from the last diagram to the built case (material, sections, joints). Not a geometric function.

## Millau Viaduct, 2004
P2 = Triangular tent   # 2D prototype · signs: AB +, AC +, BC −
HS1 = Divide(BC, n=2) → AddNode(BC1g: from BC1, −Z, to ground) → Connect(A-BC1-BC1g) on P2   # Umbrella
      why: Divide BC at its midpoint BC1, add a support below it and connect the apex A through BC1 down to it: the mast.
MI1a = Divide(BC, n=?; mast, n=?) → Connect(BCi-mast i) on HS1   # Stays in
      why: Divide the deck and the mast and stay each deck node from a mast node, the outer ones highest: a cable fan. The loads are still at B and C, so the new stays carry nothing yet (0).
MI1 = Load(BCi, F=?, −Z) on MI1a   # Cable fan
      why: Load every deck node: each stay carries its part of the deck up to the mast.
MI2 = Move(mast foot, −Z, d=?) on MI1   # Tall pylon
      why: The mast foot moves down: the pylon gets longer below the deck — a tall pier.
MI3 = Duplicate(n=7) → Move(X, d=?) → Merge(C=B′) on MI2   # Seven pylons
      why: Seven copies of the pylon along the deck; each deck end lands on the next one (C = B′), so the deck is continuous.
CASE = Materialize on MI3   # Millau Viaduct, 2004

## HSBC Main Building, 1985
P2 = Triangular tent   # 2D prototype · signs: AB +, AC +, BC −
HS1 = Divide(BC, n=2) → AddNode(BC1g: from BC1, −Z, to ground) → Connect(A-BC1-BC1g) on P2   # Umbrella
      why: Divide BC at its midpoint BC1, add a support below it and connect the apex A through BC1 down to it: the mast.
HS2 = Duplicate(n=2) → Move(X, d=?) → Merge(C=B′) on HS1   # Twin umbrellas
      why: Two umbrellas side by side; the corner between them becomes one node (C = B′).
HS3 = AddNode(Bh: from B, −Z, d=?; Ch: from C, −Z, d=?; C′h: from C′, −Z, d=?) → Connect(B-Bh; C-Ch; C′-C′h) on HS2   # Hung floors
      why: Add a node below each base corner (B, the shared corner C = B′, and C′), in the direction of its reaction, and connect it: the hangers that carry the floors.
HS5 = Move(mast feet, −Z, to ground) on HS3   # Masts to ground
      why: Make the masts longer, down to the ground: one full-height bay.
HS5b = Duplicate(hat truss, n=?) → Move(−Z, d=?) → Merge(masts) on HS5   # Hats on every tier
      why: Copy the hat truss down to every tier; the copies share the masts. The hangers still run the full height.
HS5c = Remove(hangers between tiers) on HS5b   # Separate tiers
      why: Cut the hangers at each tier: every tier now hangs from its own hat truss and carries only its own floors.
HS6 = Move(hat apexes, +Z, d=?) on HS5c   # Stacked tiers
      why: Raise the apex of every hat truss: a taller hat is steeper, so its members carry the hung floors with less force.
HS7 = Duplicate(n=?) → Move(Y, d=?) → Connect(ties: zero force) on HS6   # Bays in depth
      why: Copies of the stacked tiers side by side, joined by ties that carry no force (0): the building in depth.
CASE = Materialize on HS7   # HSBC Main Building, 1985

## Serpentine Gallery Pavilion, 2002
SP1 = Two-bar strut   # 2D prototype · signs: AB −, AC −
P1 = Connect(B-C) on SP1   # Triangular arch · signs: AB −, AC −, BC +
      why: Close the ^ with a member between its feet: the two struts push their supports outward, so B–C is a tie (+) — the triangular arch P1.
SP1b = Move(A, −X, d=?) on SP1   # Variant b (leaning ^)
      why: The apex A moves sideways towards B: one bar steep, one shallow. Both bars stay in compression.
SP1c = Move(A, −X, d=?) on SP1   # Variant c (strut + tie)
      why: The apex A moves further, past the support B: the bars lie on one side, so one stays a strut (−) and the other becomes a tie (+).
KB2 = Duplicate(P1, n=2) → Rotate(Z, θ=90°) → Merge(A=A) on P1   # Crossed triangles
      why: A copy of P1 turned 90° about the vertical axis through the apex, sharing the apex: two triangles crossed at 90°, four legs.
SP4d = Move(A, −Z, d=?) on KB2   # Flat crossed frames
      why: The apex comes down until the crossed frames are almost flat, so they fit within the depth of the roof.
SP4e = AddNode(Bg, Cg, B′g, C′g: from each corner, −Z, to ground) → Connect(B-Bg; C-Cg; B′-B′g; C′-C′g) on SP4d   # Crossed frames
      why: The crossed frames stand on four legs: add a ground node under each corner, in the direction of its reaction, and connect it. These are the roof frames; in SP5 their legs land on the wall corners.
SP5 = Merge(SP4e: feet=wall corners) on SP4e   # Folded lattice box
      why: The crossed roof frames land with their feet on the corners of the four facades, which constrain them.
SP5 += Duplicate(n=?) → Move(X, d<w) → Merge(SP1b row: side=?) on SP1b
      why: A row of type b makes another facade and lands on its side of the square plan, corner to corner.
SP5 += Duplicate(n=?) → Move(X, d<w) → Merge(SP1c row: side=?; SP1c row′: side=?) on SP1c
      why: Rows of type c make the last two facades; each lands on its side, corner to corner. (Four facades from three types: one type is used twice. Fill which.)
SP5 += Duplicate(n=?) → Move(X, d<w) → base on SP1
      why: A row of the basic ^ (type a), spaced closer than its width so the copies overlap: the first facade. It stays in place (base); the other facades and the roof frames merge onto it.
CASE = Materialize on SP5   # Serpentine Gallery Pavilion, 2002

## Khudi Bari, 2020
SP1 = Two-bar strut   # 2D prototype · signs: AB −, AC −
P1 = Connect(B-C) on SP1   # Triangular arch · signs: AB −, AC −, BC +
      why: Close the ^ with a member between its feet: the two struts push their supports outward, so B–C is a tie (+) — the triangular arch P1.
KB2 = Duplicate(P1, n=2) → Rotate(Z, θ=90°) → Merge(A=A) on P1   # Crossed triangles
      why: A copy of P1 turned 90° about the vertical axis through the apex, sharing the apex: two triangles crossed at 90°, four legs.
KB4 = Duplicate(P1, n=2) → Move(Y, d=?) on P1   # Twin frames
      why: Two copies of the triangle in parallel planes, side by side: the twin frames.
KB3 = Remove(BC, B′C′) → Connect(ring: B, C′, C, B′) on KB2   # Subsystem 1
      why: Take out the two ties that cross under the apex and tie the four feet in a loop instead (ring +).
KB5a = Rotate(N, X, θ=+?; N′, X, θ=−?) on KB4   # Leaning frames
      why: One call, two objects: frame N leans one way and frame N′ the other, each about its own X axis, by the same angle with opposite sign.
KB5 = Connect(pairs) on KB5a   # Linked leaning frames
      why: Join the corresponding nodes of the two leaning frames.
KB6 = Move(A, d1=?; A′, d2=?) on KB5   # Subsystem 2
      why: One call, two objects: the two apexes A (frame N) and A′ (frame N′) move on, each by its own vector, to form Subsystem 2.
KB7 = Rotate(X, θ=?) on KB6   # Subsystem 3
      why: Subsystem 3 read as Subsystem 2 tilted about X. Change the function if this reading is wrong.
KB8 = KB3 (base)   # Combined frame
      why: Subsystem 1 (KB3) stays in place; subsystems 2 and 3 are merged onto it.
KB8 += Merge(KB6: ?=?, ?=?) on KB6
      why: Bring Subsystem 2 in by two node pairs (fill them).
KB8 += Merge(KB7: ?=?, ?=?) on KB7
      why: Bring Subsystem 3 in by two node pairs (fill them).
CASE = Materialize on KB8   # Khudi Bari, 2020

## Stuttgart Airport terminal, 1991
P3 = Triangular V-strut   # 2D prototype · signs: AB −, AC −, BC +
ST3a = Divide(AB, AC, n=2; BC, n=3) → Connect(AB1-BC1; AC1-BC2) on P3   # Branches in
      why: Divide each side at its midpoint and the top in three, then connect each side midpoint to the nearest top node. The loads are still at B and C, so the branches carry nothing yet (0).
ST3 = Load(BC1, BC2, F=?, −Z) on ST3a   # Y-branch tree
      why: Load the two new roof nodes: the side midpoints become branch nodes, each fanning to two roof nodes — the Y-branch tree.
ST4 = Duplicate(ST3, n=2; top Vs, n=2) → Rotate(Z, θ=90°; branch axes, θ=90°) → Merge(trunk; branch nodes) on ST3   # Regular branches
      why: Rotate twice: a copy of ST3 turned 90° about the trunk and merged at it; then the same for the top V of each branch, turned 90° about the branch and merged at the branch node. A regular tree in 3D.
ST5 = Load(roof nodes, F=?, −Z) on ST4   # Tree under a sloped roof
      why: An uneven load on the roof: the regular tree becomes asymmetric — the new shape.
CASE = Materialize on ST5   # Stuttgart Airport terminal, 1991

## David S. Ingalls Rink, 1958
P2 = Triangular tent   # 2D prototype · signs: AB +, AC +, BC −
SP1 = Two-bar strut   # 2D prototype · signs: AB −, AC −
IG1 = AddNode(Bg: from B, −Z, to ground; Cg: from C, −Z, to ground) → Connect(B-Bg; C-Cg) on P2   # Tent on legs
      why: Add a support below each base corner, in the direction of its reaction, and connect it: the tent stands on two legs.
P1 = Connect(B-C) on SP1   # Triangular arch · signs: AB −, AC −, BC +
      why: Close the ^ with a member between its feet: the two struts push their supports outward, so B–C is a tie (+) — the triangular arch P1.
IG2 = Duplicate(n=?) → Move(Y, d=?) on IG1   # Frames along the spine
      why: Copies of the frame along the spine, evenly spaced (an array).
T3a = Divide(BC, n=?) → Connect(BCi-arch) on P1   # Hangers in
      why: Divide the tie BC and connect each new node up to the arch with a hanger. The load is still at A, so the hangers carry nothing yet (0).
T3 = Load(BCi, F=?, −Z; A, F=0) on T3a   # Arch-cable tied arch
      why: The load moves from the apex to the hanger nodes: the hangers carry it up and the sides take the funicular shape of the hung loads — the tied arch. the same template as P4 → MA3a → MA3, its mirror twin.
IG3 = Duplicate(T3, n=2) → Flip(XY, loads) → Merge(B=B′, C=C′; BCi=BCi′) on T3   # Lens of two arches
      why: A mirrored copy below the middle line, with its loads mirrored too: the loads push down on the upper arch and up on the lower one, so both arches are in compression, with hangers between them — the lens. The ends and the tie nodes of the copy merge with the original’s, so the hangers run through from arch to arch.
IG4 = Rotate(arches, X, θ=±?) on IG3   # Arches turned apart
      why: Turn the two arches apart about the long axis, as Khudi Bari leans its two frames apart.
IG5 = IG4 (base)   # Arches on frames
      why: The turned arches stay in place; the frames come in under them.
IG5 += Remove(BC) → Merge(IG2: B=first, C=last) on IG2
      why: The frames lose their base struts BC and come in under the arches: the arches rest with their ends B and C on the first and last frame and take what BC carried. The frame legs are the supports.
IG6 = Load(roof nodes, F=?, −Z) on IG5   # Curved cables
      why: The roof load on the nodes of the cable net: the cables curve, and the top cable is in tension.
CASE = Materialize on IG6   # David S. Ingalls Rink, 1958

## Sendai Mediatheque, 2001
P3 = Triangular V-strut   # 2D prototype · signs: AB −, AC −, BC +
SP1 = Two-bar strut   # 2D prototype · signs: AB −, AC −
P1 = Connect(B-C) on SP1   # Triangular arch · signs: AB −, AC −, BC +
      why: Close the ^ with a member between its feet: the two struts push their supports outward, so B–C is a tie (+) — the triangular arch P1.
T2 = Split(A, k=2) → Move(A′, −X, d=?; A″, +X, d=?) → Connect(A′-A″) on P3   # Arch-cable inverted
      why: Truncate by splitting: the apex A becomes two nodes that move apart along the sides and are joined by a short member. The apex load is shared by the two new nodes.
T1 = Split(A, k=2) → Move(A′, −X, d=?; A″, +X, d=?) → Connect(A′-A″) on P1   # Arch-cable trapezoid
      why: Truncate by splitting: the apex A becomes two nodes that move apart along the sides and are joined by a short member. The apex load is shared by the two new nodes.
SM1 = Duplicate(T1, n=2) → Move(Z, d=?) → base on T1   # 2D column
      why: Two copies of T1, one above the other: they stay in place (base) with T2 between them.
SM1 += Merge(T2: A1=A1, A2=A2; T1′: B=B, C=C) on T2
      why: Stack T2 on T1 at the waist (their narrow chords A1A2 become one), then a copy T1′ on T2 at the wide level (B, C): struts at the waists, ties at the wide levels.
SM2 = Duplicate(n=6) → Rotate(Z, θ=60°) on SM1   # Hexagonal column
      why: Six copies of the 2D column around the vertical axis: they share the core, a hexagonal column.
SM3 = Remove(cross ties) → Connect(ring: each level) on SM2   # Ringed tube
      why: Take out the ties that cross the column and tie the outer nodes of every level in a hexagonal loop: a hollow tube.
SM4 = Duplicate(n=13) → Move(plan, d=?) on SM3   # Several tubes
      why: Copies of the tube at their plan positions.
CASE = Materialize on SM4   # Sendai Mediatheque, 2001

## Sofiero Footbridge, 2018
V1 = Two-bar hanger   # 2D prototype · signs: AB +, AC +
P4 = Connect(B-C) on V1   # Triangular cable · signs: AB +, AC +, BC −
      why: Close the v with a member between its tops: the two hangers pull inward, so B–C is a strut (−) — the triangular cable P4.
MA3a = Divide(BC, n=8) → Connect(BCi-cable) on P4   # Posts in
      why: Divide the top strut BC into eight and connect a post from each node BCi down to the cable. The load is still at A, so the posts carry nothing yet (0).
MA3 = Load(BCi, F=?, −Z; A, F=0) on MA3a   # Beam string
      why: The load moves from the tip A to the seven nodes BCi: the posts carry it down and the cable takes their funicular (parabolic) shape — the beam string.
SO2 = Rotate(Y, θ=?; gravity) on MA3   # Sloped beam string
      why: Tilt the beam string to follow the slope while the loads stay vertical.
SO3 = Split(BCi, k=2) → Move(BCi′, −Y, d=?; BCi″, +Y, d=?) → Connect(BCi′-BCi″) on SO2   # Truss in 3D · signs: top chords −, Vs −, cross members +, cable +
      why: Into 3D in one step: split the top of every post across the deck — each copy keeps a copy of the post and of the top chord, so each post becomes a V and the top chord becomes two — move the copies apart, and connect each pair across the deck. The Vs and top chords are in compression, the cross members and the cable in tension.
CASE = Materialize on SO3   # Sofiero Footbridge, 2018

## Chiasso shed (Robert Maillart), 1924
P3 = Triangular V-strut   # 2D prototype · signs: AB −, AC −, BC +
V1 = Two-bar hanger   # 2D prototype · signs: AB +, AC +
MA1 = AddNode(Ag: from A, −Z, to ground) → Connect(A-Ag) on P3   # Y-column
      why: Add a support below the tip A, in the direction of its reaction, and connect it: the column.
P4 = Connect(B-C) on V1   # Triangular cable · signs: AB +, AC +, BC −
      why: Close the v with a member between its tops: the two hangers pull inward, so B–C is a strut (−) — the triangular cable P4.
MA2 = Load(C, F=?, −Z) on MA1   # Tilted Y-column
      why: An extra vertical load at the top corner C (F is a sample value). The column is no longer symmetric, so it tilts.
MA3a = Divide(BC, n=8) → Connect(BCi-cable) on P4   # Posts in
      why: Divide the top strut BC into eight and connect a post from each node BCi down to the cable. The load is still at A, so the posts carry nothing yet (0).
MA3 = Load(BCi, F=?, −Z; A, F=0) on MA3a   # Beam string
      why: The load moves from the tip A to the seven nodes BCi: the posts carry it down and the cable takes their funicular (parabolic) shape — the beam string.
MA4 = Move(middle post foot, −Z, d=?) on MA3   # Lens truss
      why: Make the middle post longer by moving its foot down: the top chord rises to a ridge, and cable and middle post are in tension.
MA5 = MA4 (base)   # Lens on Y-columns
      why: The lens truss MA4 stays in place; the two Y-columns are merged under its ends.
MA5 += Duplicate(MA2, n=2) → Flip(YZ) → Merge(MA2: C=lens end B; MA2′: C=lens end C) on MA2
      why: A mirrored copy of the tilted Y-column, so there is one at each end of the lens truss; each carries one end.
MA6 = Duplicate(n=?) → Move(Y, d=?) → Connect(apexes) on MA5   # Bays in 3D
      why: Copies of the frame along the shed, joined at their apexes into a ridge.
CASE = Materialize on MA6   # Chiasso shed (Robert Maillart), 1924

## Winterthur station square roof, 2013
P3 = Triangular V-strut   # 2D prototype · signs: AB −, AC −, BC +
WI1 = Split(A, k=2) → Move(A1, −X, d=?; A2, +X, d=?) → Connect(A1-A2) on P3   # Flat trapezoid
      why: Split the tip A in two, move the halves apart and join them: a flat, wide trapezoid with the long side on top.
WI2 = AddNode(A1g: from A1, −Z, to ground; A2g: from A2, −Z, to ground) → Connect(A1-A1g; A2-A2g) on WI1   # Canopy on posts
      why: Add a support below each lower corner, in the direction of its reaction, and connect it: the canopy stands on two posts.
WI2a = Move(C, +X, d=?) [intent: use] on WI2   # Long arm [intent]
      why: Asymmetry first, in the section: the arm towards C becomes long so people waiting stay under the roof. The short side B now lifts.
WI2b = Load(C, F=?, −Z) → AddNode(Bg: from B, −Z, to ground) → Connect(B-Bg) on WI2a   # Tied down at B
      why: The bigger load at the end of the long arm comes first: it is why B lifts. Add a ground node under B, in the direction of its reaction, and connect it: B is tied straight down.
WI2c = Divide(B-Bg, n=2) → Move(T, Bg: +X, d=?) → Connect(T-A1) [intent: use] on WI2b   # Tied down at T [intent]
      why: Intent, not structure: a post at the edge is in the way of people waiting. Divide B’s tie at its midpoint T, move T and the tie’s ground node Bg to the right (+X) together, under the roof, and join T to A1. The tie now runs B–T–Bg and lands under the roof.
WI5 = Duplicate(n=2) → Move(Y, d=?) → Connect(B-B′, C-C′, A1-A1′, A2-A2′) on WI2c   # Joined frames
      why: Two copies of the section along the roof, joined node to node: the frames work together.
CASE = Materialize on WI5   # Winterthur station square roof, 2013

## Related links (not steps)
P1 — P2: Related, not a step: P2 is P1 with its loads reversed — every member swaps tension and compression.
P3 — P4: Related, not a step: P4 is P3 with its loads reversed — every member swaps tension and compression.
P1 — P3: Related, not a step: P3 is P1 flipped top to bottom with its loads flipped too — the signs stay the same.
P2 — P4: Related, not a step: P4 is P2 flipped top to bottom with its loads flipped too — the signs stay the same.
MA4 — MA2: A constraint, not a transformation: the slope of MA2's tie matches the end of the lens truss MA4.
T3 — MA3: Related, not a step: MA3 is T3 flipped in the horizontal plane with its loads kept — every sign changes (tied arch ↔ beam string).
HS1 — IG1: Related, not a step. HS1 and IG1 both start from P2 and add a support: HS1 divides the base and carries the tip through its midpoint to the ground as a mast; IG1 stands the two base corners on legs.
SP1b — SP3: Related, not a step: SP3 shows one possible collection of the three basic types in a band.
SP1c — SP3: Related, not a step: SP3 shows one possible collection of the three basic types in a band.
SP1 — SP3: Related, not a step: SP3 shows one possible collection of the three basic types in a band.
```
