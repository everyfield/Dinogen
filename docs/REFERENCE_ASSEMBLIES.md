# Verified reference assemblies

The following are living comparative taxa, not dinosaur DNA. Accession versions are pinned so later database updates do not silently change the inputs.

| Taxon | Assembly | Accession | Assembly level | Record |
|---|---|---|---|---|
| Chicken (*Gallus gallus*) | bGalGal1.mat.broiler.GRCg7b | GCF_016699485.2 | Chromosome | [NCBI Datasets](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016699485.2/) |
| Ostrich (*Struthio camelus*) | bStrCam1.hap1 | GCF_040807025.1 | Chromosome | [NCBI BioProject](https://www.ncbi.nlm.nih.gov/bioproject/1165802) |
| Emu (*Dromaius novaehollandiae*) | bDroNov1.hap1 | GCF_036370855.1 | Chromosome | [NCBI BioProject](https://www.ncbi.nlm.nih.gov/bioproject/1099263) |
| American alligator (*Alligator mississippiensis*) | rAllMis1 | GCA_030867065.1 | Scaffold | [NCBI BioProject](https://www.ncbi.nlm.nih.gov/bioproject/1006700) |
| Saltwater crocodile (*Crocodylus porosus*) | Cpor_3.0 | GCA_000768395.2 | Scaffold | [Assembly record](https://ngdc.cncb.ac.cn/gwh/ncbi_assembly/37777/show) |

## Interpretation and limitations

- The three bird assemblies are RefSeq accessions; the two crocodilian assemblies above are GenBank accessions.
- The alligator and saltwater crocodile records are scaffold-level drafts. They are not equivalent in contiguity to the chromosome-level bird assemblies.
- The manifest records verified accession metadata only. It does not claim that any assembly has been downloaded, checksum-verified locally, or passed DINOGEN quality checks.
- NCBI may not provide protein FASTA products for every assembly. Protein availability and annotation versions must be checked per taxon before orthology analysis. Do not silently substitute proteins from a different assembly.
- The chicken reference is a broiler maternal haplotype, while the ostrich and emu accessions are haplotype 1 assemblies. Individual and haplotype provenance must remain attached to results.

## Download

Install the NCBI Datasets CLI, then call the downloader with one pinned accession. DINOGEN requests genome, protein, and GFF3 products; NCBI may omit unavailable products.

```python
from dinogen.downloader import download_ncbi_assembly, extract_genomic_fastas, extract_protein_fastas

archive = download_ncbi_assembly(
    "GCF_016699485.2",
    "data/raw/chicken/GCF_016699485.2.zip",
)
genomes = extract_genomic_fastas(archive, "data/processed/chicken/genome")
proteomes = extract_protein_fastas(archive, "data/processed/chicken/protein")
```

Do not commit downloaded genomes or proteomes to Git. Record retrieval time, archive checksum, assembly report, and the exact file checksums in the provenance database.
