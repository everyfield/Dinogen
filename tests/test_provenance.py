from dinogen.provenance import add_dataset,connect

def test_unknown_metadata_stays_null(tmp_path):
 db=connect(tmp_path/"manifest.sqlite3")
 i=add_dataset(db,taxon="Gallus gallus",provider="NCBI",data_type="genome")
 assert db.execute("SELECT accession,assembly_version,sha256 FROM datasets WHERE id=?",(i,)).fetchone()==(None,None,None)
