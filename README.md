# DINOGEN

DINOGEN is an open-source computational research platform for studying extinct dinosaur biology through comparative genomics, phylogenetics, ancestral-state inference, developmental biology, and fossil evidence.

> **Scientific boundary:** no verified non-avian dinosaur genome is included in this project. Living birds and crocodilians are comparative reference taxa, not dinosaur DNA. Inferred sequences must never be labelled as verified dinosaur sequences.

## Phase 1 — Comparative Genomics MVP

Python 3.12+, Biopython, MAFFT, IQ-TREE 2, SQLite, Streamlit, and pytest.

### Implementation status

- [x] Scientific scope, provenance schema, and reference-taxa manifest
- [x] FASTA structural/alphabet quality checks
- [x] Five pinned NCBI assembly accessions documented; NCBI Datasets download wrapper requests genome/protein/GFF3 products
- [x] OrthoFinder orchestration, proteome validation, primary-isoform preparation, and run provenance; actual five-taxon run pending
- [x] MAFFT and IQ-TREE 2 command wrappers
- [x] IQ-TREE ancestral-state posterior parser
- [x] Held-out sequence comparison metrics; full leave-one-species-out orchestration pending
- [x] Minimal Streamlit manifest/FASTA-QC interface
- [x] Initial comparison report explicitly records that no sequence analysis has yet been performed

A checked box means code exists; it does not imply external tools were run or scientific results were generated. CI runs the test suite on pushes; check the repository Actions tab for the latest result.

## Quick start

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows: .venv\\Scripts\\Activate.ps1
python -m pip install -e ".[dev]"
pytest
streamlit run app.py
```

Install MAFFT, IQ-TREE 2, OrthoFinder (including DIAMOND, FAMSA, and FastTree), and the NCBI Datasets CLI separately and ensure their executables are on PATH. See [docs/INSTALLATION.md](docs/INSTALLATION.md), [docs/REFERENCE_ASSEMBLIES.md](docs/REFERENCE_ASSEMBLIES.md), and [docs/METHODOLOGY.md](docs/METHODOLOGY.md) for pinned accessions and analysis caveats.

### Acquire the five-taxon reference panel

After installing the NCBI Datasets CLI, run the download explicitly:

```bash
python -m dinogen.reference_panel
```

This downloads the five pinned assemblies, requests genome/protein/GFF3 products, extracts available FASTA files, and registers archive and file SHA-256 checksums in `dinogen.sqlite3`. Protein FASTA is not guaranteed for every assembly; missing products are recorded rather than replaced with another assembly. Downloads may be large. Raw data are excluded from Git. To download one taxon only, pass `--taxon "Gallus gallus"` (repeat `--taxon` for multiple taxa).

## Data policy

Every dataset must retain provider, accession, assembly/version, retrieval timestamp, source URL, checksum, and local path. Missing values remain missing; absence from an assembly is not evidence of biological gene loss. Raw downloads are not committed to Git.

## Repository map

- `dinogen/` — application package
- `data/manifest/` — dataset provenance manifests
- `docs/` — installation and methodology
- `tests/` — automated tests
- `reports/` — generated reports

## License

MIT. See [LICENSE](LICENSE).
