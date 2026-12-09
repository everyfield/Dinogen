"""Auditable wrappers around MAFFT and IQ-TREE 2."""
from pathlib import Path
import shutil, subprocess

class ExternalToolError(RuntimeError): pass

def require_executable(name:str)->str:
    executable=shutil.which(name)
    if executable is None: raise ExternalToolError(f"Required executable not found on PATH: {name}")
    return executable

def run_mafft(input_fasta:str|Path,output_fasta:str|Path,*,strategy:str="auto")->None:
    executable=require_executable("mafft"); source=Path(input_fasta); output=Path(output_fasta)
    output.parent.mkdir(parents=True,exist_ok=True)
    result=subprocess.run([executable,"--"+strategy,str(source)],capture_output=True,text=True)
    if result.returncode: raise ExternalToolError(f"MAFFT failed ({result.returncode}): {result.stderr.strip()}")
    output.write_text(result.stdout,encoding="utf-8")

def run_iqtree(alignment:str|Path,*,prefix:str|Path,model:str="MFP",
               threads:int=1,ancestral:bool=True)->None:
    executable=require_executable("iqtree2")
    args=[executable,"-s",str(alignment),"-m",model,"-nt",str(threads),"-pre",str(prefix)]
    if ancestral: args.append("-asr")
    result=subprocess.run(args,capture_output=True,text=True)
    if result.returncode: raise ExternalToolError(f"IQ-TREE failed ({result.returncode}): {result.stderr.strip()}")
