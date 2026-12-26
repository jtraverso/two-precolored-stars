# Literature review for the two-star manuscript

**26 December 2026 · Scope of the comparison for preprint 1.0.** The theorem to compare concerns two adjacent centers joined by a single edge, a connected interior after both deletions, and four colors throughout. The quantity being counted is the number of distinct relative orders. It is independent of how many colorings realize an order. The second theorem concerns six degree-two vertices in an otherwise quartic connected bipartite multigraph.

## Closest antecedent

[Hilton and Rodger, Theorem 1](https://www.sciencedirect.com/topics/mathematics/multigraph) in [Edge-colouring regular bipartite graphs](https://doi.org/10.1016/S0304-0208(08)73556-4) settles the individual correspondence question. The publisher's extract contains the theorem and the following Häggkvist lemma. For degree four the obstruction consists of four crossing edges, all oriented the same way across the cut when edges run from left to right. Two specified spokes on opposite stars force the center edge across the same cut. Connectivity forces the last crossing to lie inside the deleted graph. Conversely, adding the appropriate center to the shore in Lemma 2.2 produces exactly this directed cut. Section 2 now gives both translations. Section 4.1 credits the separation argument to the lemma cited by Hilton and Rodger and proves the required instance.

The distinction is already visible in the two examples with five and six orders. Both allow every individual entry. A test for each entry separately cannot distinguish these families. The paper addresses simultaneous extension, the two parity bounds, the characterization at four, and the large simple witnesses. It makes no priority claim for the individual test, the separation lemma, or the general method of alternating switches.

## Comparison by result

| Manuscript references | Material checked | What it supports |
|---|---|---|
| [1] | [Hall, 1935](https://doi.org/10.1112/jlms/s1-10.37.26) | The matching criterion in Sections 1, 2, 4 and 7. No new matching theorem is claimed. |
| [3–5] | [Author abstract, ICALP 1997](https://wwwmayr.in.tum.de/publikationen/1997/icalp97.html), [MFCS 1999, Problem A and Section 2](https://cs.au.dk/~iannis/publ/C6-mfcs99.pdf), [journal abstract, TCS 270](https://doi.org/10.1016/S0304-3975(00)00400-X), [later formulation, WG 2001, pp. 1–2](https://cs.au.dk/~iannis/publ/C14-wg01.pdf) | Their bounds concern the number of colors sufficient to complete a given precoloring. We count the orders realizable within four colors. The common edge contributes two center incidences. We avoid substituting seven distinct edges into a bound on eight incidences. The [routing paper in TCS 221](https://doi.org/10.1016/S0304-3975(99)00029-8) is a different publication. |
| [6], [10] | [Fiol and Vilaltella, Section 2 and Lemma 4.1](https://arxiv.org/pdf/1308.0480), [Robertson, Sanders, Seymour and Thomas, Section 3](https://arxiv.org/pdf/1401.6481) | Cubic multipole states and consistency under matching switches are precedents. Here all compatible bipartite endpoint pairings enter the exclusion test. A circular embedding is unnecessary. |
| [7], [8], [12] | [Burris and Schelp](https://onlinelibrary.wiley.com/doi/abs/10.1002/%28SICI%291097-0118%28199710%2926%3A2%3C73%3A%3AAID-JGT2%3E3.0.CO%3B2-C), [Casselgren and Petrosyan](https://dmtcs.episciences.org/articles/4509/download), [Balister et al., Theorem 1](https://www.memphis.edu/msci/people/pbalistr/bcolor.pdf) | Distinguishing every vertex, minimizing the palette index and balancing multiplicities are different objectives. The simple-graph balance inequality permits 2,2,1,1,0,0 on its own. Section 7 proves existence of 1,1,1,1,1,1 exactly in odd order, allowing parallel edges. |
| [9] | [Casselgren, Markström and Pham, Proposition 5.2 in the arXiv version](https://arxiv.org/pdf/1711.01066) and [journal record](https://doi.org/10.1002/jgt.22561) | Two-edge obstruction and replacement by a punctured complete bipartite graph. Our use preserves the entire family of orders and separates port endpoints. |
| [11] | [Traverso Gianini, Weighted edge recoloring and 1-factorization across a cut](https://doi.org/10.5281/zenodo.24521352), prescribed-size recoloring argument | Both arguments choose alternating components. Here the switch depends on endpoint colors. The earlier weighted estimate is not an input. |

## Search and limits

The searches of 25–26 December covered regular bipartite edge coloring with two prescribed edges, precoloring extension at adjacent stars, constrained two-source coloring, skew cuts, six-poles, multipole states, bipartite perfect matchings through specified edges, palette balance and vertex distinction. Searches used both spellings of coloring, the authors and titles of the nearest records, publisher excerpts, author copies and arXiv. The full theorem in the Hilton–Rodger excerpt supersedes the earlier abstract-only comparison.

No inspected statement gave the simultaneous classification or the six-palette criterion with these hypotheses. This conclusion concerns the inspected material. The whole 1982 chapter and all intermediate lemmas of the abstract-only sources were unavailable for a priority assessment. An independent referee should check for equivalent formulations and implications. The manuscript makes no claim of bibliographic priority. This review authorizes no submission or public release.

## Scope of the new material

The two-slot argument is an application of Hall's theorem [1]. The separation step in Section 4.1 retains the attribution in [2]. Table 2 is a new proof route within this manuscript. Its bound concerns switches on the reduced boundary. It is not a global distance or complexity result. The earlier literature review does not establish priority for this bound.

[CDR I](https://doi.org/10.5281/zenodo.23987251), [CDR II](https://doi.org/10.5281/zenodo.23987256) and [CDR III](https://doi.org/10.5281/zenodo.24201563) are cited in Section 1.1 for the source of the question. Their titles and identifiers follow the series citation record. The present paper is independent. The unpublished work on CDR IV is motivation only. [CERTO](https://github.com/jtraverso/certo-math) is cited as software. The [tagged software](https://github.com/jtraverso/certo-math/tree/v0.41.0) is pinned to commit 2058df1f297c096ec71d5564b6ec57f914b9db31.

## Additional scope checks for preprint 1.0

- [17] [Marcotte and Seymour, Extending an edge-coloring](https://doi.org/10.1002/jgt.3190140508), publisher abstract, 1990. The matching-capacity condition sums a maximum matching size for each color on a subset of uncolored edges. The authors study sufficiency of that test. Our question counts simultaneous orders in a specified two-star geometry.
- [18] [Fiala](https://doi.org/10.1002/jgt.10088), publisher abstract, 2003. NP-completeness concerns arbitrary precolored subsets on cubic bipartite graphs and three colors. No complexity conclusion for the present restricted family follows from this citation.
- [19] [Edwards, Girão, van den Heuvel, Kang, Puleo, and Sereni](https://doi.org/10.37236/6303), *Electronic Journal of Combinatorics* 25(3) (2018), P3.1. The [journal record](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v25i3p1) confirms the publication details. The [preprint](https://arxiv.org/abs/1407.4339v3) remains available. Their focus includes precolored matchings. The incidences at each of our two centers share an endpoint.

The comparison supports framing the contribution as a simultaneous order classification and a separate six-palette criterion. It makes no blanket priority claim. These additional checks concern the stated comparisons in Section 1.1, not a full review of every proof in the cited papers.
