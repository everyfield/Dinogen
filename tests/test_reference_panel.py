import json
import sqlite3
import zipfile

from dinogen.reference_panel import download_reference_panel, load_manifest


def test_load_manifest_has_five_unique_pinned_accessions():
    records = load_manifest("data/manifest/reference_species.json")
    assert len(records) == 5
    assert len({record["accession"] for record in records}) == 5
    assert all(record["accession"].startswith(("GCA_", "GCF_")) for record in records)


def test_download_panel_registers_archive_and_fasta_checksums(tmp_path, monkeypatch):
    import dinogen.reference_panel as panel

    def fake_download(accession, destination, include=("genome", "protein", "gff3")):
        destination.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(destination, "w") as bundle:
            bundle.writestr(
                f"ncbi_dataset/data/{accession}/genomic.fna",
                ">chr1\nACGT\n",
            )
            bundle.writestr(
                f"ncbi_dataset/data/{accession}/protein.faa",
                ">XP_1\nMPEP\n",
            )
        return destination

    monkeypatch.setattr(panel, "download_ncbi_assembly", fake_download)
    manifest = tmp_path / "manifest.json"
    manifest.write_text(json.dumps({
        "records": [{
            "taxon": "Gallus gallus",
            "common_name": "chicken",
            "provider": "NCBI RefSeq",
            "accession": "GCF_016699485.2",
            "assembly_name": "test",
            "source_url": "https://example.invalid/assembly"
        }]
    }), encoding="utf-8")

    database = tmp_path / "dinogen.sqlite3"
    results = download_reference_panel(
        manifest_path=manifest,
        data_root=tmp_path / "data",
        database_path=database,
    )
    assert len(results) == 1
    assert results[0]["protein_status"] == "available"
    assert len(results[0]["genome_files"]) == 1
    assert len(results[0]["protein_files"]) == 1

    connection = sqlite3.connect(database)
    try:
        rows = connection.execute(
            "SELECT data_type, status, sha256 FROM datasets ORDER BY id"
        ).fetchall()
    finally:
        connection.close()
    assert {row[0] for row in rows} == {
        "ncbi_datasets_archive", "genomic_fasta", "protein_fasta"
    }
    assert all(row[1] == "downloaded" and len(row[2]) == 64 for row in rows)


def test_download_panel_records_missing_protein_product(tmp_path, monkeypatch):
    import dinogen.reference_panel as panel

    def fake_download(accession, destination, include=("genome", "protein", "gff3")):
        destination.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(destination, "w") as bundle:
            bundle.writestr(
                f"ncbi_dataset/data/{accession}/genomic.fna",
                ">chr1\nACGT\n",
            )
        return destination

    monkeypatch.setattr(panel, "download_ncbi_assembly", fake_download)
    manifest = tmp_path / "manifest.json"
    manifest.write_text(json.dumps({
        "records": [{
            "taxon": "Alligator mississippiensis",
            "common_name": "alligator",
            "provider": "NCBI GenBank",
            "accession": "GCA_030867065.1",
            "source_url": "https://example.invalid/assembly"
        }]
    }), encoding="utf-8")

    database = tmp_path / "dinogen.sqlite3"
    results = download_reference_panel(
        manifest_path=manifest,
        data_root=tmp_path / "data",
        database_path=database,
    )
    assert results[0]["protein_status"] == "not_provided"
    connection = sqlite3.connect(database)
    try:
        status = connection.execute(
            "SELECT status FROM datasets WHERE data_type='protein_fasta'"
        ).fetchone()[0]
    finally:
        connection.close()
    assert status == "not_provided"
