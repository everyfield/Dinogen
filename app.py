"""Minimal Streamlit entry point for manifest review and FASTA QC."""
import json
from pathlib import Path
import tempfile
import streamlit as st
from dinogen.quality import check_fasta

st.set_page_config(page_title="DINOGEN",layout="wide")
st.title("DINOGEN — Comparative Genomics")
st.caption("Living comparative taxa are not direct dinosaur genome samples.")
manifest=Path("data/manifest/reference_species.json")
if manifest.exists():
    records=json.loads(manifest.read_text(encoding="utf-8"))["records"]
    st.subheader("Reference taxa manifest")
    st.dataframe(records,use_container_width=True)
else:
    st.warning("Reference manifest not found from the current working directory.")
st.subheader("FASTA integrity check")
uploaded=st.file_uploader("Upload a FASTA file",type=["fa","fasta","fna"])
if uploaded:
    with tempfile.NamedTemporaryFile(suffix=".fasta",delete=False) as handle:
        handle.write(uploaded.getvalue()); name=handle.name
    report=check_fasta(name)
    st.json(report.to_dict())
    st.info("This check does not establish assembly completeness or contamination.")
