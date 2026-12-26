# Editorial and semantic review

**Verdict** — EDITORIALLY_READY. The scope is a standalone research preprint in American English with a Spanish translation. The problem arose in CDR IV. No theorem on triple systems is required. No unresolved content query affects the eight numbered results.

## Inputs and protected elements

The [input record](input-lock.json) contains whole-file SHA-256 digests and ordered paragraph digests for the manuscript and companion before editing. The principal checks compare the final text with the statements in [Paper.lean](../../05_formalization/lean/Paper.lean) and with the recorded proof closure. The numerical and semantic checks apply to both languages.

- Retain the single center edge, connected ordinary interior, parallel edge identifiers, distinct port labels and possibly coincident attachment points. The bridge belongs to the interior. The six-vertex example has ordinary degree three.
- Keep the two parity lower bounds, the biconditional at four, and the construction for every size lower bound. Neither multiplicities of coloring witnesses nor individual matching tests count simultaneous orders.
- The matching test in Lemma 2.1 does not require connectivity. The bridge conclusion in Lemma 2.2 and the equality case of Hall in Lemma 4.1 do. Discarding a label in Lemma 4.1 restricts the pair while leaving the port in place.
- Preserve the local quantifier order in the path test. Choose the colors, consider every pairing, then choose the switched paths. The two-vertex restoration needs one liftable target. The at-most-five bound starts with a target on the enlarged boundary.
- Theorem 7.1 requires exactly six vertices of degree two, all others of degree four, bipartiteness and connectivity. The six distinct palettes are required only on the six specified vertices. Odd order is necessary and sufficient.

## Change log and six editorial passes

Locations below refer to the original English input and to named sections of the final English manuscript.

1. Clutter. The original abstract, line 11, opens with “Prescribe the four colors at one vertex”. The revision states what a single star allows before asking about its neighbor. The statement now carries the finite graph hypothesis at the point of use.
2. Verbs and agents. In Section 4.4, input line 224, “Let $h$ be the spare color on $uv$” moved the reader back to the closed graph. The new paragraph works on the pole, identifying the absent color and recording exactly which two occurrences change.
3. Structure. Section 6.4 finishes the proof before the optional verification in 6.5. The opening of Section 7 connects a prescribed single color with complementary pairs. The final paragraph asks about five versus six orders. This is a question, not a ninth result.
4. Terminology. Spell out Colbourn–Dinitz–Rosa in Section 1.1. Distinguish original positions from cut colors, including the two endpoints denoted by $(1,3)$ in row J. Use “objetivo extensible” for a liftable target. Preserve the term “companion” for the proof guide.
5. Numbers and citations. Input line 331 asked the reader to read F, G and J “directly from (4)”. The revision lists their possible partners. The table now has a reproducible enumeration and a separate four-profile check. The three new literature comparisons delimit the precoloring problem. Table 1 has a numbered reference in both formats. Graphs and port lists were checked against the examples.
6. Abstract. The main contribution precedes the method. The last sentence states the exact order criterion for the second theorem. The abstract contains 195 words by whitespace counting.

### Abstract by rhetorical function

- **Setting.** A proper four-edge coloring of a 4-regular bipartite multigraph can realize any assignment of four distinct colors at one vertex.
- **Question.** At a neighbor joined to it by a single edge, in which of the six orders can the remaining three colors appear?
- **Obstacle.** Testing each prescribed pair of edges separately can miss an obstruction to realizing all three pairs together.
- **Main result.** We prove that if deleting the two vertices leaves a connected graph, at least two even and two odd orders extend.
- **Classification.** Exactly four extend if and only if a bridge of the remaining graph separates the six exposed ends into two triples, each meeting both sides of the bipartition.
- **Remaining case.** Otherwise at least five extend.
- **Sharpness.** Both bounds are sharp for arbitrarily large simple graphs.
- **Reduction.** The last step of the proof reduces to twelve boundary positions.
- **Method and scope.** Starting from a target coloring there, at most five switches along alternating paths suffice to restore the two deleted interior vertices.
- **Second result.** We also show that in a connected bipartite multigraph with six vertices of degree two and all others of degree four, the six vertices can receive distinct pairs of colors in a proper four-edge coloring exactly when the order is odd.

## Disposition of the remaining suggestions

The two alternate proof routes stay visible where the reader needs them. The extended exchange argument and its search diagram are in the companion. The paper includes a separate Hall construction because it is the one formalized for the palette theorem. The expansion and the independent certificate calculation are explicitly separated. Generalizations to disconnected interiors or other regularities are outside this edition. The certified Lean toolchain remains pinned. The figure source supplies matching SVG and vector TikZ drawings.

## Fit and production

The document layout follows the author's standalone split-graph publication and the CDR series. The front matter, version, author, identifiers, disclosure, acknowledgments, bilingual files and numbered repository folders follow those models. There is no CDR series number. Typographic checks include the actual PDF destinations, all pages, displays, table headers, captions, bibliography and the archive embedded in each paper. No claim about a journal's acceptance or a future DOI landing page is part of the audit.

## Additional checks after external comments

- Theorem 1.1 assigns connectivity to the ordinary graph. The pole retains the six labeled ports. The definition `Pole.Connected` in `Balance.lean` uses ordinary edges only. In Section 4.5 the cut of a single vertex gives ordinary degree at least three. The formal proof already uses this cut on either side in `Pole.port_counts` and `Pole.distinct_ports` in [CutData.lean](../../05_formalization/lean/CutData.lean). No mathematical hypothesis, declaration, or proof source changed.
- Section 6.5 distinguishes the switch chosen for each admissible pairing in Table 2 from the simultaneous subsets of paths allowed by the direct certificates in Table 3. Each language links to its own proof companion. The use of AI disclosure acknowledges the contribution of review suggestions to the question and references [17]–[19].
- The small-interior experiment in Section 6 of the companion covers only three through five vertices per part. It is independent of the theorem proofs and lies outside the Lean archive. The [record](small_interiors.json) distinguishes fixed port labels from swaps of the other vertices. With three and four vertices per side the 160 matrices give 5,760 representations if each list of port labels is independently permuted in all six ways. Those lists are redundant for testing all six orders.
- The primary citation for [19] now uses the journal DOI. The preferred article citation carries CC BY 4.0 and the software record retains Apache-2.0. The rights notice specifies the scope of each.
