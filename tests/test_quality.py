from dinogen.quality import check_fasta

def test_valid_fasta_integrity(tmp_path):
 p=tmp_path/"x.fa"; p.write_text(">a\nACGTNN\n>b\nACGT\n")
 r=check_fasta(p)
 assert r.passed and r.records==2 and r.total_bases==10 and r.ambiguous_bases==2
 assert "does not establish assembly completeness." in r.limitations[0]

def test_duplicate_and_invalid_symbols(tmp_path):
 p=tmp_path/"x.fa"; p.write_text(">x\nACGTZ\n>x\n\n")
 r=check_fasta(p)
 assert not r.passed and r.duplicate_ids==("x",) and r.invalid_symbols==("Z",)
 assert r.empty_records==("x",)

def test_empty_file_fails(tmp_path):
 p=tmp_path/"empty.fa"; p.write_text("")
 assert not check_fasta(p).passed
