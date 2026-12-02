# Function library and pipelines

Every transformation link in `knowledge-graph.json` is written as calls to a small set of functions, in the spirit of basic Grasshopper components. Each built case can then be read as a short program: 2D prototype → steps → In-Between States → Materialize → built case.

- **Three kinds of function.** *Collective way* functions decide what connects to what (2D → 3D runs mostly on these); *parameter* functions decide where the nodes are; *load* functions put forces in. **CEM** (Combinatorial Equilibrium Modeling) computes equilibrium, and only in the late stage, the last step before Materialize. Signs (+ tension, − compression) and curved shapes are CEM outputs.
- **One function per link**; two only for the allowed pairs (Divide → Connect or Load, Array → Connect, Split → Move, Remove → Connect, Close, Ring or Merge), or any function → CEM in the late stage. One call can act on several objects, separated by `;`.
- **Same template:** the same function with the same parameter names, e.g. `PolarArray(Z, n)`. Each case adds its own value, and "Values used so far" collects them into a range.
- `?` is a value still to fill; `≈` is a measured value. `[diagram to draw]` marks a circle whose diagram is still blank. `[intent: type]` marks a step chosen for an architectural reason.
- `on` names the circles a step starts from; `+=` means a circle has a second incoming link; `(base)` is the part that stays in place when parts are merged. Each step has a `why:` line: what it does in that case.
- **Alternative routes** (dashed links on the page) reach a circle another way and are listed after their pipeline. They are substitutes, not steps.
- The page's **Copy pipelines for an LLM** button produces this same text for the graph as it currently stands.

