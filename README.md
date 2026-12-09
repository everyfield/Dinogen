# DINOGEN

DINOGEN is an open-source computational research platform for studying extinct dinosaur biology through comparative genomics, phylogenetics, ancestral-state inference, developmental biology, and fossil evidence.

> **Scientific boundary:** no verified non-avian dinosaur genome is included in this project. Living birds and crocodilians are comparative reference taxa, not dinosaur DNA. Inferred sequences must never be labelled as verified dinosaur sequences.

## Phase 1 — Comparative Genomics MVP

Python 3.12+, Biopython, MAFFT, IQ-TREE 2, SQLite (default metadata backend), Streamlit, and pytest.

### Status

- [x] Scientific scope and provenance policy
- [ ] Genome acquisition and accession manifest
- [ ] FASTA integrity and quality checks
- [ ] Orthology inference
- [ ] MAFFT alignment
- [ ] IQ-TREE phylogeny and ancestral-state reconstruction
- [ ] Leave-one-species-out validation
- [ ] Streamlit interface and initial report

A checked box means code and tests are present. Planned work is not represented as completed.

## Quick start

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows: .venv\\Scripts\\Activate.ps1
python -m pip install -e ".[dev]"
pytest
```

Install MAFFT and IQ-TREE 2 separately and ensure their executables are on PATH. See [docs/INSTALLATION.md](docs/INSTALLATION.md).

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
