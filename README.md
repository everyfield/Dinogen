# DINOGEN

DINOGEN is an open-source computational research platform for reconstructing extinct dinosaur biology from comparative genomics, ancient-DNA methods, evolutionary inference, developmental biology, fossils, and biomechanics.

> **Scientific boundary:** no verified non-avian dinosaur genome is available to this project. Living birds and crocodilians are comparative reference taxa, not dinosaur DNA. Engineered living-animal proxies are not the same thing as resurrecting an extinct evolutionary lineage.

## Research strategy

DINOGEN separates three evidence levels:

- **Observed:** measured fossil traits, sequenced DNA, assembly annotations, and published biological observations with provenance.
- **Inferred:** phylogenies, ancestral sequences, reconstructed anatomy, and model predictions with quantified uncertainty.
- **Hypotheses:** proposed biological interpretations requiring independent testing.

The long-term goal is an integrated, evidence-traceable dinosaur model—not an unsupported claim that a predicted genome is authentic dinosaur DNA.

## Development phases

1. **Comparative genomics foundation (current):** assemble a reproducible living-archosaur reference panel; validate FASTA data; infer orthogroups and phylogenies; benchmark ancestral-state inference by holding out living species.
2. **Ancient-DNA research framework:** add damage-aware ancient-DNA metadata, contamination checks, fragment-length and coverage summaries, mapping/reference-bias warnings, and explicit uncertainty. This prepares the platform for genuine ancient DNA datasets where available; it does not imply dinosaur DNA exists.
3. **Trait and gene-function evidence:** connect orthogroups and conserved elements to curated gene-function, expression, and phenotype evidence. Distinguish experimentally supported effects from associations and predictions.
4. **Fossil-informed morphology:** ingest published measurements and 3D fossil-derived geometry; reconstruct missing anatomy with explicit alternatives and confidence ranges.
5. **Development and biomechanics:** model growth, musculoskeletal constraints, posture, locomotion, and plausible soft-tissue envelopes using living archosaur comparisons and fossil constraints.
6. **Integrated reconstruction:** combine genomic, anatomical, developmental, and ecological evidence into versioned taxon-specific models with uncertainty maps and reproducible reports.
7. **Long-term biotechnology interface:** provide a literature-grounded, computational assessment of candidate traits, edit evidence, developmental compatibility, and welfare/ecological risks. Any real genome editing, embryo work, cloning, or animal experimentation is outside this software MVP and requires qualified institutions, legal approvals, and independent animal-welfare review.

See [the detailed roadmap](docs/ROADMAP.md), [methodology](docs/METHODOLOGY.md), and [pinned reference assemblies](docs/REFERENCE_ASSEMBLIES.md).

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

After installing the NCBI Datasets CLI, run:

```bash
python -m dinogen.reference_panel
```

This downloads the five pinned assemblies, requests genome/protein/GFF3 products, extracts available FASTA files, and registers archive and file SHA-256 checksums in `dinogen.sqlite3`. A missing product is recorded rather than silently replaced with data from another assembly. Downloads may be large. Raw data are excluded from Git. To download one taxon only, pass `--taxon "Gallus gallus"` (repeat `--taxon` for multiple taxa).

## Data policy

Every dataset must retain provider, accession, assembly/version, retrieval timestamp, source URL, checksum, and local path. Missing values remain missing; absence from an assembly is not evidence of biological gene loss. Raw downloads are not committed to Git.

## Repository map

- `dinogen/` — application package
- `data/manifest/` — dataset provenance manifests
- `docs/` — installation, methodology, roadmap, and reference assemblies
- `tests/` — automated tests
- `reports/` — generated reports

## License

MIT. See [LICENSE](LICENSE).
