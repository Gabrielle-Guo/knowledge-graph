# Function library and pipelines

Every transformation link in `knowledge-graph.json` is written with a small set of basic functions, in the spirit of basic Grasshopper components. Each built case can then be read as a short program: 2D prototype → steps → In-Between States → Materialize → built case.

- **Two kinds of function.**
  - *Connective way* changes the topology (which nodes there are, which members join them): **Divide** (new nodes along a member), **Split** (one node into two, joined by a member), **Connect** (a new member between two nodes), **Extend** (a member grown along a reaction or a load), **Remove**, **Duplicate** (one copy, 1 → 2), **Array** (more than two copies), **Move**, **Rotate**, **Flip** (mirror; the original goes) and **Merge** (two meeting nodes become one). Move, Rotate and Flip act on a whole part.
  - *Parameter* keeps the topology. Geometry: **Asymmetric** (move a node off symmetry, usually with an intent) and **Scale** (even, all or along one axis). Force: **ChangeForce** (a member from − to + or back) and **Load**.
- **CEM after every step.** Every circle on a pipeline is a result in equilibrium, found by CEM (Combinatorial Equilibrium Modeling). Signs (+ tension, − compression) and curved shapes are CEM results written on the circle, not steps.
- **Single functions where possible**; chain up to three with → only when a step needs them together (e.g. `Divide → Connect → Load`). One call can act on several objects, separated by `;`.
- **Duplicate or Array only when the copies end up in the same circle.** When a part comes from another circle, link that circle: the link already brings a fresh copy (one more T1 into SM1).
- **Joins:** where parts join, each incoming link says how its part joins (Merge or Connect).
- `?` is a value still to fill; `≈` is a measured value. `[intent: type]` marks a step chosen for an architectural reason. `+=` means a circle has a second incoming link. Each step has a `why:` line.
- **Related links** (thin lines) are relations, not steps, e.g. `Flip(XY, loads)` between the basic shapes. **Alternative routes** (dashed) reach a circle another way and are listed after their pipeline. **Side links** (dotted) show how the members of a step come in before they carry force (grey 0); they are not steps.
- The page's **Copy pipelines for an LLM** button produces this same text for the graph as it currently stands.

