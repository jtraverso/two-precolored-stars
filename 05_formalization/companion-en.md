# Two Precolored Stars — Proof Companion

**Juan Pablo Traverso Gianini**  
Independent researcher, Santiago, Chile  
[jtraverso@gmail.com](mailto:jtraverso@gmail.com) · [ORCID 0009-0003-6068-4096](https://orcid.org/0009-0003-6068-4096)  
Preprint 1.0 · December 26, 2026  
[DOI 10.5281/zenodo.25645081](https://doi.org/10.5281/zenodo.25645081) · [Project repository](https://github.com/jtraverso/two-precolored-stars)

## Proof companion and formal verification

In *Extending Two Precolored Stars in 4-Regular Bipartite Multigraphs*, the colors around one star are given. Which orders of these colors can appear at its neighbor? A single perfect matching can settle one proposed correspondence. To settle three at once, we need to know how changing a matching affects the other colors. That distinction came up in work on the three-color spectrum of bicolored Steiner triple systems (CDR IV). The graph problem stands on its own. Its proof uses no hypothesis about triple systems.

This companion follows the paper's numbering. Section 1 connects the eight results to Lean. Sections 2 and 3 compare proofs and test hypotheses. Sections 4 and 5 explain the finite calculation and its verification. Section 6 reports a separate experiment. Unless otherwise stated, paths are relative to `05_formalization` in the accompanying repository.

## 1. Reading the formal statements

Open `lean/Paper.lean`. The namespace is `TwoStars.Paper`. A pole records the two sets of vertices, ordinary edges with their own identifiers, and two lists of three attachment vertices. Inserting the two centers and their common edge recovers the graph with its stars. Different labels may have the same endpoint. Keeping edge identifiers separate matters whenever several edges have the same two endpoints.

`Order` consists of a Boolean and an index modulo three. The Boolean is false for even permutations. The action on the labels turns an order into its image list. Membership in the set of orders requires an actual proper coloring.

* **Theorem 1.1** (`theorem_1_1`). The classification gives two orders of each parity, the criterion for exactly four and the bound of five in the absence of a mixed bridge. Sharpness is quantified over every lower bound on size and each of the three possible cardinalities. See `Classification.lean` and `Sharp.lean`.
* **Lemma 1.2** (`lemma_1_2`). The input is an arbitrary permutation of the labels. A single coloring avoids all three indicated equalities. This is where the induction and the finite calculation meet.
* **Lemma 2.1** (`lemma_2_1`). The prescribed entry occurs exactly when the two indicated endpoints can be deleted leaving a perfect matching. This equivalence uses regularity alone, even for a disconnected interior.
* **Lemma 2.2** (`lemma_2_2`). Under connectivity, failure of that matching produces the mixed split at the specified labels. The two implications appear together in `Bridge.lean`.
* **Corollary 3.1** (`corollary_3_1`). The catalog has sixteen labeled families. Each occurs on arbitrarily large simple interiors. The nine missing-entry families, six single omissions and full family are distinguished in `Catalog.lean`.
* **Corollary 3.2** (`corollary_3_2`). For every join and outer order, `Glue.lean` constructs a set of distinct intermediate orders of size at least $|F|+|G|-6$ and at least two. Each member has witnesses on both sides of the join.
* **Lemma 4.1** (`lemma_4_1`). In `FiveOne.lean`, a prescribed split is represented by a subset of five labels. Membership of the discarded label in that subset is immaterial. The conclusion supplies two labels and a coloring witnessing their feasibility.
* **Theorem 7.1** (`theorem_7_1`). For a connected bipartite multigraph with the stipulated degree profile, odd order is equivalent to the existence of a coloring whose palette map is injective on the six degree-two vertices. `SixPalettes.lean` uses the incidence assignment of Section 7.1 of the paper.

## 2. Why the two slots suffice

In Lemma 4.1 the two slots in the drawing are genuine matching constraints. The formal vertex set on the right is $Y$ with one extra element. Since ordinary edges into $b$ are disallowed in the matching, we can reuse the name $b$ for the first slot. The second slot is the new element. The allowed edges into the slots come from different parts of the split, and a matching cannot select them at the same vertex of $X$.

The incidence bound $4(|S|-|T|)\le p+3$ gains exactly what we need from integrality. With one slot available, $p\le4$ makes the right side at most seven. With neither slot available the only dangerous value is four. Equality then saturates every ordinary incidence at $T$ and at $b$. The endpoint of any eligible label is outside $S$, so connectivity rules out equality. This is the only step that uses connectivity in the Hall argument.

In the code, `Five.hall` proves the neighborhood inequalities. The two distinguished matching edges are retained when one is sent to $b$ and the other to the new vertex. `Five.paint` colors the remaining cubic graph and reads off the five labels. In particular, the three unselected ports see three different colors because they were incident to a common vertex. `Five.crossing` combines the two steps.

Connectivity cannot simply be dropped. Let one component consist of three parallel edges between $x$ and $b$, with the discarded port at $x$ and the minority port at $b$. Put the four eligible ports at an isolated vertex on the $X$ side. The three ordinary edges force the color at $x$ to agree with the minority color. Every repeated pair contains the discarded port.

### 2.1. An exchange proof of the same lemma

The following proof explains the role of the discarded position in terms of matchings. It also describes the structure of all feasible pairs at once.

A pair is feasible precisely when its endpoints $x,z$ are distinct and deleting $x,z,b$ leaves a perfect matching. Such a matching is the ordinary part of the repeated color. Conversely, color that matching and the three specified ports alike, cap the three remaining majority ports at a new vertex of $Y$, and factor the cubic graph.

These pairs satisfy basis exchange. For two feasible pairs $P,Q$ and $p\in P\setminus Q$, substitute a position of $Q$ at the same endpoint if one exists. Otherwise take the symmetric difference of the two witnessing matchings on the graph with $b$ deleted. The alternating path from the endpoint of $p$ ends at a vertex free only in the second matching, since both saturate $Y\setminus\{b\}$. Switching the path exchanges $p$ for a member of $Q\setminus P$.

Every position belongs to a pair. Join that position to the minority position by an edge and cap the remaining four at one new vertex of $Y$. Factoring the regular closure gives the claim.

We next show that no position is compulsory. Suppose $p$ belongs to every feasible pair and choose a witness for $p,q$, with endpoints $x,z$. In the graph with $b$ removed, start at $x$, follow nonmatching edges toward $Y$ and matching edges back toward $X$. Let $A$ and $B$ be the sets reached in $X$ and $Y$, respectively, as in Figure 1. Every reached vertex of $B$ has a matched neighbor in $A$. Conversely, every vertex of $A$ except $x$ was reached along its matching edge. The matching therefore pairs $B$ bijectively with $A\setminus\{x\}$, so $|A|=|B|+1$. The search cannot reach $z$, since a step back into $X$ must follow a matching edge and $z$ is unmatched.

![Alternating search from the free vertex x. Arrows toward B follow unmatched edges, and arrows back into A follow the matching. The thick arrows marked M are matching edges. The dashed edge leads to the deleted vertex b and is absent from the search.](figures/search.svg)

If a second port had its endpoint in $A$, switching along a shortest alternating path to that endpoint would free it in place of $x$. For another port at $x$ the path has length zero. Either choice replaces $p$, so $p$ is the only port in $A$. All ordinary edges from $A$ end in $B$ or at $b$. The vertices in $B$ have four ordinary incidences each and $b$ has three, giving

$$
 4|A|-1\le 4|B|+3=4|A|-1.
$$

Equality uses every ordinary edge incident with $B\cup\{b\}$. This isolates $A\cup B\cup\{b\}$ from $z$, contrary to connectivity.

The feasible pairs form the bases of a rank-two matroid without loops or coloops. Here is the exchange argument after discarding a position $d$. Some feasible pair $Q$ avoids $d$. If a remaining position $e$ is witnessed only by a pair $\{e,d\}$, exchanging $d$ toward $Q$ supplies a pair containing $e$ and avoiding $d$. Thus every remaining position still occurs. If no pair crossed the given partition, each part would contain a feasible pair. Exchange one member of the first pair toward the second. The resulting pair crosses the partition, a contradiction. $\square$

### 2.2. Two other choices of proof

The main induction has a shorter option on the four-against-zero shore. Once individual forbidden entries have been dealt with, an available correspondence across the cut and a swap of two colors inside the shore suffice. This is Section 4.5 of the paper. It explains why a formal proof of the induction can be independent of the separate five-against-one lemma.

There is also a useful alternative to Hall's theorem for the balanced four-port piece of Section 4.1.

A connected balanced four-port piece with two positions on each side realizes either pairing across the sides with distinct colors on the pairs. To see this, close the desired pairs with edges $e,f$. Join the endpoints of $e$ by a simple path in the original interior. This path has odd length and avoids both added edges. On the even cycle formed with $e$, add one copy of each alternate edge starting with $e$ and subtract one copy of every intervening edge. Degrees remain four and no multiplicity becomes negative.

Factor the modified graph. The two copies of $e$ lie in different perfect matchings because they have the same endpoints. The edge $f$ belongs to only one matching, so at least one of the two matchings containing $e$ avoids $f$. In that matching project each added copy onto its original edge. The projection is injective on the matching because parallel copies share both endpoints and the matching uses at most one of them. This gives a perfect matching in the closed graph containing $e$ and avoiding $f$. After coloring the matching and factoring the cubic remainder, opening $e,f$ leaves the desired pairs in different colors.

For the six-palette theorem, the tour in Section 7 and the assignment in Section 7.1 solve the same balancing problem. Only the assignment is needed in Lean. Connectivity matters even at odd order. Take two disjoint pairs of vertices, each joined by a double edge, and a third component consisting of a path of length two with each edge doubled. The graph has seven vertices and the required degrees. Each isolated double edge forces the same palette at its two ends.

## 3. Tight bounds and a shorter reduction

Two obstructions illustrate the difference between the size of a family and the number of ways to join two families. A mixed bridge can exclude the two orders with one prescribed entry. If both pieces forbid $0\mapsto0$, the join identifies equal labels and the desired outer order interchanges $0,1$, the first order $f$ cannot send either $0$ or $1$ to $0$. The only possibilities are $120$ and $210$. This attains the absolute lower bound in Corollary 3.2. When one family is full the identity $g=\pi\circ f^{-1}\circ h^{-1}$ also gives equality in the size-dependent bound. If the second family is full, every order in the first works. If the first is full, each order in the second determines just one intermediate order.

For the finite proof, distinguish two questions. How many profiles need an argument on paper? How many should a verifier check directly? The reduction in Section 6.3 of the paper lets us use just the profile $(3,0)$ on paper. A pair of vertices joined by three parallel edges copies the missing original color to the opposite cut. Another such pair enlarges both cut lists if $t=2$. Each added pair is a separate component, which is legitimate because the exclusion rule operates on alternating paths in a colored graph. We apply the rule after the initial target has been found. Applying the induction hypothesis to this disconnected enlargement would require a different justification.

For each color let $l,r$ count its occurrences on the two cuts, $u$ its occurrence at the relocated original and $e$ its contribution from the extra pair on both cuts. After enlargement, equality of the two counts and distinctness on the left read
$$
 l+e=r+u+e,\qquad l+e\le1.
$$
Cancellation gives $l=r+u$ and $l\le1$. Here all counts refer to the coloring *after* the switches. An added pair can change its common color without affecting the argument.

The supplementary file `supplement/Checks.lean` verifies the two-order calculation and these multiplicity identities. The graph enlargement is a written alternative. The main Lean proof instead verifies all four profiles directly. The largest instance has twelve boundary positions. The example with exactly two intermediate orders proves sharpness of the join bound. The size of the finite computation is a property of this proof.

### 3.1. Checking the short table by hand

For Table 2 of the paper one can work entirely with the three ordered pairs of original colors and two sorted cut lists. A simultaneous permutation of the indices merely changes the order of the three pairs. Interchanging the sides reverses every pair and exchanges the two lists. It is essential to do both at once.

The following gives all the color changes needed to read the table. Write $abcd$ for the images of $0,1,2,3$ under a renaming. After switching the indicated path, first exchange sides only in the second option of $J$. Then rename and sort the columns. In each row the options are in the order printed in Table 2.

$$
\begin{array}{c|cc@{\qquad}c|cc}
 &\text{First}&\text{Second}&&\text{First}&\text{Second}\\ \hline
 C&0123&&D&0123&\\
 E&3120&0123&F&3012&3012\\
 G&0132&0132&H&0213&0123\\
 I&0213&0123&J&0321&1023\\
 K&0123&&L&0123&
\end{array}
$$

For instance, in $G$ the first option changes the left originals to $031$ and the left cut to $012$. Renaming by $0132$ gives $021$ and $013$. The right originals become $132$ and the right cut stays $001$. Swapping the last two columns now gives $E$.

The maximum numbers of remaining switches in rows $A$ through $L$, taking the worse option in each row, are
$$
 0,\ 0,\ 1,\ 1,\ 1,\ 1,\ 2,\ 3,\ 4,\ 5,\ 2,\ 2.
$$
The bound of five concerns the boundary reduction after a target has been found. A switch may recolor an arbitrarily long path.

The file `supplement/SinglePath.lean` checks coverage of both cyclic assignments with every sorted cut triple and verifies the path choices, destination rows and decrease in the displayed bounds. A separate enumeration in `audit/single_path.py` visits all 202 labeled pairings across the ten rows. These supplementary checks concern the finite table. The main graph proof uses the four direct traces below.

## 4. From a path switch to a certificate

### 4.1. Why pairings suffice

Choose two colors and orient their edges in opposite directions relative to the bipartition. Interior vertices have one incoming and one outgoing edge. Starting at an incoming port and following successors must lead to an outgoing port. Otherwise the successor map would inject the finite set of reachable edges into itself and miss the first one. Unique predecessors prevent paths from merging. Reversal accounts for every outgoing port. Hence the ports are paired.

Swapping the two colors on any selection of these paths preserves the color counts at every interior vertex. A candidate word determines which ends can be paired, but the actual graph determines which pairing occurs. The quantifiers in the test reflect this distinction. The two colors must be chosen before the pairing is known. The subset of paths to switch can depend on the pairing.

### 4.2. What is checked

For each profile the initial exclusions are precisely the liftable targets, under the temporary assumption that none occurs. CERTO enumerates normalized targets from the cyclic orders and the cut colors. Within each round it checks every proposed exclusion against the preceding rounds. A successful move must work against every admissible pairing. Finally it checks that every target has been excluded.

The 88 targets include 32 initially liftable ones. The shorter certificates use 93 further exclusions. Of these, 56 cover the remaining targets and 37 are intermediate words. For $(3,0)$ alone the corresponding decomposition is $63=32+31$. Table 3 in the paper reports the labeled enumeration. Across the four profiles it visits 1,342 pairings and tests 8,102 subsets, stopping at the first successful subset for each pairing.

The reference certificates used 346 exclusions. The shorter ones save 253 steps, about 73 percent, while retaining the same target sets. This compares the lengths of the supplied certificates. The verifier needs a valid sequence, regardless of whether a shorter one exists.

### 4.3. How Lean reads a word

Each color class has a digit
$$
 b+64l+256r,\qquad 0\le b<64,\qquad 0\le l,r\le3,
$$
where the bits of $b$ record which original positions have that color. The digit is at most $63+192+768=1023$. Sorting four such digits and using base $1024$ removes the color names. Equal digits can be matched by a single renaming, even for empty classes. The files `Buckets.lean` and `Rename.lean` justify these operations.

Lean groups identical partners and admits an empty selection in the sums it enumerates. An empty selection cannot exclude a new word, since it would have to belong to the preceding set already. The independent JavaScript check distinguishes positions and tries only nonempty subsets. The counts in the paper belong to that enumeration.

For a liftable word the two deleted vertices see the same set of $t$ colors on their exposed incidences, after the relocated original has been restored. The remaining $4-t$ colors go on the parallel edges between them in the same order at both ends. This is the passage from a certificate about words back to the graph, proved in `Restore.lean` and used by the induction.

## 5. Reproducing the checks

The package includes the CERTO 0.41.0 specifications and saved certificates. The four reference traces were translated back to their original Lean files byte for byte. As negative controls the reference replay omitted each of the 56 noninitial targets in turn and tested all 12 mergers of adjacent rounds. The checker rejected every modification. For the three small examples the separate satisfiability calculation tests six orders each. The 15 positive cases have models and the three negative cases have checked refutations.

On the four shortened traces we removed each of the 93 steps separately. Every deletion broke the proof with the other moves held fixed. By contrast, two of ten adjacent-round mergers succeeded. Some exclusions can therefore be checked together. This test distinguishes the number of steps from their scheduling. It gives no lower bound on what a different choice of moves could achieve.

The files used by the paper are the four shortened traces. The script `lean/generate_traces.py` translates the round data into Lean. The proof kernel checks the finite steps together with the statements relating them to actual colorings. The mathematical argument does not require trusting the search that found those steps.

The clean project build uses Lean 4.35.0-rc3, with a pinned Mathlib cache. It starts with an empty project output directory and compiles 95 project modules and 13 pinned dependency modules. The audit queries 362 declarations, including all eight statements in Section 1. Its only axioms are propositional extensionality, classical choice, and quotient soundness. The package records the source and object digests, the ordered axiom output and the toolchain revisions. The five supplementary checks are recorded separately. The README gives commands for replay and distinguishes the project build from rebuilding Mathlib itself.

## 6. Testing all six orders on small interiors

The experiment concerns the question at the end of the paper. None of the eight proofs uses it. The script `small_interiors.py` is in `03_reproducibility` at the repository root.

Let $n\in\{3,4,5\}$ be the size of each part. A singleton cut forces the three ports on each side to have distinct endpoints. Label those vertices first, in port order. Enumerate nonnegative integer matrices with row and column sums $3,3,3$ followed by $n-3$ fours. The entry in cell $(i,j)$ counts the parallel edges between those vertices.

To test every cut, let $X$ be the left vertices on one shore. At a right vertex $j$ of degree $d_j$, let $b_j$ edges come from $X$. Placing $j$ on that shore costs $d_j-b_j$ crossing edges and placing it on the opposite shore costs $b_j$. Right vertices are independent, so the smallest cut for a given nonempty proper $X$ has size
$$
\sum_j\min(b_j,d_j-b_j).
$$
Taking complements reduces the test to one or two rows. If $X$ is empty or full, a nonempty proper shore cuts at least one entire vertex degree. We keep exactly the matrices for which every cut tested has size at least three.

For each order, permute the first three columns so that corresponding ports have equal indices. Each port color matches all vertices except its two port endpoints. The fourth color matches all vertices. Thus the matrix must be a sum of three matching matrices, each omitting its own pair, and one permutation matrix. Conversely, assign the contributions in each cell to distinct parallel edges. Each summand then supplies its color class, so this test is sufficient as well.

We obtain $1$, $159$, and $47\,091$ matrices. For $n=5$, independent swaps of the last two rows and columns give $9$ orbits of size one, $231$ of size two, and $11\,655$ of size four. These account for all $11\,895$ orbits. The program tests all six orders on each labeled matrix regardless of its orbit. All $283\,506$ tests succeed.

**Use of computational tools.** The author used ChatGPT and Codex to help develop proofs, verification programs, and exposition. The accompanying records distinguish the written alternatives, the checked declarations and the computational tests. The author is responsible for the arguments and their presentation.
