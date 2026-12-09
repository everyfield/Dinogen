# Scientific methodology and limitations

## Evidence classes
- **Observed:** sequences, assembly metadata, fossil measurements, and published observations with provenance.
- **Inferred:** alignments, phylogenies, ancestral states, anatomical reconstructions, and statistical estimates under explicit methods.
- **Hypotheses:** interpretations requiring independent testing.

Every output must identify its evidence class, input dataset versions, method, parameters, and uncertainty. Visual plausibility is not evidence of biological accuracy.

## Comparative taxa
Chicken, ostrich, emu, American alligator, and saltwater crocodile are living comparative taxa. Birds are living dinosaurs in the phylogenetic sense, but their genomes are not direct samples of extinct non-avian dinosaur genomes. Crocodilians provide an important living archosaur comparison, not a direct ancestor template.

## Ancient DNA
Ancient DNA is typically fragmented and chemically damaged, and may be contaminated by modern environmental or handling DNA. Any future ancient-DNA module must retain raw-read provenance and report fragment length, coverage, terminal damage patterns, contamination assessment, mapping quality, reference bias, and callable-site coverage. A consensus sequence must not conceal low coverage or ambiguous positions. The current reference panel is modern comparative genomic data, not ancient dinosaur DNA.

## Quality
FASTA checks report parsing, duplicate IDs, empty records, and invalid symbols. They do not estimate assembly completeness or contamination. Missing sequence or an unannotated gene is not proof of gene loss.

## Orthology
Homology and orthology are not interchangeable. Inference must account for duplication and loss and retain method/version/parameters. A best-hit match is not definitive orthology. OrthoFinder is a screening-wide workflow; individual orthogroups require review for duplication, gene-tree/species-tree discordance, annotation quality, and taxon sampling.

DINOGEN uses one protein FASTA per species, tied to the exact pinned assembly. Before analysis, OrthoFinder's primary-transcript utility is used to retain the longest protein isoform per gene; original downloaded proteomes remain unchanged. The pinned crocodilian accessions have NCBI protein annotation records, but local product availability and FASTA integrity remain unverified until the downloads are run. No protein set from a different assembly may be substituted silently.

## Ancestral reconstruction and validation
Ancestral states are conditional estimates under an alignment, tree, substitution model, and sampling scheme. DINOGEN retains site-level posterior probabilities and marks low-confidence sites uncertain. IQ-TREE state-file parsing is implemented; full inference and validation remain pending.

The planned leave-one-species-out benchmark removes one living taxon, infers states using the remaining taxa and a documented model/tree, then compares predictions with the held-out observed sequence. Report callable-site coverage, exact-match accuracy, ambiguity handling, calibration, and limitations. This tests predictive performance among sampled living taxa; it is not validation against dinosaur DNA.

## Extinct species, engineered proxies, and lineage identity
A genetically engineered proxy derived from a living species is not equivalent to recovering an extinct species or its evolutionary lineage. The 2025 Colossal dire-wolf announcement described editing 20 genomic sites across 14 genes in grey-wolf cells, followed by cloning. This is a useful case study in ancient-DNA comparison, variant prioritization, genome editing, and somatic-cell nuclear transfer. It does not establish that the resulting animals are genetically complete dire wolves. DINOGEN must describe engineered organisms precisely and must not equate a handful of reconstructed traits with species resurrection.

For every proposed trait, distinguish:
1. direct fossil or ancient-sequence observation;
2. variant associated with a trait in living species;
3. functional effect experimentally demonstrated in a relevant biological context;
4. predicted effect based on computational inference;
5. unknown or conflicting evidence.

A variant associated with a phenotype is not automatically causal, and a gene's effect can depend on genetic background, development, environment, and interactions with other genes.

## Fossil-informed anatomy and biomechanics
Anatomical reconstruction must preserve measured fossil geometry and mark reconstructed regions separately. Use ranges or competing models where articulation, soft tissue, or preservation is uncertain. Musculoskeletal and locomotor simulations must state assumptions about mass distribution, muscle architecture, joint range, and material properties. A simulation output is a model prediction, not an observation of extinct-animal behavior.

## Development, welfare, and biosafety
Developmental biology should initially be studied through published datasets and non-invasive computational comparisons of living archosaurs. DINOGEN's long-term biotechnology interface is limited to literature review and computational evidence assessment. It is not a protocol for genome editing, embryo manipulation, cloning, or animal experimentation. Any such work requires specialist institutions, regulatory approval, biosafety review, and independent animal-welfare oversight.

## Reproducibility
Record software versions, arguments, input checksums, source accessions, assembly versions, retrieval dates, and output checksums. Preserve original inputs and make derived datasets traceable to them.
