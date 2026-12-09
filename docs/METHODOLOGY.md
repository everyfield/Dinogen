# Scientific methodology and limitations

## Evidence classes
- **Observed:** sequences, assembly metadata, fossil measurements, and published observations with provenance.
- **Inferred:** alignments, phylogenies, ancestral states, and statistical estimates under explicit methods.
- **Hypotheses:** interpretations requiring independent testing.

## Comparative taxa
Chicken, ostrich, emu, American alligator, and saltwater crocodile are living comparative taxa, not direct samples of non-avian dinosaur DNA.

## Quality
FASTA checks report parsing, duplicate IDs, empty records, and invalid symbols. They do not estimate assembly completeness or contamination. Missing sequence or an unannotated gene is not proof of gene loss.

## Orthology
Homology and orthology are not interchangeable. Inference must account for duplication and loss and retain method/version/parameters. A best-hit match is not definitive orthology; the full module remains pending.

## Ancestral reconstruction
Ancestral states are conditional estimates under an alignment, tree, substitution model, and sampling scheme. DINOGEN retains site-level posterior probabilities and marks low-confidence sites uncertain. IQ-TREE state-file parsing is implemented; full inference and validation remain pending.

## Validation
The planned leave-one-species-out benchmark removes one living taxon, infers states using the remaining taxa and a documented model/tree, then compares predictions with the held-out observed sequence. Report callable-site coverage, exact-match accuracy, ambiguity handling, calibration, and limitations. This is not validation against dinosaur DNA.

## Reproducibility
Record software versions, arguments, input checksums, source accessions, assembly versions, retrieval dates, and output checksums.
