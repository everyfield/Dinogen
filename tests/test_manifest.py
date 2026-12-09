import json
from pathlib import Path


def test_reference_manifest_has_five_pinned_living_taxa():
    manifest_path = Path(__file__).parents[1] / "data" / "manifest" / "reference_species.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    records = manifest["records"]
    assert len(records) == 5
    assert {record["taxon"] for record in records} == {
        "Gallus gallus",
        "Struthio camelus",
        "Dromaius novaehollandiae",
        "Alligator mississippiensis",
        "Crocodylus porosus",
    }
    for record in records:
        assert record["accession"].startswith(("GCA_", "GCF_"))
        assert record["assembly_name"]
        assert record["source_url"].startswith("https://")
        assert record["status"] == "accession_verified_pending_download"
