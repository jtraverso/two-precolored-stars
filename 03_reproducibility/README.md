# Reproduction guide

Use a fresh checkout. Run the commands from the repository root. Python 3.11 or later, PyMuPDF and Node.js suffice for the checks against the saved evidence. The authoring system used PyMuPDF 1.28.2. A clean working directory matters because the integrity check includes every distributed file.

```sh
python 03_reproducibility/verify.py
```

The command compares the finite replay, labeled examples, path table, all joins, certificate data, Lean import closure, audit output and freeze hashes. It then compares the formulas, numbers, code identifiers, bibliography and numbered headings across languages, inspects every PDF hyperlink against the Markdown sources, checks figure sources and typography logs, reads both embedded archives and verifies the SHA-256 manifest. It does not invoke a proof search or contact a registry.

## Rebuild the documents

In a separate working copy install Pandoc 3.12.1 or compatible, Tectonic with the required LaTeX bundle, and PyMuPDF. Use the executable search path for Pandoc and Tectonic. Set OFFLINE=1 to require an already populated Tectonic cache.

```sh
python 03_reproducibility/typeset.py
python 03_reproducibility/attach.py
python 03_reproducibility/verify.py --record
```

Markdown is the editorial source. The figure program draws the SVG and TikZ versions from shared coordinates. The TeX files compile from their own directories. The attach step makes a source ZIP and embeds it in both paper PDFs. The record option generates fresh verification records and skips comparison with the distributed byte manifest. PDF creation timestamps and tool versions can change file digests, so preserve the released records separately when reproducing.

## Rebuild Lean

See [the formalization instructions](../05_formalization/README.md). A clean Lean replay is a separate operation that changes the build records. Keep the original checkout intact.