```text
# Knowledge Graph pipelines: 2D prototype → transformations → In-Between States → Materialize → built case

Axes and node names: X = span, Y = depth, Z = up (as in Rhino). 2D prototypes are drawn in the XZ plane, so a turn inside the drawing is a rotation about Y. Node names are fixed from the prototypes and kept through every step: apex or tip A, supports or base corners B (left) and C (right). Members are named by their end nodes (AB, AC, BC). Divide numbers its nodes from the first-named end (BC1, BC2 …; BCi = each of them); copies get primes (A′, A″); a ground node takes the name of the node above it with g (Ag).

How a link is written: 1. Two kinds of function. Connective way decides which nodes there are and what connects to what (the topology): Divide, Split, Connect, Extend, Remove, Duplicate, Array, Move, Rotate, Flip, Merge. Parameter keeps the topology and changes either the geometry (Asymmetric, usually with an intent; Scale, even) or the forces (ChangeForce, Load). 2. Every circle on a pipeline is a result in equilibrium found by CEM (Combinatorial Equilibrium Modeling). Signs (+ tension, − compression) and curved shapes are CEM results written on the circle; they are not a step. 3. Write a step as single functions where possible. Chain up to three with → only when the step needs them together, e.g. Divide → Connect → Load. 4. One call can act on several objects, each with its own values, separated by ;  e.g. Asymmetric(A, d1=?; A′, d2=?). 5. A special case is the same function with a special value (Divide n=2 = the middle node; Rotate θ=180°), so equal templates show the family across cases. 6. Order: the symmetric connective way first, then the asymmetry, then what closes it. 7. [intent: type] after a function marks a step chosen for an architectural reason (use, span, light, form, site, construction). 8. Write ? for a value still to fill and ≈ for a measured one; name every number (n=, θ=, d=, s=, F=). 9. Duplicate (or Array) only when the copies end up in the same circle; when a part comes from another circle, link that circle — the link already brings a fresh copy (one more T1 into SM1). Where parts join, each incoming link says how its part joins (Merge or Connect); base marks a part that stays as it is. 10. Each link has a note: what this step does in this case. 11. An alternative route (dashed link) reaches the same circle another way; it is a substitute, not a step, and is listed after the pipeline. 12. A side link (dotted) shows how the members of a step come in before they carry force (grey 0); it is not a step, and its circle is not on the pipeline.

## Functions
### Connective way
F1 Divide(member, n): Add n − 1 new nodes on a member, splitting it into n parts. The new nodes are then connected or loaded.
   1. Pick the member by its end nodes, e.g. BC (or AB, AC for two at once).
   2. Add the nodes BC1 … BC(n−1), numbered from the first-named end (B). BCi means each of them.
   3. Special value: n = 2 gives one node, BC1, the midpoint.
   Grasshopper: Divide Curve. Equilibrium: The new nodes are straight-through joints until they are connected or loaded.
   Values used so far: n: 2 ×4, 8 ×2, ? ×5, 3 ×2
F2 Split(node, k, d): Turn one node into k nodes, set them apart by d and join them with a new member: the split already includes the connection between the two points (cuts an apex off, P1 → T1).
   1. Pick the node, e.g. A.
   2. Write k (usually 2) and the distance d between the new nodes A′ and A″.
   3. The member A′–A″ comes with the split; the old members stay with the copy on their side.
   Grasshopper: Duplicate point + Line. Equilibrium: A new member and a new node change the load paths: CEM finds the new form.
   Values used so far: k: 2 ×4 · d: ? ×4
F3 Connect(node pairs): Join two existing nodes with a new member: close a shape, brace it, hang it, tie copies together.
   1. Name each pair by its nodes, e.g. B-C or BCi-arch.
   2. Several pairs are separated by ;
   Grasshopper: Line. Equilibrium: A new member is a new load path.
F4 Extend(node, direction, d | to ground): Grow a new member from a node in the vertical direction of its support reaction or of an external force: to the ground (a support, a leg, a pier) or by d (a hanger, a mast).
   1. Pick the node(s), e.g. A or B, C.
   2. Write the direction (−Z = down) and either d or to ground.
   3. The new end node takes the name of the node with g on the ground (Ag) or h for a hanger end (Bh).
   Grasshopper: Line SDL. Equilibrium: The reaction now runs through the new member.
   Values used so far: d: ?
F5 Remove(members): Delete members (or nodes with their members). Usually followed by Connect or Merge, which joins the structure in a new way.
   1. Pick the members by their end nodes (e.g. BC) or by a short name (cross ties).
   2. Delete them; a node left with no members is deleted too.
   Grasshopper: Cull. Equilibrium: The structure may become a mechanism until the Connect or Merge that follows.
F6 Duplicate(part, n=2): Make one copy of a part, so there are two in the same circle. The copy is then moved, rotated or flipped into place and connected or merged: it works on the global structure. When a part comes from another circle, link that circle instead: the link already brings a fresh copy.
   1. Pick the part, e.g. P1 or a frame.
   2. The copy gets primes (A′, B′, C′).
   Grasshopper: Copy. Equilibrium: Two parts carry the load together once they are joined.
   Values used so far: n: 2 ×7
F7 Array(part, n, axis, d | θ): Make more than two copies at an equal step: along an axis by d (a row, a stack) or around an axis by θ (a ring).
   1. Pick the part.
   2. Write n, the axis, and d (linear) or θ (polar).
   Grasshopper: Linear Array / Polar Array. Equilibrium: The copies are then connected or merged into one structure.
   Values used so far: n: 6, 3, ? ×6, 7, 13 · θ: 60° · d: ? ×4
F8 Move(part, direction, d): Move a whole part (a copy, a frame) rigidly by d; its shape stays. To move single nodes off symmetry, use Asymmetric; to change sizes evenly, use Scale.
   1. Pick the part (usually the copy just made).
   2. Write the direction (X, Y, Z, ±) and d = ?.
   Grasshopper: Move. Equilibrium: A rigid move keeps the part in equilibrium.
   Values used so far: d: ? ×4
F9 Rotate(part, axis, θ): Turn a whole part about an axis by θ.
   1. Pick the part and the axis (X, Y, Z or a named line).
   2. Write θ = ?; ± for copies turned opposite ways.
   Grasshopper: Rotate Axis. Equilibrium: The loads stay vertical, so a turned part can take a new form.
   Values used so far: θ: 90° ×3, ±?, ? ×2, 180°
F10 Flip(part, plane, loads): Mirror a part across a plane. The original is replaced; to keep both, Duplicate first. With loads, the loads are mirrored too.
   1. Pick the part and the plane (XY = top to bottom, YZ = left to right).
   2. Add loads if the loads flip with it.
   Grasshopper: Mirror. Equilibrium: Flipped with its loads the signs stay; flipped alone every sign changes (arch ↔ cable).
F11 Merge(node = node): Make two nodes that meet into one shared node: joins a moved part to the rest.
   1. Name each pair, e.g. C = B′.
   2. Members that land on top of each other become one.
   Grasshopper: Combine & Clean. Equilibrium: Shared nodes pass force between the parts.
   Values used so far: A: A · KB3: ?: ? · ?: ? ×3 · KB6: ?: ? · B: C, B′=B″, B ×2 · C: C′, B′ ×2, C′=C″, C ×2, B · KB7: ?: ? · SP4e: feet: wall corners · SP1b row: side: ? · SP1c row: side: ? · SP1c row′: side: ? · SP1 row: side: ? · A1: A1 ×2 · A2: A2 ×2 · C′: C
### Parameter · geometry
F12 Asymmetric(node, direction, d): An asymmetric operation: move one node (or a few, by different amounts) so the form is no longer symmetric; the topology stays. Usually with an [intent] tag (WI2 → WI2a).
   1. Pick the node(s), e.g. C or A, A′ with different values.
   2. Write the direction and d = ?.
   Grasshopper: Move (points). Equilibrium: The form changes; CEM finds the new equilibrium.
   Values used so far: d: ? ×6
F13 Scale(part, axis, s): Change the size evenly, in every direction or along one axis (X, Y or Z): every length that way times s; the topology stays (T2 → WI1, flatter).
   1. Pick the part.
   2. Write the axis (or none for all) and s = ?.
   Grasshopper: Scale. Equilibrium: The angles change with the proportions, so CEM finds the new forces.
   Values used so far: s: ?
### Parameter · force
F14 ChangeForce(member, − → + | + → −): Change the force type of a member: compression to tension or back (the middle post, MA3 → MA4). CEM then finds the form that fits.
   1. Pick the member, e.g. middle post.
   2. Write the change: − → + (compression to tension) or + → −.
   Grasshopper: CEM: trail / deviation sign. Equilibrium: The new sign changes the form: a ridge, a sag.
F15 Load(nodes, F, direction): Add or change a load at nodes. F = 0 takes a load away.
   1. Pick the node(s), e.g. C or roof nodes.
   2. Write the size F = ? and the direction (−Z = down).
   Grasshopper: Vector (CEM load). Equilibrium: The form follows the loads: a funicular curve, a tilted column.
   Values used so far: F: ? ×8, 0 ×2 · F1: ? · F2: ?
Materialize: from the last diagram to the built case (material, sections, joints). Not a geometric function.

## HSBC Main Building, 1985
P2 = Triangular tent   # 2D prototype · signs: AB +, AC +, BC −
HS1 = Divide(BC, n=2) → Connect(A-BC1) → Extend(BC1, −Z, to ground) on P2   # Umbrella
      why: Divide the base at its middle, connect it to the apex, and extend it down to the ground: the mast that holds the umbrella.
HS2 = Duplicate(HS1, n=2) → Move(X, d=?) → Merge(C=B′) on HS1   # Twin umbrellas
      why: Two umbrellas side by side; the corner between them becomes one node (C = B′).
HS3 = Extend(B, C, C′, −Z, d=?) on HS2   # Hung floors
      why: Extend a hanger down from each base corner (B, the shared corner C = B′, and C′), along the hung load: the hangers that carry the floors.
HS5c = Array(HS3, n=?, Z, d=?) → Merge(masts) on HS3   # Separate tiers
      why: Stack copies of the tier; the copies share the masts, and every tier hangs from its own hat truss.
HS6 = Asymmetric(hat apexes, X, d=?) on HS5c   # Stacked tiers
      why: An asymmetric operation: the apex of every hat truss moves to one side.
HS7 = Array(HS6, n=?, Y, d=?) → Connect(ties: zero force) on HS6   # Bays in depth
      why: Copies of the stacked tiers side by side, joined by ties that carry no force (0): the building in depth.
CASE = Materialize on HS7   # HSBC Main Building, 1985

## Millau Viaduct, 2004
P2 = Triangular tent   # 2D prototype · signs: AB +, AC +, BC −
HS1 = Divide(BC, n=2) → Connect(A-BC1) → Extend(BC1, −Z, to ground) on P2   # Umbrella
      why: Divide the base at its middle, connect it to the apex, and extend it down to the ground: the mast that holds the umbrella.
MI1 = Divide(BC, n=?; mast, n=?) → Connect(BCi-mast i) → Load(BCi, F=?, −Z) on HS1   # Cable fan
      why: Divide the deck and the mast, stay each deck node from a mast node (the outer ones highest) and load every deck node: a cable fan.
MI2 = Asymmetric(mast foot, −Z, d=?) on MI1   # Tall pylon
      why: An asymmetric operation on the pylon: its foot moves far down, so the mast becomes a tall pier below the deck.
MI3 = Array(MI2, n=7, X, d=?) → Merge(C=B′) on MI2   # Seven pylons
      why: Seven copies of the pylon along the deck; each deck end lands on the next one (C = B′), so the deck is continuous.
CASE = Materialize on MI3   # Millau Viaduct, 2004

## Serpentine Gallery Pavilion, 2002
SP1 = Two-bar strut   # 2D prototype · signs: AB −, AC −
P1 = Connect(B-C) on SP1   # Triangular arch · signs: AB −, AC −, BC +
      why: Close the ^ with a member between its feet: the two struts push their supports outward, so B–C is a tie (+) — the triangular arch P1.
SP1b = Asymmetric(A, −X, d=?) on SP1   # Variant b (leaning ^)
      why: The apex A moves sideways towards B: one bar steep, one shallow. Both bars stay in compression.
SP1c = Asymmetric(A, −X, d=?) on SP1   # Variant c (strut + tie)
      why: The apex A moves further, past the support B: the bars lie on one side, so one stays a strut (−) and the other becomes a tie (+).
KB2 = Duplicate(P1, n=2) → Rotate(Z, θ=90°) → Merge(A=A) on P1   # Crossed triangles
      why: A copy of P1 turned 90° about the vertical axis through the apex, sharing the apex: two triangles crossed at 90°, four legs.
SP4d = Asymmetric(A, X, −Z, d=?) on KB2   # Flat crossed frames
      why: An asymmetric operation: the apex moves down and off-centre, so the crossed frames are almost flat and uneven, and fit within the depth of the roof.
SP4e = Extend(B, C, B′, C′, −Z, to ground) on SP4d   # Crossed frames
      why: Extend a leg down from each corner to the ground, along its reaction. These are the roof frames; in SP5 their legs land on the wall corners.
SP5 = Merge(SP4e: feet=wall corners) on SP4e   # Folded lattice box
      why: The crossed roof frames land with their feet on the corners of the four facades, which constrain them.
SP5 += Array(SP1b, n=?, X, d<w) → Merge(SP1b row: side=?) on SP1b
      why: A row of type b makes another facade and lands on its side of the square plan, corner to corner.
SP5 += Array(SP1c, n=?, X, d<w) → Merge(SP1c row: side=?; SP1c row′: side=?) on SP1c
      why: Rows of type c make the last two facades; each lands on its side, corner to corner. (Four facades from three types: one type is used twice. Fill which.)
SP5 += Array(SP1, n=?, X, d<w) → Merge(SP1 row: side=?) on SP1
      why: A row of the basic ^ (type a), spaced closer than its width so the copies overlap: the first facade, landing on its side of the square plan, corner to corner.
CASE = Materialize on SP5   # Serpentine Gallery Pavilion, 2002

## Khudi Bari, 2020
SP1 = Two-bar strut   # 2D prototype · signs: AB −, AC −
P1 = Connect(B-C) on SP1   # Triangular arch · signs: AB −, AC −, BC +
      why: Close the ^ with a member between its feet: the two struts push their supports outward, so B–C is a tie (+) — the triangular arch P1.
KB2 = Duplicate(P1, n=2) → Rotate(Z, θ=90°) → Merge(A=A) on P1   # Crossed triangles
      why: A copy of P1 turned 90° about the vertical axis through the apex, sharing the apex: two triangles crossed at 90°, four legs.
KB5a = Duplicate(P1, n=2) → Rotate(X, θ=±?) on P1   # Leaning frames
      why: Copy P1 and lean the two frames apart, each in its own plane N.
KB3 = Remove(BC, B′C′) → Connect(ring: B, C′, C, B′) on KB2   # Subsystem 1
      why: Take out the two ties that cross under the apex and tie the four feet in a loop instead (ring +).
KB6 = Connect(pairs) → Load(A, F1=?; A′, F2=?) on KB5a   # Subsystem 2
      why: Tie the two leaning frames together in pairs, then load the two apexes differently: CEM moves them, and the frames take the form of subsystem 2.
KB7 = Rotate(X, θ=?) on KB6   # Subsystem 3
      why: Subsystem 3 read as Subsystem 2 tilted about X. Change the function if this reading is wrong.
KB8 = Merge(KB3: ?=?, ?=?) on KB3   # Combined frame
      why: Subsystem 1 (KB3) takes subsystems 2 and 3 at its corners (fill the node pairs).
KB8 += Merge(KB6: ?=?, ?=?) on KB6
      why: Bring Subsystem 2 in by two node pairs (fill them).
KB8 += Merge(KB7: ?=?, ?=?) on KB7
      why: Bring Subsystem 3 in by two node pairs (fill them).
CASE = Materialize on KB8   # Khudi Bari, 2020

## Stuttgart Airport terminal, 1991
P3 = Triangular V-strut   # 2D prototype · signs: AB −, AC −, BC +
ST3 = Divide(AB, AC, n=2; BC, n=3) → Connect(AB1-BC1; AC1-BC2) → Load(BC1, BC2, F=?, −Z) on P3   # Y-branch tree
      why: Divide the sides at their middles and the top in three, connect each side middle to the nearest top node, and load the new top nodes: the Y-branch tree.
ST4 = Duplicate(ST3, n=2; top Vs, n=2) → Rotate(Z, θ=90°; branch axes, θ=90°) → Merge(trunk; branch nodes) on ST3   # Regular branches
      why: Rotate twice: a copy of ST3 turned 90° about the trunk and merged at it; then the same for the top V of each branch, turned 90° about the branch and merged at the branch node. A regular tree in 3D.
ST5 = Load(roof nodes, F=?, −Z) on ST4   # Tree under a sloped roof
      why: An uneven load on the roof: the regular tree becomes asymmetric — the new shape.
CASE = Materialize on ST5   # Stuttgart Airport terminal, 1991

## David S. Ingalls Rink, 1958
SP1 = Two-bar strut   # 2D prototype · signs: AB −, AC −
P1 = Connect(B-C) on SP1   # Triangular arch · signs: AB −, AC −, BC +
      why: Close the ^ with a member between its feet: the two struts push their supports outward, so B–C is a tie (+) — the triangular arch P1.
T3 = Divide(AB, AC, n=?) → Load(arch nodes, F=?, −Z; A, F=0) on P1   # Tied arch
      why: Divide the two sides and spread the load over the new nodes: CEM gives the funicular arch, tied by BC.
IG3 = Array(T3, n=3, along curve) → Merge(B=B′=B″; C=C′=C″) on T3   # Three arches
      why: Three arches arrayed along a curve between the same two ends: the middle one is the spine, the outer two the edges; their ends merge.
IG4 = Connect(cables: arch nodes i – arch′ nodes i) on IG3   # Cable net
      why: Connect the nodes of the two arches with cables: the roof net.
IG5 = Extend(lower arch nodes, −Z, to ground) on IG4   # Net tied to ground
      why: From each node of the lower arch, a tie down to the ground along its reaction.
IG6 = Load(roof nodes, F=?, −Z) on IG5   # Curved cables
      why: The roof load on the nodes of the cable net: the cables curve, and the top cable is in tension.
CASE = Materialize on IG6   # David S. Ingalls Rink, 1958

## Sendai Mediatheque, 2001
P3 = Triangular V-strut   # 2D prototype · signs: AB −, AC −, BC +
SP1 = Two-bar strut   # 2D prototype · signs: AB −, AC −
P1 = Connect(B-C) on SP1   # Triangular arch · signs: AB −, AC −, BC +
      why: Close the ^ with a member between its feet: the two struts push their supports outward, so B–C is a tie (+) — the triangular arch P1.
T2 = Split(A, k=2, d=?) on P3   # Arch-cable inverted
      why: Split the apex into two nodes A1 and A2, d apart, joined by the new member A1–A2: the shape loses its tip and the load goes to two nodes.
T1 = Split(A, k=2, d=?) on P1   # Arch-cable trapezoid
      why: Split the apex into two nodes A1 and A2, d apart, joined by the new member A1–A2: the shape loses its tip and the load goes to two nodes.
SM1a = Move(T2, −Z, d=?) → Merge(B=B, C=C) on T2   # T1 on T2
      why: T1 stays; T2 moves down under it until its wide top (B, C) meets T1’s wide bottom (B, C); the two ties merge into one.
SM1a += Merge(B=B, C=C) on T1
      why: T1 stays in place; its wide bottom tie takes T2’s wide top.
SM1 = Merge(A1=A1, A2=A2) on SM1a   # 2D column
      why: SM1a’s narrow bottom (T2’s A1, A2) takes the narrow top of one more T1 below it.
SM1 += Move(T1, −Z, d=?) → Merge(A1=A1, A2=A2) on T1
      why: One more T1: it moves down under T2 and its narrow top (A1, A2) merges with T2’s narrow bottom (A1, A2): T1 / T2 / T1.
SM2 = Array(SM1, n=6, Z, θ=60°) on SM1   # Hexagonal column
      why: Six copies of the 2D column around the vertical axis: they share the core, a hexagonal column.
SM3 = Remove(cross ties) → Connect(ring: each level) on SM2   # Ringed tube
      why: Take out the ties that cross the column and tie the outer nodes of every level in a hexagonal loop: a hollow tube.
SM4 = Array(SM3, n=13, plan positions) on SM3   # Several tubes
      why: Copies of the tube at their plan positions.
CASE = Materialize on SM4   # Sendai Mediatheque, 2001

## Sofiero Footbridge, 2018
V1 = Two-bar hanger   # 2D prototype · signs: AB +, AC +
P4 = Connect(B-C) on V1   # Triangular cable · signs: AB +, AC +, BC −
      why: Close the v with a member between its tops: the two hangers pull inward, so B–C is a strut (−) — the triangular cable P4.
MA3 = Divide(BC, n=8) → Connect(BCi-cable) → Load(BCi, F=?, −Z; A, F=0) on P4   # Beam string
      why: Divide the top strut into eight, post each node down to the cable and move the load onto the seven nodes: the cable takes their funicular shape — the beam string.
SO2 = Rotate(Y, θ=?; gravity) on MA3   # Sloped beam string
      why: Tilt the beam string to follow the slope while the loads stay vertical.
SO3 = Split(BCi, k=2, Y, d=?) → Connect(cable i-BCi′; cable i-BCi″) on SO2   # Truss in 3D · signs: top chords −, Vs −, cross members +, cable +
      why: Split every deck node across the deck (±Y), each pair joined by a cross member (+); then connect each cable node up to both new deck nodes: the posts become V webs (−).
CASE = Materialize on SO3   # Sofiero Footbridge, 2018

## Winterthur station square roof, 2013
P3 = Triangular V-strut   # 2D prototype · signs: AB −, AC −, BC +
T2 = Split(A, k=2, d=?) on P3   # Arch-cable inverted
      why: Split the apex into two nodes A1 and A2, d apart, joined by the new member A1–A2: the shape loses its tip and the load goes to two nodes.
WI1 = Scale(T2, Z, s=?) on T2   # Flat trapezoid
      why: Scale T2 down in height (Z) only: the same inverted trapezoid, flatter — the flat canopy section.
WI2 = Extend(A1, A2, −Z, to ground) on WI1   # Canopy on posts
      why: Extend both feet down to the ground, along their reactions: two columns.
WI2a = Asymmetric(C, +X, d=?) [intent: use] on WI2   # Long arm [intent]
      why: Asymmetry first, in the section: the arm towards C becomes long so people waiting stay under the roof. The short side B now lifts.
WI2b = Load(C, F=?, −Z) → Extend(B, −Z, to ground) on WI2a   # Tied down at B
      why: The bigger load at the end of the long arm comes first: it is why B lifts. Extend B down to the ground, along its reaction: B is tied straight down.
WI2c = Divide(B-Bg, n=2) → Connect(T-A1) [intent: use] on WI2b   # Tied down at T [intent]
      why: Intent, not structure: a post at the edge is in the way of people waiting. Divide B’s tie at T and connect T to A1; CEM moves T a little to the right to find the new reaction, so the tie lands under the roof.
WI5 = Duplicate(WI2c, n=2) → Move(Y, d=?) → Connect(B-B′; C-C′; A1-A1′; A2-A2′; T-T′) on WI2c   # Joined frames
      why: Two copies of the section along the roof, joined node to node: the frames work together.
CASE = Materialize on WI5   # Winterthur station square roof, 2013

Alternative route to WI1 (a substitute for WI1 from T2, not a step of the pipeline):
WI1 = Split(A, k=2, d=?) on P3   # Flat trapezoid
      why: Alternative route: split the tip of the V straight into the two feet A1 and A2 of a flat trapezoid.

## Chiasso shed (Robert Maillart), 1924
P3 = Triangular V-strut   # 2D prototype · signs: AB −, AC −, BC +
V1 = Two-bar hanger   # 2D prototype · signs: AB +, AC +
MA1 = Extend(A, −Z, to ground) on P3   # Y-column
      why: Extend the tip down to the ground, along its reaction: the column.
P4 = Connect(B-C) on V1   # Triangular cable · signs: AB +, AC +, BC −
      why: Close the v with a member between its tops: the two hangers pull inward, so B–C is a strut (−) — the triangular cable P4.
MA2 = Load(C, F=?, −Z) on MA1   # Tilted Y-column
      why: An extra vertical load at the top corner C (F is a sample value). The column is no longer symmetric, so it tilts.
MA3 = Divide(BC, n=8) → Connect(BCi-cable) → Load(BCi, F=?, −Z; A, F=0) on P4   # Beam string
      why: Divide the top strut into eight, post each node down to the cable and move the load onto the seven nodes: the cable takes their funicular shape — the beam string.
MA2b = Duplicate(MA2, n=2) → Flip(YZ, at mid-span) on MA2   # Twin columns
      why: Copy the tilted column and mirror the copy to the other end of the span.
MA4 = ChangeForce(middle post, − → +) on MA3   # Lens truss
      why: The middle post changes from compression to tension; CEM finds the new form: the top chord rises to a ridge.
MA5 = Merge(B=C; C=C′) on MA4   # Lens on Y-columns
      why: The ends of the beam string land on the tops of the two columns.
MA5 += Merge(C=B; C′=C) on MA2b
      why: The tops of the two columns take the ends of the beam string.
MA6 = Array(MA5, n=?, Y, d=?) → Connect(apexes) on MA5   # Bays in 3D
      why: Copies of the frame along the shed, joined at their apexes into a ridge.
CASE = Materialize on MA6   # Chiasso shed (Robert Maillart), 1924

## Related links (not steps)
P1 — P2: loads reversed   # Related, not a step: P2 is P1 with its loads reversed — every member swaps tension and compression.
P3 — P4: loads reversed   # Related, not a step: P4 is P3 with its loads reversed — every member swaps tension and compression.
P1 — P3: Flip(XY, loads)   # Related, not a step: P3 is P1 flipped top to bottom with its loads flipped too — the signs stay the same.
P2 — P4: Flip(XY, loads)   # Related, not a step: P4 is P2 flipped top to bottom with its loads flipped too — the signs stay the same.
MA4 — MA2   # A constraint, not a transformation: the slope of MA2's tie matches the end of the lens truss MA4.
SP1b — SP3   # Related, not a step: SP3 shows one possible collection of the three basic types in a band.
SP1c — SP3   # Related, not a step: SP3 shows one possible collection of the three basic types in a band.
SP1 — SP3   # Related, not a step: SP3 shows one possible collection of the three basic types in a band.
T1 — T2: Rotate(Y, θ=180°)   # Related, not a step: T2 is T1 turned upside down; the red tie stays on the wide side.

## Side links (how the members of a step come in, before they carry force; not steps)
MA3a ⇠ P4: Divide(BC, n=8) → Connect(BCi-cable)
      why: How the posts come in: the strut divided and posts down to the cable, before they carry force (0). Not a step.
MI1a ⇠ HS1: Divide(BC, n=?; mast, n=?) → Connect(BCi-mast i)
      why: How the stays come in: deck and mast divided and stays in, before they carry force (0). Not a step.
ST3a ⇠ P3: Divide(AB, AC, n=2; BC, n=3) → Connect(AB1-BC1; AC1-BC2)
      why: How the branches come in: sides and top divided and branch members in, before they carry force (0). Not a step.
```
