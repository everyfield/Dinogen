# Verified reference assemblies

The panel uses living archosaur reference taxa, not dinosaur DNA. Accession versions are pinned so later database updates cannot silently change the inputs. The two crocodilian selections prioritize same-assembly protein annotation, which is necessary for the initial OrthoFinder workflow.

| Taxon | Assembly | Accession | Assembly level | Annotation / selection reason |
|---|---|---|---|---|
| Chicken (*Gallus gallus*) | bGalGal1.mat.broiler.GRCg7b | GCF_016699485.2 | Chromosome | NCBI Annotation Release 106; broiler maternal haplotype |
| Ostrich (*Struthio camelus*) | bStrCam1.hap1 | GCF_040807025.1 | Chromosome | NCBI Annotation RS_2024_10; VGP haplotype 1 |
| Emu (*Dromaius novaehollandiae*) | bDroNov1.hap1 | GCF_036370855.1 | Chromosome | NCBI Annotation RS_2024_04; VGP haplotype 1 |
| American alligator (*Alligator mississippiensis*) | rAllMis1 | GCF_030867095.1 | Chromosome | NCBI Annotation RS_2023_09; 20,269 protein-coding genes |
| Saltwater crocodile (*Crocodylus porosus*) | CroPor_comp1 | GCF_001723895.1 | Scaffold | NCBI Annotation Release 100; 14,717 protein-coding genes |

## Assembly selection notes

- The selected crocodilian assemblies are RefSeq accessions with protein annotations tied to those exact assemblies. This avoids silently mixing a newer unannotated genome assembly with proteins predicted on a different assembly.
- For *Crocodylus porosus*, the newer GenBank Cpor_3.0 assembly (GCA_000768395.2) has no paired RefSeq accession in the assembly record and no RefSeq protein product set listed. CroPor_comp1 (GCF_001723895.1) is older, but its NCBI annotation provides protein products and its assembly has a reported scaffold N50 of 84,437,661 bp. The age of its annotation is a limitation, not a reason to hide the choice.
- For *Alligator mississippiensis*, rAllMis1 RefSeq GCF_030867095.1 is the chromosome-level annotated assembly. The related GCA_030867065.1 record is a scaffold-level GenBank assembly and is not interchangeable.
- Assembly levels and annotation releases differ among taxa. Protein-coding gene counts are not directly comparable without accounting for annotation pipeline, version, isoform policy, and assembly quality.
- Chicken is a broiler maternal haplotype; ostrich and emu are haplotype 1 assemblies. Individual and haplotype provenance must remain attached to results.
- The manifest records verified accession metadata only. It does not claim that any assembly has been downloaded, checksum-verified locally, or passed DINOGEN quality checks.

## Download

Install the NCBI Datasets CLI, then call the downloader with one pinned accession. DINOGEN requests genome, protein, and GFF3 products; NCBI may omit unavailable products.

```python
from dinogen.downloader import download_ncbi_assembly, extract_genomic_fastas, extract_protein_fastas

archive = download_ncbi_assembly(
    "GCF_016699485.2",
    "data/downloads/chicken/GCF_016699485.2.zip",
)
genomes = extract_genomic_fastas(archive, "data/genomes/chicken/genome")
proteomes = extract_protein_fastas(archive, "data/genomes/chicken/protein")
```

For the complete five-taxon acquisition and provenance registration, run:

```bash
python -m dinogen.reference_panel
```

Do not commit downloaded genomes or proteomes to Git. The downloader records retrieval time, archive checksum, per-file checksums, and exact assembly accessions in the provenance database.