```text
# Knowledge Graph pipelines: 2D prototype → transformations → In-Between States → Materialize → built case

Axes and node names: X = span, Y = depth, Z = up (as in Rhino). 2D prototypes are drawn in the XZ plane, so a turn inside the drawing is a rotation about Y. Node names are fixed from the prototypes and kept through every step: apex or tip A, supports or base corners B (left) and C (right); in the column P0a and the hanger P0b the support node is O, which splits into B and C. Members are named by their end nodes (AB, AC, BC). Divide numbers its nodes from the first-named end (BC1, BC2 …; BCi = each of them); copies get primes (A′, A″); a ground node takes the name of the node above it with g (Ag).

How a link is written: 1. One function per link. Two only when the first prepares what the second uses — Divide → Connect or Load, Array → Connect (copies, then joined), Split → Move, Remove → Connect, Close, Ring or Merge (replacing members) — or, in the late stage only, when the second is CEM. 2. One call can act on several objects, each with its own values, separated by ;  e.g. Rotate(N, X, θ=+?; N′, X, θ=−?) or Move(A, d1=?; A′, d2=?). 3. Collective-way functions decide what connects to what (2D → 3D runs mostly on these); parameter functions decide where the nodes are; load functions put forces in. CEM computes equilibrium, and only in the late stage: the last step before Materialize, alone or after that step’s function, once the collective way is complete. Signs (+ tension, − compression) and curved shapes are CEM outputs, written on the circle as signs. 4. A special case is the same function with a special value (Divide n=2 = the middle node; Truncate t=0.5; Rotate θ=180°), so equal templates show the family across cases. 5. Order: the symmetric collective way first, then the asymmetry, then the closing it needs. Asymmetry that every copy shares goes before the copy; asymmetry of one copy goes after it. 6. [intent: type] after a function marks a step chosen for an architectural reason (use, span, light, form, site, construction). 7. Write ? for a value still to fill and ≈ for a measured one; name every number (n=, t=, θ=, d=, s=, F=). 8. Where parts join, the link from the part that stays in place says base (or one function done to it, such as Remove of its ties); every other part comes in with Merge. 9. Each link also has a note: what this step does in this case. The function definition is shared; the note is specific. 10. An alternative route (dashed link) reaches the same circle another way, with the same grammar. It is a substitute for the main route, not a step of it, and is listed after the pipeline.

## Functions
### Collective way
F1 Divide(edge, n): Add n − 1 nodes on a member, splitting it into n equal parts. The member is named by its two end nodes (AB, BC).
   1. Pick the member by its end nodes, e.g. BC.
   2. Add the nodes BC1 … BC(n−1), numbered from the first-named end (B). BCi means each of them.
   3. Replace BC by the n short members B–BC1, …, BC(n−1)–C.
   4. Special value: n = 2 gives one node, BC1, the midpoint.
   Grasshopper: Divide Curve. Equilibrium: Kept: the new nodes are straight-through joints. Using them (Connect, Load) is the second function of the same link.
   Values used so far: n: 2, ? ×4, 8, 3
F2 Connect(path; path …): Add members along a path of existing nodes, written in trail order: from the loaded node toward the support (CEM sequence order).
   1. Write each path as node names joined by -, e.g. A-BC1-ground.
   2. ground at the end of a path adds a new support node straight below the last node (named after it with g, e.g. Ag); h= gives its height if it is not on the ground.
   3. ring: a, b, c … closes the path back to its first node.
   4. Several paths are separated by ; or listed with commas.
   Grasshopper: Line / Polyline (closed). Equilibrium: Re-check: a new member is a new load path. In CEM a path from a loaded node to a support is a trail; a member between two trails is a deviation edge, whose sign you choose.
   Values used so far: h: ?
F3 Close(a, b): Add the closing member between two free ends that stand on separate supports — the member equilibrium needs.
   1. When: two members meet at an angle and stand on separate supports, a ^ (compression) or a v (tension).
   2. Add the member a–b between their free ends, e.g. Close(B, C).
   3. Why: the horizontal parts of the two member forces no longer cancel; the closing member takes them — a tie (+) under a ^, a strut (−) over a v.
   Grasshopper: Line. Equilibrium: The closing member’s sign follows from the ^ or v it closes; CEM confirms it.
F4 Ring(nodes | each level): Join the outer nodes of one level in a closed loop, after a 2D type has been copied around an axis.
   1. When: a 2D type has been copied around an axis (PolarArray, or Rotate with copy).
   2. List the nodes in order around the axis, e.g. Ring(B, B′, C, C′), or write each level.
   3. Usually after Remove of the ties that crossed the axis.
   4. Why: each copy’s sideways push or pull has no partner in its own plane any more; the ring collects them — tension where they push out, compression where they pull in.
   Grasshopper: Polyline (closed). Equilibrium: Ring forces come from CEM: + where the copies push outward, − where they pull inward.
F5 Extend(node, dir, d): Add a new member from a node to a new free node at distance d: a hanger or outrigger that carries a load, or a node that the next step connects to. A support uses Connect(…-ground); a longer existing member uses Lengthen; a node that takes copies of another node’s members uses Split.
   1. Pick the node v and the direction (e.g. −Z).
   2. Add the node e = v + d·dir and the member v–e.
   3. Name the new node (e.g. T) when a later step connects to it; put a load on it when it carries one (e.g. a floor).
   Grasshopper: Line SDL. Equilibrium: Re-check: the new member brings its load back to v — tension for a hanger, compression for a prop.
   Values used so far: d: ?
F6 Remove(members): Delete members (or nodes with their members).
   1. Pick the members by their end nodes (e.g. BC) or by a short name (cross ties).
   2. Delete them; a node left with no members is deleted too.
   Grasshopper: Cull. Equilibrium: Re-check: the structure may become a mechanism; Close and Ring say what has to come back.
F7 Truncate(node, t): Cut a corner: replace a node by two nodes on its two members and join them with a new member.
   1. Pick the corner A and its members AB, AC.
   2. Add A1 on AB and A2 on AC at fraction t from A (t = 0.5: the midpoints).
   3. Connect A1–A2 and give the load or support of A to A1 and A2, half each.
   4. Remove A.
   Grasshopper: Evaluate Curve (t) + Line + Cull. Equilibrium: Re-check: the new member A1A2 takes the force that turned the corner. CEM gives its sign.
   Values used so far: t: 0.5 ×2
F8 Branch(node, k, t): Gather the members of a fan into k groups; each group meets at a new branch node joined back to the fan node by one member.
   1. Pick the fan node A and its members.
   2. Group them (k = 2: left and right halves; k = 3: symmetric pairs).
   3. Add each branch node at fraction t along its group’s mean direction from A, re-attach the group to it, and connect A to it.
   Grasshopper: Move + Line. Equilibrium: Re-check: a branch is straight when it points along the resultant of its group’s loads; CEM finds that direction.
   Values used so far: k: 3, 2 · t: ? ×2
F9 Split(node, k): Turn one node into k nodes at the same place, so they can move apart. Each member stays with one copy or is copied to each (P0b → V1: the one hanger becomes the two arms of the V).
   1. Pick the node and name the copies: A′, A″ (or B and C when the node O splits into the two supports; a copy that a later step uses can get its own name, e.g. T).
   2. Say which members each copy keeps: a member goes with one copy, or is copied to each. The note of the link says it for that case.
   3. Share the load or support among the copies. The Move that follows says where each copy goes.
   Grasshopper: Duplicate point. Equilibrium: Re-check: the copies no longer pass force between them, so each needs its own support or a closing member (Close).
   Values used so far: k: 2 ×5
F10 Merge(part: a=A, b=B): Bring another part in: place it so its named nodes land on the target nodes, then make each pair one node. Replaces Orient + Superpose.
   1. Name the part, then pairs part node = target node, e.g. Merge(T2: A1=A1, A2=A2).
   2. One pair moves the part; two pairs move, turn and scale it.
   3. Each pair becomes one node; loads and forces at it add up.
   4. The link from the part that stays in place is written base. Several parts can come in one call, separated by ;.
   Grasshopper: Orient (2 points) + Combine & Clean. Equilibrium: Re-check at the merged nodes: forces add, and where two systems share nodes the signs can alternate. CEM gives them.
   Values used so far: KB6: ?: ? · ?: ? ×2 · T2: A1: A1 · A2: A2 · T1′: B: B · C: C, last · MA2 ×2: C: lens end · Ag: ? · KB7: ?: ? · SP4b: first: Q2 · last: Q3, Q4, Q1, high end · SP4c: first: Q3 · SP4d: first: Q4 · SP4e: feet: wall tops · SO1: first: low end · IG5: B: first
F11 Array(dir, n, d, s, join): Make n equal copies along a direction, spaced d; copies that touch or cross share a node there. Options: s grades the copies’ size; join=node ties that node of each copy to the next (a ridge).
   1. Pick the direction (X, Y or Z), the count n and the spacing d (default: the width, so copies just touch).
   2. Copy the diagram n − 1 times, each moved by d.
   3. Where copies touch or their members cross, put one shared node.
   4. s = ? scales the copies step by step (graded); leave it out for equal copies.
   5. join = A adds a member from each copy’s A to the next copy’s A (e.g. the ridge of a shed).
   Grasshopper: Linear Array (+ Scale). Equilibrium: Each copy is balanced on its own; at shared nodes their forces add, so re-check those.
   Values used so far: n: ? ×5, 2 ×3, 7, 13 · join: apex · d: ?
F12 PolarArray(part, axis, n): Make n copies of a part turned by 360°/n (or a given angle) about an axis: Z, or any line through two nodes, such as a branch. Nodes on the axis merge. The usual 2D → 3D step; repeat it about a new axis for branching (trees).
   1. Pick the axis and the count n.
   2. Copy the diagram n − 1 times, each turned a further 360°/n.
   3. Merge the nodes on the axis: in CEM they are one node where the trails of all copies meet, and their forces add.
   4. The outer nodes may need a Ring.
   Grasshopper: Polar Array. Equilibrium: Each copy stays balanced in its own plane; at the shared axis node the forces add (CEM). Sideways pushes at the outer nodes need a Ring.
   Values used so far: n: 6, ? ×2 · axis: trunk, branch
### Parameter
F13 Move(nodes, vector): Translate chosen nodes; the members attached to them follow.
   1. Pick the nodes.
   2. Move each by the vector (e.g. −X, d=?).
   3. Members keep their end nodes, so they stretch and turn.
   Grasshopper: Move. Equilibrium: Re-check: member directions change, so forces change and a sign can flip.
   Values used so far: d1: ? ×3 · d2: ? ×3 · d: ? ×5 · dz: ?
F14 Lengthen(member, d | to ground): Make an existing member longer: its end node moves along the member’s own direction (a bigger span, a longer mast or arm).
   1. Pick the member and its free end.
   2. Move that end along the member by d, or until it reaches the ground (it becomes a support).
   Grasshopper: Extend Curve. Equilibrium: Re-check: the geometry changes; in MA3 → MA4 a longer middle post turns from compression to tension.
   Values used so far: d: ? ×3 · d_i: ?
F15 Scale(sx, sz | s, origin): Stretch the whole diagram (or a named part) about an origin, with one factor or one per axis.
   1. Pick the origin and the factors (s, or sx, sy, sz).
   2. Move every node p to o + (sx(p − o)x, sy(p − o)y, sz(p − o)z).
   Grasshopper: Scale / Scale NU. Equilibrium: Kept, signs unchanged (a parallel projection). Force sizes change with the proportions.
   Values used so far: sx: ? · sz: ? · s: ?
F16 Rotate(part, axis, θ, copy, gravity): Turn the diagram, or the part named first, about an axis by θ. With copy the original stays too and nodes on the axis merge: then it changes the collective way.
   1. Pick what turns (default: everything), the axis and θ.
   2. Loads turn with the shape; write gravity when they stay vertical.
   3. copy keeps the original as well (e.g. two crossed frames sharing the apex).
   Grasshopper: Rotate / Rotate Axis. Equilibrium: Kept when the loads turn too. With gravity the loads stay vertical, so re-check: a sign can flip.
   Values used so far: θ: 180° ×2, 90° ×3, +?, −?, ? ×6, ±?
F17 Mirror(plane, copy, loads mirrored): Reflect the diagram in a plane; with copy the original stays too and nodes on the plane merge.
   1. Pick the plane (YZ vertical, XY horizontal).
   2. Reflect every node. By default loads keep pointing down, so in a horizontal plane every sign flips (T3 → MA3).
   3. loads mirrored: the loads turn too, so the signs stay (T3 → IG3: the lower arch is pushed up and stays in compression).
   4. copy keeps both halves (e.g. a lens of two arches).
   Grasshopper: Mirror. Equilibrium: In a vertical plane: forces unchanged. In a horizontal plane with loads still down every sign flips, C↔T (Hooke’s hanging chain).
### Load
F18 Load(node, F, dir): Add or change a load at a node. An extra load on one side is how asymmetry enters; CEM gives the new shape and signs.
   1. Pick the node(s), e.g. C or ABi.
   2. Write the size F = ? (a sample value is fine) and the direction (−Z = down).
   Grasshopper: Vector (CEM load). Equilibrium: Re-check: in CEM the form follows the loads — a funicular curve, a tilted column.
   Values used so far: F: ? ×4, R/4
F19 FlipLoad(): Reverse every load, and so every reaction.
   1. Multiply every load by −1.
   2. Supports stay; their reactions reverse.
   Grasshopper: Negative (vector × −1). Equilibrium: Kept, and every member force changes sign: compression becomes tension.
### Equilibrium (CEM)
F20 CEM(goal): Run CEM (Combinatorial Equilibrium Modelling) on the finished diagram, in the late stage just before Materialize: from its topology, trail lengths, deviation signs and loads it returns the shape and every sign. The goal says what it settles or optimises.
   1. Build the topology in CEM: trails from each loaded node to its support, deviation edges between trails, loads, supports.
   2. Choose the deviation signs (the combinatorial part) and the goal, e.g. funicular, middle post in tension, alternating signs.
   3. Read back the shape and the signs; write the signs on the circle.
   4. Late stage only: it is the last step before Materialize, alone or after that link’s own function (e.g. Merge(…) → CEM(box)).
   Grasshopper: CEM for Grasshopper (or compas_cem in Python). Equilibrium: This is where equilibrium is computed, not assumed: curves, tilts, branch nodes and signs are its outputs.
Materialize: from the last diagram to the built case (material, sections, joints). Not a geometric function.

## HSBC Main Building, 1985
P0a = Column   # 2D prototype · signs: AO −
SP1 = Split(O, k=2) → Move(B, −X, d=?; C, +X, d=?) on P0a   # Two-bar strut · signs: AB −, AC −
      why: Split the support O of the column into two nodes, B and C, and move them apart: the column becomes a ^ of two struts. Same template as P0b → V1.
P1 = Close(B, C) on SP1   # Triangular arch · signs: AB −, AC −, BC +
      why: Close: the two struts push their supports outward, so the tie B–C closes the ^ into the triangular arch P1 (tie +).
P2 = FlipLoad() on P1   # Triangular tent · signs: AB +, AC +, BC −
      why: Reverse the apex load: the sides change from compression to tension and the tie becomes a strut.
HS1 = Divide(BC, n=2) → Connect(A-BC1-ground) on P2   # Umbrella
      why: Divide BC at its midpoint BC1 (the special value n = 2), then connect the apex A through BC1 down to a new ground support: the mast. Same family as MI1, ST1 and MA3 (Divide, then Connect).
HS2 = Array(X, n=2) on HS1   # Twin umbrellas
      why: Two umbrellas side by side, sharing the corner between them.
HS3 = Extend(B, C, −Z, d=?) on HS2   # Hung floors
      why: Hangers drop from the corners B and C of each umbrella to new free nodes that carry the floor loads; d is the hung height.
HS4 = Scale(s=?) on HS3   # Scaled tier
      why: Scale the hung tier.
HS5 = Lengthen(masts, to ground) on HS4   # Masts to ground
      why: Lengthen the masts down to the ground.
HS6 = Array(Z, n=?) → CEM(masts and hangers) on HS5   # Stacked tiers
      why: Late stage: stack the tiers on the masts, then CEM gives the forces in masts and hangers.
CASE = Materialize on HS6   # HSBC Main Building, 1985

## Millau Viaduct, 2004
P0a = Column   # 2D prototype · signs: AO −
SP1 = Split(O, k=2) → Move(B, −X, d=?; C, +X, d=?) on P0a   # Two-bar strut · signs: AB −, AC −
      why: Split the support O of the column into two nodes, B and C, and move them apart: the column becomes a ^ of two struts. Same template as P0b → V1.
P1 = Close(B, C) on SP1   # Triangular arch · signs: AB −, AC −, BC +
      why: Close: the two struts push their supports outward, so the tie B–C closes the ^ into the triangular arch P1 (tie +).
P2 = FlipLoad() on P1   # Triangular tent · signs: AB +, AC +, BC −
      why: Reverse the apex load: the sides change from compression to tension and the tie becomes a strut.
HS1 = Divide(BC, n=2) → Connect(A-BC1-ground) on P2   # Umbrella
      why: Divide BC at its midpoint BC1 (the special value n = 2), then connect the apex A through BC1 down to a new ground support: the mast. Same family as MI1, ST1 and MA3 (Divide, then Connect).
MI1 = Divide(BC, n=?) → Connect(A-BCi) on HS1   # Cable fan
      why: Divide the deck BC and stay each deck node BCi from the mast top A: a cable fan. The same template as Stuttgart P3 → ST1.
MI2 = Lengthen(mast, d=?) on MI1   # Tall pylon
      why: Lengthen the pylon below the deck into a tall pier.
MI3 = Array(X, n=7) → CEM(stays) on MI2   # Seven pylons
      why: Late stage: repeat the pylon seven times along the deck, then CEM gives the stay forces.
CASE = Materialize on MI3   # Millau Viaduct, 2004

## Serpentine Gallery Pavilion, 2002
P0a = Column   # 2D prototype · signs: AO −
SP1 = Split(O, k=2) → Move(B, −X, d=?; C, +X, d=?) on P0a   # Two-bar strut · signs: AB −, AC −
      why: Split the support O of the column into two nodes, B and C, and move them apart: the column becomes a ^ of two struts. Same template as P0b → V1.
P1 = Close(B, C) on SP1   # Triangular arch · signs: AB −, AC −, BC +
      why: Close: the two struts push their supports outward, so the tie B–C closes the ^ into the triangular arch P1 (tie +).
SP2 = Split(A, k=2) → Move(A′, d1=?; A″, d2=?) on SP1   # Split apex
      why: Split the apex A into A′ and A″, one bar each, with the load shared; then move each end its own way. The bars no longer meet at one point, as in the Serpentine band.
P2 = FlipLoad() on P1   # Triangular tent · signs: AB +, AC +, BC −
      why: Reverse the apex load: the sides change from compression to tension and the tie becomes a strut.
SP3 = Array(X, n=?, d<w) on SP2   # Overlapping band
      why: Struts in a row, spaced closer than their width: the copies cross, and where bars cross they share a node (n = 5 in your sketch).
IG1 = Connect(B-ground, C-ground; h=?) on P2   # Tent on legs
      why: Stand the tent on legs from its two base corners; h is the leg height.
SP4a = Rotate(bars, Y, θ=?; gravity) on SP3   # Wall A
      why: One face of the box: the band with its bars turned to this face's angles while the loads stay vertical. Fill θ for this face.
SP4b = Rotate(bars, Y, θ=?; gravity) on SP3   # Wall B
      why: One face of the box: the band with its bars turned to this face's angles while the loads stay vertical. Fill θ for this face.
SP4c = Rotate(bars, Y, θ=?; gravity) on SP3   # Wall C
      why: One face of the box: the band with its bars turned to this face's angles while the loads stay vertical. Fill θ for this face.
SP4d = Rotate(bars, Y, θ=?; gravity) on SP3   # Wall D
      why: One face of the box: the band with its bars turned to this face's angles while the loads stay vertical. Fill θ for this face.
SP4e = Rotate(Z, θ=90°, copy) on IG1   # Crossed frames
      why: Cross the frame with a copy turned 90° about the vertical axis; the apex on the axis is shared. The same step as Khudi Bari P1 → KB2.
SP5 = SP4a (base)   # Folded lattice box
      why: Wall A stays in place; its first and last base nodes are the plan corners Q1 and Q2.
SP5 += Merge(SP4b: first=Q2, last=Q3) → CEM(box) on SP4b
      why: Late stage: wall B lands on its plan corners, then CEM checks the box with all four faces and the roof.
SP5 += Merge(SP4c: first=Q3, last=Q4) → CEM(box) on SP4c
      why: Late stage: wall C lands on its plan corners, then CEM checks the box with all four faces and the roof.
SP5 += Merge(SP4d: first=Q4, last=Q1) → CEM(box) on SP4d
      why: Late stage: wall D lands on its plan corners, then CEM checks the box with all four faces and the roof.
SP5 += Merge(SP4e: feet=wall tops) → CEM(box) on SP4e
      why: Late stage: the crossed frames land on the wall tops, then CEM checks the whole box.
CASE = Materialize on SP5   # Serpentine Gallery Pavilion, 2002

## Khudi Bari, 2020
P0a = Column   # 2D prototype · signs: AO −
SP1 = Split(O, k=2) → Move(B, −X, d=?; C, +X, d=?) on P0a   # Two-bar strut · signs: AB −, AC −
      why: Split the support O of the column into two nodes, B and C, and move them apart: the column becomes a ^ of two struts. Same template as P0b → V1.
P1 = Close(B, C) on SP1   # Triangular arch · signs: AB −, AC −, BC +
      why: Close: the two struts push their supports outward, so the tie B–C closes the ^ into the triangular arch P1 (tie +).
KB1 = Rotate(Z, θ=90°) on P1   # Triangle turned 90°
      why: Turn the triangle from plane N into plane M, 90° about the vertical axis.
KB2 = Rotate(Z, θ=90°, copy) on P1   # Crossed triangles
      why: Rotate with copy: P1 stays and a copy turned 90° is added; the apex on the axis is shared. The copy alone is KB1.
KB3 = Remove(BC, B′C′) → Ring(B, B′, C, C′) on KB2   # Subsystem 1
      why: Take out the two ties that cross under the apex and tie the four feet with one ring instead (ring +).
KB4 = Array(X, n=2) on KB1   # Twin frames
      why: Repeat the turned triangle KB1 in a parallel plane M′: twin frames.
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
KB8 += Merge(KB6: ?=?, ?=?) → CEM(subsystems) on KB6
      why: Late stage: bring Subsystem 2 in by two node pairs (fill them), then CEM checks the three subsystems together.
KB8 += Merge(KB7: ?=?, ?=?) → CEM(subsystems) on KB7
      why: Late stage: bring Subsystem 3 in by two node pairs (fill them), then CEM checks the three subsystems together.
CASE = Materialize on KB8   # Khudi Bari, 2020

## Stuttgart Airport terminal, 1991
P0a = Column   # 2D prototype · signs: AO −
SP1 = Split(O, k=2) → Move(B, −X, d=?; C, +X, d=?) on P0a   # Two-bar strut · signs: AB −, AC −
      why: Split the support O of the column into two nodes, B and C, and move them apart: the column becomes a ^ of two struts. Same template as P0b → V1.
P1 = Close(B, C) on SP1   # Triangular arch · signs: AB −, AC −, BC +
      why: Close: the two struts push their supports outward, so the tie B–C closes the ^ into the triangular arch P1 (tie +).
P3 = Rotate(Y, θ=180°) on P1   # Triangular V-strut · signs: AB −, AC −, BC +
      why: Turn the triangle upside down in its plane, loads included: every force stays the same and the apex becomes the support at the tip.
ST3a = Divide(BC, n=3) → Connect(A-BCi) on P3   # Two-branch fan
      why: Divide the top tie BC in three and join each load node to the tip A: a fan of four bars. Same template as HSBC P2 → HS1, Millau HS1 → MI1 and Chiasso P4 → MA3 (Divide, then Connect).
ST3 = Branch(A, k=2, halves, t=?) on ST3a   # Y-branch tree
      why: Gather the four bars into a left and a right pair; each pair meets at its own branch node, joined back to the tip A: the Y-branch tree.
ST5 = Load(roof nodes, F=R/4, −Z) on ST3   # Tree under a sloped roof
      why: An extra, uneven distributed load on the sloped roof (R/4 at each roof node): the tree turns asymmetric. CEM places the branch nodes in the late stage (ST5b → ST6).
ST5b = PolarArray(branches, axis=trunk, n=?) on ST5   # Branches turned
      why: Copy the branches around the trunk: the trunk node is shared, and in CEM all branch trails meet there.
ST6 = PolarArray(twigs, axis=branch, n=?) → CEM(branch nodes) on ST5b   # Tree in 3D
      why: Late stage: copy the twigs around each branch, then CEM finds the branch nodes for the uneven load so every bar is straight.
CASE = Materialize on ST6   # Stuttgart Airport terminal, 1991

## Sendai Mediatheque, 2001
P0a = Column   # 2D prototype · signs: AO −
SP1 = Split(O, k=2) → Move(B, −X, d=?; C, +X, d=?) on P0a   # Two-bar strut · signs: AB −, AC −
      why: Split the support O of the column into two nodes, B and C, and move them apart: the column becomes a ^ of two struts. Same template as P0b → V1.
P1 = Close(B, C) on SP1   # Triangular arch · signs: AB −, AC −, BC +
      why: Close: the two struts push their supports outward, so the tie B–C closes the ^ into the triangular arch P1 (tie +).
P3 = Rotate(Y, θ=180°) on P1   # Triangular V-strut · signs: AB −, AC −, BC +
      why: Turn the triangle upside down in its plane, loads included: every force stays the same and the apex becomes the support at the tip.
T1 = Truncate(A, t=0.5) on P1   # Arch-cable trapezoid
      why: Cut the apex A at the midpoints of AB and AC (new nodes A1, A2) and join them. The apex load becomes two equal loads; CEM gives the sign of A1A2 (compression here): the arch-cable trapezoid.
T2 = Truncate(A, t=0.5) on P3   # Arch-cable inverted
      why: Cut the bottom tip A at the midpoints of its two legs (A1, A2) and join them. The single support becomes two.
SM1 = T1 (base)   # 2D column
      why: T1 stays in place at the bottom of the column.
SM1 += Merge(T2: A1=A1, A2=A2; T1′: B=B, C=C) on T2
      why: Stack T2 on T1 at the waist (their narrow chords A1A2 become one), then a copy T1′ on T2 at the wide level (B, C): struts at the waists, ties at the wide levels.
SM2 = PolarArray(Z, n=6) on SM1   # Hexagonal column
      why: Turn the 2D column six times, evenly, about the vertical axis.
SM3 = Remove(cross ties) → Ring(each level) on SM2   # Ringed tube
      why: Take out the ties that cross the column and tie the outer nodes of every level with a hexagonal ring: a hollow tube.
SM4 = Array(plan, n=13, d=?) → CEM(irregular tubes) on SM3   # Several tubes
      why: Late stage: place copies of the tube at their plan positions, each with its own size and tilt, then CEM checks the irregular tubes with the floor slabs.
CASE = Materialize on SM4   # Sendai Mediatheque, 2001

## David S. Ingalls Rink, 1958
P0a = Column   # 2D prototype · signs: AO −
SP1 = Split(O, k=2) → Move(B, −X, d=?; C, +X, d=?) on P0a   # Two-bar strut · signs: AB −, AC −
      why: Split the support O of the column into two nodes, B and C, and move them apart: the column becomes a ^ of two struts. Same template as P0b → V1.
P1 = Close(B, C) on SP1   # Triangular arch · signs: AB −, AC −, BC +
      why: Close: the two struts push their supports outward, so the tie B–C closes the ^ into the triangular arch P1 (tie +).
P2 = FlipLoad() on P1   # Triangular tent · signs: AB +, AC +, BC −
      why: Reverse the apex load: the sides change from compression to tension and the tie becomes a strut.
T3a = Divide(AB, AC, n=?) → Load(ABi, ACi, F=?) on P1   # Parabolic arch
      why: Divide the two sides and load their nodes: CEM gives the funicular shape, a parabolic arch over the tie. Nothing to draw by hand.
IG1 = Connect(B-ground, C-ground; h=?) on P2   # Tent on legs
      why: Stand the tent on legs from its two base corners; h is the leg height.
T3b = Move(ABi, ACi, dz=?) on T3a   # Funicular arch · signs: arch −, BC +
      why: Move the side nodes up onto the parabola of the spread loads: the funicular arch. The shape is checked by CEM in the late stage of each pipeline that uses it.
IG2 = Array(Y, n=?) on IG1   # Frames along the spine
      why: Repeat the frame along the spine, evenly. Same template as Sofiero P4 → SO1.
T3 = Divide(BC, n=?) → Connect(ABi-BCi; ACi-BCi) on T3b   # Arch-cable tied arch
      why: Divide the tie and hang it from the arch nodes: the loads now sit on the deck (the tie) and hangers carry them up to the arch — the tied arch.
IG3 = Mirror(XY, copy, loads mirrored) on T3   # Lens of two arches
      why: Mirror a copy below the middle line and turn its loads too: the loads push down on the upper arch and up on the lower one, so both arches are in compression, with hangers between them — the lens. The middle line lies on the long axis that IG4 turns the arches about.
IG4 = Rotate(arches, X, θ=±?) on IG3   # Arches turned apart
      why: Turn the two arches apart about the long axis, as Khudi Bari leans its two frames apart.
IG5 = Load(roof nodes, F=?, −Z) on IG4   # Loaded roof
      why: Its own step: the roof load (snow, roofing) goes on the nodes of the cable net, straight down. Nothing changes in what connects to what.
IG6 = Merge(IG5: B=first, C=last) on IG5   # Curved cables
      why: Change of collective way: bring the loaded arches and their cable net in, so their ends B and C land on the first and last frame of the spine. The cables now run along the top lines of the frames.
IG6 += Remove(BC) → CEM(cables curve; top cable +) on IG2
      why: The frames stay in place (base) and lose their base struts BC: a change of collective way — the arches of IG4 take over. Late stage: CEM finds the form of the whole roof, so the top red lines of the frames, now the cables, curve; the top cable is in tension.
CASE = Materialize on IG6   # David S. Ingalls Rink, 1958

## Sofiero Footbridge, 2018
P0a = Column   # 2D prototype · signs: AO −
P0b = Hanger   # 2D prototype · signs: OA +
SP1 = Split(O, k=2) → Move(B, −X, d=?; C, +X, d=?) on P0a   # Two-bar strut · signs: AB −, AC −
      why: Split the support O of the column into two nodes, B and C, and move them apart: the column becomes a ^ of two struts. Same template as P0b → V1.
V1 = Split(O, k=2) → Move(B, −X, d=?; C, +X, d=?) on P0b   # Two-bar hanger · signs: AB +, AC +
      why: Split the support O of the hanger into B and C and move them apart: a v of two members in tension. Same template as P0a → SP1.
P1 = Close(B, C) on SP1   # Triangular arch · signs: AB −, AC −, BC +
      why: Close: the two struts push their supports outward, so the tie B–C closes the ^ into the triangular arch P1 (tie +).
P2 = FlipLoad() on P1   # Triangular tent · signs: AB +, AC +, BC −
      why: Reverse the apex load: the sides change from compression to tension and the tie becomes a strut.
P3 = Rotate(Y, θ=180°) on P1   # Triangular V-strut · signs: AB −, AC −, BC +
      why: Turn the triangle upside down in its plane, loads included: every force stays the same and the apex becomes the support at the tip.
T3a = Divide(AB, AC, n=?) → Load(ABi, ACi, F=?) on P1   # Parabolic arch
      why: Divide the two sides and load their nodes: CEM gives the funicular shape, a parabolic arch over the tie. Nothing to draw by hand.
P4 = FlipLoad() on P3   # Triangular cable · signs: AB +, AC +, BC −
      why: Reverse the loads: the V's sides change from compression to tension and the top tie becomes a strut.
P4 += Rotate(Y, θ=180°) on P2
      why: Turn the tent upside down in its plane, loads included: every force stays the same.
P4 += Close(B, C) on V1
      why: Close: the two hangers pull their supports inward, so the strut B–C closes the v into the triangular cable P4 (strut −).
T3b = Move(ABi, ACi, dz=?) on T3a   # Funicular arch · signs: arch −, BC +
      why: Move the side nodes up onto the parabola of the spread loads: the funicular arch. The shape is checked by CEM in the late stage of each pipeline that uses it.
T3 = Divide(BC, n=?) → Connect(ABi-BCi; ACi-BCi) on T3b   # Arch-cable tied arch
      why: Divide the tie and hang it from the arch nodes: the loads now sit on the deck (the tie) and hangers carry them up to the arch — the tied arch.
MA3 = Divide(BC, n=8) → Connect(BCi-cable) on P4   # Beam string
      why: Divide the top strut BC into eight; the seven nodes BCi carry the loads. Posts from each BCi down to the cable: CEM gives the cable its funicular (parabolic) shape.
MA3 += Mirror(XY) on T3
      why: Mirror in the horizontal plane with the loads still pointing down: every sign flips (Hooke). The arch hangs as a cable, the tie becomes the strut — the beam string MA3.
SO2 = Rotate(Y, θ=?; gravity) on MA3   # Sloped beam string
      why: Tilt the beam string to follow the slope while the loads stay vertical.
SO2a = Split(BCi, k=2) → Move(BCi′, d1=?; BCi″, d2=?) on SO2   # Posts split into Vs
      why: Split the top of every post (BCi on the top chord) in two, as P0b → V1 splits the support of the hanger: the post is copied, so it becomes a V; the chord to the left stays with BCi′ and the chord to the right with BCi″. Move the two copies apart along the chord.
SO3 = Close(BCi′, BCi″) → CEM(alternating signs) on SO2a   # Truss on a slope
      why: Close each V with a member on top, as V1 → P4: the chord is whole again and every V is a triangle — the same triangles that SO1 brings in by Merge on the alternative route. A change of collective way inside SO2 instead of a second part. CEM gives the alternating signs.
CASE = Materialize on SO3   # Sofiero Footbridge, 2018

Alternative route to SO3 (a substitute for SO3 from SO2a, not a step of the pipeline):
SO1 = Array(X, n=?) on P4   # Graded triangles
      why: Repeat the triangle along the span, evenly. Same template as Ingalls IG1 → IG2.
SO3 = SO2 (base)   # Truss on a slope
      why: The sloped beam string stays in place; the graded triangles come in as its web.
SO3 += Merge(SO1: first=low end, last=high end) → CEM(alternating signs) on SO1
      why: The triangles become the web between the chords. Where the two systems share nodes along the span, the forces alternate in sign; CEM gives them.

## Chiasso shed (Robert Maillart), 1924
P0a = Column   # 2D prototype · signs: AO −
P0b = Hanger   # 2D prototype · signs: OA +
SP1 = Split(O, k=2) → Move(B, −X, d=?; C, +X, d=?) on P0a   # Two-bar strut · signs: AB −, AC −
      why: Split the support O of the column into two nodes, B and C, and move them apart: the column becomes a ^ of two struts. Same template as P0b → V1.
V1 = Split(O, k=2) → Move(B, −X, d=?; C, +X, d=?) on P0b   # Two-bar hanger · signs: AB +, AC +
      why: Split the support O of the hanger into B and C and move them apart: a v of two members in tension. Same template as P0a → SP1.
P1 = Close(B, C) on SP1   # Triangular arch · signs: AB −, AC −, BC +
      why: Close: the two struts push their supports outward, so the tie B–C closes the ^ into the triangular arch P1 (tie +).
P2 = FlipLoad() on P1   # Triangular tent · signs: AB +, AC +, BC −
      why: Reverse the apex load: the sides change from compression to tension and the tie becomes a strut.
P3 = Rotate(Y, θ=180°) on P1   # Triangular V-strut · signs: AB −, AC −, BC +
      why: Turn the triangle upside down in its plane, loads included: every force stays the same and the apex becomes the support at the tip.
T3a = Divide(AB, AC, n=?) → Load(ABi, ACi, F=?) on P1   # Parabolic arch
      why: Divide the two sides and load their nodes: CEM gives the funicular shape, a parabolic arch over the tie. Nothing to draw by hand.
MA1 = Connect(A-ground) on P3   # Y-column
      why: Connect the tip A down to a new ground support: the V becomes a Y-column.
P4 = FlipLoad() on P3   # Triangular cable · signs: AB +, AC +, BC −
      why: Reverse the loads: the V's sides change from compression to tension and the top tie becomes a strut.
P4 += Rotate(Y, θ=180°) on P2
      why: Turn the tent upside down in its plane, loads included: every force stays the same.
P4 += Close(B, C) on V1
      why: Close: the two hangers pull their supports inward, so the strut B–C closes the v into the triangular cable P4 (strut −).
T3b = Move(ABi, ACi, dz=?) on T3a   # Funicular arch · signs: arch −, BC +
      why: Move the side nodes up onto the parabola of the spread loads: the funicular arch. The shape is checked by CEM in the late stage of each pipeline that uses it.
MA2 = Load(C, F=?, −Z) on MA1   # Tilted Y-column
      why: An extra vertical load at the top corner C (F is a sample value). The column is no longer symmetric; CEM gives the tilt.
T3 = Divide(BC, n=?) → Connect(ABi-BCi; ACi-BCi) on T3b   # Arch-cable tied arch
      why: Divide the tie and hang it from the arch nodes: the loads now sit on the deck (the tie) and hangers carry them up to the arch — the tied arch.
MA3 = Divide(BC, n=8) → Connect(BCi-cable) on P4   # Beam string
      why: Divide the top strut BC into eight; the seven nodes BCi carry the loads. Posts from each BCi down to the cable: CEM gives the cable its funicular (parabolic) shape.
MA3 += Mirror(XY) on T3
      why: Mirror in the horizontal plane with the loads still pointing down: every sign flips (Hooke). The arch hangs as a cable, the tie becomes the strut — the beam string MA3.
MA4 = Lengthen(middle post, d=?) on MA3   # Lens truss
      why: Lengthen the middle post: the top chord rises to a ridge. Its length is found by the CEM step at the end (MA5 → MA6): cable and middle post in tension.
MA5 = MA4 (base)   # Lens on Y-columns
      why: The lens truss MA4 stays in place; the two Y-columns are merged under its ends.
MA5 += Merge(MA2 ×2: C=lens end, Ag=?) on MA2
      why: Bring a tilted Y-column under each end of the lens truss: its corner C on the lens end, its foot Ag on the ground point. Fill the ground points.
MA6 = Array(Y, n=?, join=apex) → CEM(ridge sign; cable and middle post +) on MA5   # Bays in 3D
      why: Late stage: repeat the frame along the shed and tie the apexes into a ridge, then CEM judges the ridge and sets the middle post so cable and post are in tension.
CASE = Materialize on MA6   # Chiasso shed (Robert Maillart), 1924

## Winterthur station square roof, 2013
P0a = Column   # 2D prototype · signs: AO −
SP1 = Split(O, k=2) → Move(B, −X, d=?; C, +X, d=?) on P0a   # Two-bar strut · signs: AB −, AC −
      why: Split the support O of the column into two nodes, B and C, and move them apart: the column becomes a ^ of two struts. Same template as P0b → V1.
P1 = Close(B, C) on SP1   # Triangular arch · signs: AB −, AC −, BC +
      why: Close: the two struts push their supports outward, so the tie B–C closes the ^ into the triangular arch P1 (tie +).
P3 = Rotate(Y, θ=180°) on P1   # Triangular V-strut · signs: AB −, AC −, BC +
      why: Turn the triangle upside down in its plane, loads included: every force stays the same and the apex becomes the support at the tip.
T2 = Truncate(A, t=0.5) on P3   # Arch-cable inverted
      why: Cut the bottom tip A at the midpoints of its two legs (A1, A2) and join them. The single support becomes two.
WI1 = Scale(sx=?, sz=?) on T2   # Flat trapezoid
      why: Stretch the inverted trapezoid flat and wide (about 2 and 0.4 in your sketch).
WI2 = Connect(A1-ground, A2-ground) on WI1   # Canopy on posts
      why: Stand the two bottom nodes A1 and A2 on posts down to the ground.
WI2a = Lengthen(AC, +X, d=?) [intent: use] on WI2   # Long arm [intent]
      why: Asymmetry first, in the section: the arm towards C becomes long so people waiting stay under the roof. The short side B now lifts.
WI2b = Connect(B-ground) on WI2a   # Tied down
      why: Closing the asymmetry: tie the lifting end B down to the ground (the foundation slab). The tie is in tension.
WI2c = Load(C, F=?, −Z) on WI2b   # Extra load
      why: A separate step: a bigger load at the end of the long arm. The top chord and the tie-down carry more.
WI2d = Split(A1, k=2) → Move(T, −X, d=?) [intent: use] on WI2c   # Node T [intent]
      why: Split the node A1 and move the copy T towards B, under the roof. T keeps copies of all of A1’s members: the rafter to B, the post to the ground, and the chord, which now runs on through A1 (T–A1). Same template as P0a → SP1 and P0b → V1. Intent, not structure: the tie at the edge B is the shortest and lightest way to hold the long arm down; T is chosen so the edge stays open for people and buses, and the tie stands under the roof.
WI2e = Remove(B-Bg) on WI2d   # Tie moved in
      why: Change of collective way: take out the tie at the edge. The long arm now holds down through T: B–T and the post at T turn into ties (+), and T–A1 takes the horizontal pull (+). With a shorter lever arm to A1 the tie force is larger than at B — the price of the open edge. CEM confirms the signs in the late stage (WI5 → WI6).
WI5 = Array(Y, n=2) → Connect(B-B′, C-C′, A1-A1′, A2-A2′) on WI2e   # Joined frames
      why: Into 3D directly: copy the finished section WI2e once along Y, then join the two copies corner to corner — the top edges B–B′ and C–C′ and the bottom chords at A1 and A2. The tie-downs at T and T′ come with each copy.
WI6 = CEM(girder forces and depths) on WI5   # CEM result
      why: Late stage: CEM gives each girder its forces and so its depth (50 cm at the core to 20 cm at the edge), with the tie-downs anchored in the foundation slab.
CASE = Materialize on WI6   # Winterthur station square roof, 2013

## Related links (not steps)
MA4 — MA2: A constraint, not a transformation: the slope of MA2's tie matches the end of the lens truss MA4.
MA2 — WI1: Related, not a step: the Y-strut on a column (MA2) and the canopy on posts share the strut-and-post idea. To confirm.
HS1 — IG1: Related, not a step. HS1 and IG1 both start from P2 with Extend, and differ by one function: HS1 first divides the base (a node at its midpoint) and extends the tip through it as a mast; IG1 extends the two base corners as legs.
ST2 — ST3: Two variants of the same step on ST1: Branch with k=3 (pairs on a trunk, ST2) or k=2 (left and right halves, ST3). Stuttgart Airport uses ST3; ST2 shows the link to the Millau cable fan.
KB1 — KB2: Related, not a step: KB1 is the copy that Rotate(copy) adds to P1 to make KB2 — the same Rotate(Z, θ=90°) without keeping the original.
WI0 — WI2a: Related, not a step: WI2a has the problem that MA2 has — one side lifts (MA2 by an extra load, WI2a by a long arm). WI0 is MA2 after Connect(B-ground), and WI2a → WI2b closes the same way with the same function. So MA2 ↔ WI2a and WI0 ↔ WI2b are the same pair of states in two pipelines.
```
