import os
import subprocess
import sys
from pathlib import Path

_ENV_PYTHON = Path(r"C:\Users\Ankit\miniconda3\envs\P\python.exe")
if _ENV_PYTHON.exists() and Path(sys.executable).resolve() != _ENV_PYTHON.resolve():
    env = os.environ.copy()
    env["PYTHONNOUSERSITE"] = "1"
    raise SystemExit(subprocess.call([str(_ENV_PYTHON), *sys.argv], env=env))

from app.services.ingestion import load_file, chunk_documents
from app.rag.vectorstore import add_documents


docs = load_file(Path("data/sample_kb/company_it_handbook.md"))
chunks = chunk_documents(docs)

ids = add_documents(chunks)
print(f"Indexed {len(ids)} chunks into Pinecone successfully.")
