# Formalization and reproducibility

The eight paper statements are in [lean/Paper.lean](lean/Paper.lean). The two companions explain the alternative proofs. The distributed archive contains all project sources, the dependency lock, certificates, audit and scripts. The two paper PDFs carry the same archive. Run verification from this folder or an unpacked copy.

## Finite and source checks

With Python 3.11 or later and Node.js, run `python verify.py` from the full repository. For the standalone archive use `node audit/check.js`, `python audit/single_path.py`, `python audit/joins.py` and `python lean/generate_traces.py --check`. The full verifier additionally compares the printed tables with the manuscript in the parent directory.

## Lean replay

Use a fresh copy of this folder. The dependency sources are obtained by Git object ID from [Galvin–Dinitz](https://github.com/jtraverso/galvin-dinitz/tree/84dcda4c2a760f2b52b7e813affe7e6968f8bfce). Use an absolute path to the Mathlib package directory containing the built mathlib checkout c55e6e786f49471c72fbddbec5415808896aec1e and its sibling dependencies. Use the Lean version in `lean/lean-toolchain` through elan.

```sh
git clone --no-checkout https://github.com/jtraverso/galvin-dinitz.git /path/to/galvin
python lean/stage.py /path/to/galvin
python lean/freeze.py /path/to/.lake/packages
```

The last step writes new records to the copy. It starts with an empty project build directory, recompiles the 13 imported dependency modules and the 95 local modules, and reuses the pinned Mathlib cache. Compare theorem statements and axiom lists across platforms. Compiled object digests describe the recorded build. The five supplementary checks are separate from the 362 declarations queried in the project audit.

The [CERTO 0.41.0 source](https://github.com/jtraverso/certo-math/tree/v0.41.0) corresponds to revision 2058df1f297c096ec71d5564b6ec57f914b9db31. The executable proof needs neither the generator nor a solver. To investigate the search, use a disposable copy, put the pinned CERTO src directory on PYTHONPATH, and run `python -B certo/check_short.py`. Compare the JSON result with `audit/negative.json`. The historical driver `certo/build.py` contains helper functions and requires a separate reference tree when called directly. The main Lean proof uses the four short traces, while the reference search data and rejection tests document how the certificates were checked.

Project code is under the Apache License 2.0. Third-party code remains subject to its own license. The prose and drawings are licensed under CC BY 4.0.
