# Two Precolored Stars — Proof Ledger

**Juan Pablo Traverso Gianini**  
Independent researcher, Santiago, Chile  
[jtraverso@gmail.com](mailto:jtraverso@gmail.com) · [ORCID 0009-0003-6068-4096](https://orcid.org/0009-0003-6068-4096)  
Preprint 1.0 · December 26, 2026  
[DOI 10.5281/zenodo.25645081](https://doi.org/10.5281/zenodo.25645081) · [Project repository](https://github.com/jtraverso/two-precolored-stars)

## How to follow the proof

All eight statements appear in `Paper.lean` under `TwoStars.Paper`. Paths below start in `05_formalization/lean`. The paper uses each permutation once, even when it has several coloring witnesses.

**Theorem 1.1** (`theorem_1_1`). Apply Lemma 1.2 to the missing orders of a given parity. Two missing orders of opposite parity agree in one entry. Lemma 2.2 turns that obstruction into a mixed bridge. The examples and the replacement of each edge by a two-port piece prove sharpness for arbitrarily large simple graphs.

**Lemma 1.2** (`lemma_1_2`). Sections 4–6. Reduce small cuts first, then delete two neighboring vertices. The six-vertex base is the complete bipartite graph on two triples. In the last step a target with distinct left cut colors lets us restore both vertices. The written table uses one path at a time after enlargement. Lean checks all four original profiles by exclusion.

**Lemma 2.1** (`lemma_2_1`). Delete the two port endpoints. The prescribed color restricts to a perfect matching. Conversely, close the four remaining ends with two new vertices and factor the cubic remainder. Connectivity is unnecessary here.

**Lemma 2.2** (`lemma_2_2`). A minimal Hall obstruction yields a balanced set with just one crossing edge. Connectivity rules out zero crossings. For the reverse implication use the incidence identity (1) on the specified side of the bridge.

**Corollary 3.1** (`corollary_3_1`). Relabel the examples in Table 1 independently on each side. There are nine ways to forbid an entry, six ways to omit one permutation, and one full family. The arbitrary-size assertion concerns each labeled family.

**Corollary 3.2** (`corollary_3_2`). A required outer order determines the second order from the first by a bijection. The intersection bound counts distinct intermediate orders. The example attaining two is checked separately in `supplement/Checks.lean` under `05_formalization`.

**Lemma 4.1** (`lemma_4_1`). In `FiveOne.lean`, the two slots select one label from each part. The discarded label stays in the graph. At zero available slots, equality in the degree bound would disconnect the piece. The formal induction can also use the exchange of Section 4.5.

**Theorem 7.1** (`theorem_7_1`). Each color must meet an even number of vertices. Conversely the Hall construction of Section 7.1 allocates incidences before two successive two-colorings separate the palettes. The Euler tour in Section 7 is an alternative written proof.

## Evidence

The four traces and their replay are in `05_formalization/audit`. The clean project build and axiom output are recorded in `freeze.json` and `lean.log` there. Five supplementary checks cover the sharp joining example, cancellation and the short table. The companion explains the scope of each check.
