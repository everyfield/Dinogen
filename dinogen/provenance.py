"""SQLite dataset manifest with explicit provenance fields."""
import sqlite3
from pathlib import Path

SCHEMA="""CREATE TABLE IF NOT EXISTS datasets (
 id INTEGER PRIMARY KEY, taxon TEXT NOT NULL, provider TEXT NOT NULL,
 accession TEXT, assembly_version TEXT, source_url TEXT, retrieved_at TEXT,
 sha256 TEXT, local_path TEXT, data_type TEXT NOT NULL,
 status TEXT NOT NULL DEFAULT 'metadata_only', notes TEXT
);"""

def connect(path:str|Path="dinogen.sqlite3")->sqlite3.Connection:
    db=sqlite3.connect(path); db.execute(SCHEMA); db.commit(); return db

def add_dataset(connection:sqlite3.Connection,*,taxon:str,provider:str,data_type:str,
 accession:str|None=None,assembly_version:str|None=None,source_url:str|None=None,
 retrieved_at:str|None=None,sha256:str|None=None,local_path:str|None=None,
 status:str="metadata_only",notes:str|None=None)->int:
    """Unknown values must be None, never guessed."""
    cur=connection.execute("""INSERT INTO datasets
    (taxon,provider,accession,assembly_version,source_url,retrieved_at,sha256,
     local_path,data_type,status,notes) VALUES (?,?,?,?,?,?,?,?,?,?,?)""",
    (taxon,provider,accession,assembly_version,source_url,retrieved_at,sha256,
     local_path,data_type,status,notes))
    connection.commit(); return int(cur.lastrowid)
