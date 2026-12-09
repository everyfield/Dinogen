# DINOGEN — Research and Development Roadmap

**Mission:** build a reproducible computational platform for evidence-based reconstruction of extinct dinosaur biology. The platform must separate direct observations, statistical inferences, and speculative hypotheses.

## Design principle learned from the dire-wolf case

The 2025 Colossal Biosciences dire-wolf project publicly described 20 genomic edits across 14 genes in grey-wolf cells, followed by somatic-cell nuclear transfer. The work demonstrates a pipeline connecting ancient DNA, comparative genomics, candidate-variant selection, genome editing, and cloning. It does **not** mean that a complete dire-wolf genome or extinct evolutionary lineage was restored: the resulting animals are derived from grey-wolf cells and carry selected traits/variants.

DINOGEN should learn from the computational and evidentiary workflow—not copy the marketing claim of literal resurrection. The platform will use precise labels such as *ancestral-state estimate*, *trait-associated variant*, *engineered proxy*, and *extinct-lineage reconstruction hypothesis*.

Reference reading:
- AP News, 2025 report on the engineered grey-wolf-derived animals: https://apnews.com/article/56d6c192c5d968731b448081aa4149fe
- Scientific American / Nature reporting on the scientific debate (15 August 2025): https://www.scientificamerican.com/article/the-scientific-debate-over-colossals-de-extinct-dire-wolves/
- Azevedo & Magalhães-Sant'Ana (2025), review of welfare, ethics, and classification: https://doi.org/10.3390/ani15131839
- Höglund (2025), "How to clone a Dire Wolf?": https://doi.org/10.1038/s44319-025-00474-w

## Phase 1 — Comparative genomics foundation (active)

**Goal:** prove that the data pipeline is reproducible before making biological claims.

- Download and checksum the five pinned living-archosaur assemblies.
- Verify each assembly accession, taxon, annotation release, genome FASTA, and matching protein FASTA.
- Run FASTA QC and retain an auditable data manifest.
- Prepare primary protein isoforms and run OrthoFinder.
- Review orthogroups, duplication/loss patterns, and gene-tree/species-tree discordance.
- Build selected MAFFT alignments and IQ-TREE phylogenies.
- Implement leave-one-species-out ancestral-state validation.
- Publish a baseline report with software versions, parameters, coverage, uncertainty, and failed/missing inputs.

**Exit criteria:** the same pinned inputs and documented environment reproduce the same analysis outputs; held-out validation metrics are reported; no dinosaur-specific sequence is claimed.

## Phase 2 — Ancient-DNA evidence framework

**Goal:** support authentic ancient DNA datasets from extinct taxa where such material exists.

- Add raw-read metadata and immutable checksums.
- Record fragment length distributions, sequencing depth, base quality, and terminal damage patterns.
- Add contamination-screening and mapping-quality summaries.
- Track reference bias, callable sites, missingness, and ambiguous bases.
- Compare alternative references and alignments where feasible.
- Keep low-coverage positions uncertain rather than filling them with confident-looking guesses.

**Important boundary:** this phase does not assume that recoverable non-avian dinosaur DNA exists. It prepares robust methods for suitable ancient-DNA datasets and for testing the platform on younger extinct taxa.

## Phase 3 — Gene function and trait evidence

**Goal:** connect sequence differences to biological traits without treating correlation as causation.

- Integrate curated gene ontology, protein domains, expression atlases, and published genotype–phenotype evidence.
- Track evidence by species, tissue, developmental stage, and experimental context.
- Separate conserved function, trait association, experimentally supported causality, and computational prediction.
- Add a candidate-trait evidence table with confidence, contradictory evidence, and provenance.
- Avoid selecting a small set of visually appealing variants as if they represented an entire extinct genome.

## Phase 4 — Fossil and anatomical reconstruction

**Goal:** make anatomy a first-class evidence stream, not an illustration added at the end.

- Store specimen-level fossil measurements, taxonomic identification, geological age, locality metadata, and publication provenance.
- Support 3D meshes/landmarks and preserve original specimen geometry.
- Reconstruct missing elements using multiple comparative references and explicit uncertainty.
- Model soft-tissue envelopes only where supported by attachment scars, extant phylogenetic bracketing, or other evidence.
- Distinguish measured, interpolated, and hypothesized anatomical regions in every output.

## Phase 5 — Developmental biology and biomechanics

**Goal:** test whether reconstructed anatomy is compatible with plausible growth and movement.

- Curate published bird and crocodilian embryology/development datasets.
- Compare developmental pathways and skeletal patterning with explicit homology caveats.
- Build growth and allometric models from measured living and fossil taxa.
- Add musculoskeletal geometry, joint constraints, mass distribution, and locomotor simulations.
- Validate models against living animals and known fossil trackways where possible.
- Report parameter sensitivity and multiple plausible outcomes rather than a single definitive animation.

## Phase 6 — Integrated dinosaur reconstruction

**Goal:** generate a versioned, evidence-linked reconstruction for a selected taxon.

Each model should include:
- genomic and phylogenetic evidence;
- fossil specimen and anatomical measurements;
- inferred muscles/soft tissues with confidence labels;
- developmental and biomechanical constraints;
- alternative hypotheses;
- a machine-readable provenance record and human-readable research report.

The output is a best-supported reconstruction under stated assumptions—not a claim of complete certainty.

## Phase 7 — Long-term biotechnology interface (research-only)

**Goal:** understand what future biotechnology could and could not test.

- Review genome-editing, cell reprogramming, cloning, reproductive biology, and surrogate compatibility literature.
- Build a computational evidence matrix for candidate traits, genetic background effects, pleiotropy, developmental constraints, and uncertainty.
- Explicitly distinguish an engineered proxy from an organism belonging to the extinct lineage.
- Include animal welfare, biodiversity, ecological suitability, and regulatory review as mandatory gates.

This software project will not provide wet-lab instructions or attempt embryo manipulation, cloning, or animal experimentation. Those activities require qualified research institutions, legal authorization, biosafety review, and independent animal-welfare oversight. No current evidence establishes a feasible route to creating a living non-avian dinosaur.

## Immediate next actions

1. Run `python -m dinogen.reference_panel` locally and preserve the complete log.
2. Confirm the five assembly downloads and assembly-matched protein FASTAs; do not substitute another assembly if a product is missing.
3. Run the existing tests and record tool versions.
4. Complete the first OrthoFinder run only after all inputs pass validation.
5. Produce the first reproducible orthogroup and phylogeny report before adding more modules.

## Success metrics

- **Data integrity:** every input has a source, accession/version, retrieval timestamp, and SHA-256.
- **Reproducibility:** pipeline versions and parameters are captured; reruns are auditable.
- **Predictive validity:** held-out living-taxon performance and calibration are reported.
- **Scientific honesty:** every output is labelled observed, inferred, or hypothesis; uncertainty and missing data remain visible.
- **Integration:** genomic, fossil, developmental, and biomechanical evidence can be traced to a single reconstruction.
