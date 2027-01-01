# Extending Two Precolored Stars in 4-Regular Bipartite Multigraphs

**Juan Pablo Traverso Gianini** · Independent researcher, Santiago, Chile · [ORCID](https://orcid.org/0009-0003-6068-4096)  
Preprint 1.0 · December 26, 2026 · [DOI 10.5281/zenodo.25645081](https://doi.org/10.5281/zenodo.25645081) · [Read on alphaXiv](https://www.alphaxiv.org/abs/2612.precolored-stars-bipartite-multigraphs) · [Palomar](https://palomar-registry.org/entry.html?id=PALOMAR-2027-01-01-000172&version=1)

A single edge joins the centers of two stars. Once we prescribe the four colors at one center, which of the six orders at its neighbor extend to a proper edge coloring of the graph?

If deleting the centers leaves a connected interior, at least two even and two odd orders extend. Exactly four extend if and only if the interior has a mixed bridge. Otherwise at least five extend. All three sizes occur on arbitrarily large simple graphs. A second theorem characterizes when six vertices of degree two can have distinct palettes.

The question arose in work on the Colbourn–Dinitz–Rosa spectrum. This paper is independent of the triple-system results.

## Read the paper

| Document | English | Español |
| --- | --- | --- |
| Paper | [PDF](01_manuscript/stars-en.pdf) · [LaTeX](01_manuscript/stars-en.tex) · [Markdown](01_manuscript/stars-en.md) | [PDF](01_manuscript/stars-es.pdf) · [LaTeX](01_manuscript/stars-es.tex) · [Markdown](01_manuscript/stars-es.md) |
| Proof companion | [PDF](05_formalization/companion-en.pdf) · [LaTeX](05_formalization/companion-en.tex) · [Markdown](05_formalization/companion-en.md) | [PDF](05_formalization/companion-es.pdf) · [LaTeX](05_formalization/companion-es.tex) · [Markdown](05_formalization/companion-es.md) |
| Proof ledger | [PDF](06_proof_ledger/ledger-en.pdf) · [LaTeX](06_proof_ledger/ledger-en.tex) · [Markdown](06_proof_ledger/ledger-en.md) | [PDF](06_proof_ledger/ledger-es.pdf) · [LaTeX](06_proof_ledger/ledger-es.tex) · [Markdown](06_proof_ledger/ledger-es.md) |

En un multigrafo bipartito 4-regular, ¿qué órdenes de los tres colores restantes se extienden en la segunda estrella? El Teorema 1.1 caracteriza el caso de cuatro órdenes por un puente mixto. El Teorema 7.1 determina cuándo seis vértices de grado dos pueden recibir seis paletas distintas. El companion compara las demostraciones y la guía vincula cada enunciado con Lean.

## Inspect the proof

- [Eight Lean statements](05_formalization/lean/Paper.lean) and [source archive](05_formalization/TwoStars-Lean-v1.0.zip). Both paper PDFs embed this archive.
- [Recorded clean build](05_formalization/audit/freeze.json), [axioms](05_formalization/audit/lean.log) and [dependency pins](05_formalization/FREEZE.json). The project and Galvin closure were rebuilt against cached Mathlib.
- [Finite certificates](05_formalization/certo) and [short table](05_formalization/audit/single_path.json). The five-switch bound starts with a target on the enlarged boundary.
- [Small interiors](02_validation/v1.0/small_interiors.json) and [reproduction script](03_reproducibility/small_interiors.py) for the question about six orders. The experiment covers up to five vertices per side and is separate from the eight proofs.
- [Internal review](02_validation/v1.0/README.md), [literature](02_validation/v1.0/LITERATURE.md), [reproduction](03_reproducibility/README.md) and [SHA-256 manifest](04_integrity/SHA256SUMS).
- [Separate Lean package for Palomar](https://github.com/jtraverso/two-precolored-stars-lean). That project uses Lake modules and separates the comparison problem from the solution. The archive here is the paper build.

See [citation metadata](CITATION.cff) and [licensing](COPYRIGHT.md).
