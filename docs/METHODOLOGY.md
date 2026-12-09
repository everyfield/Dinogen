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


## Orthology workflow

DINOGEN uses OrthoFinder on protein FASTA files, one file per species. Each file must contain the proteome for the same pinned assembly recorded in the manifest. Before analysis, OrthoFinder's `primary_transcript` utility is used to retain the longest protein isoform per gene; the original downloaded proteomes are retained unchanged.

The initial run uses DIAMOND for sequence searches, MSA-based gene-tree inference, FAMSA for alignments, and FastTree for gene trees. This is a screening-wide workflow. IQ-TREE is reserved for selected orthogroups where a more computationally intensive, model-explicit phylogenetic analysis is justified. OrthoFinder output is not treated as proof that every member of an orthogroup is a one-to-one ortholog: duplication events, gene-tree/species-tree discordance, annotation quality, and taxon sampling must be reviewed.

The two crocodilian assemblies currently pinned in the manifest are GenBank scaffold-level drafts. Protein annotations may not be available for those exact assemblies. DINOGEN must not silently substitute protein sequences from another assembly; unresolved proteome inputs block the five-taxon analysis until an assembly-matched protein set or documented annotation pipeline is available.

OrthoFinder usage and input requirements: [official project documentation](https://github.com/OrthoFinder) and [official installation/tutorial](https://orthofinder.org/).
