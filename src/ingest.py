# src/ingest.py
import pathlib, chromadb

client = chromadb.PersistentClient(path="./.chroma")
col = client.get_or_create_collection("help_center", metadata={"hnsw:space": "cosine"})

def chunk(text, size=800, overlap=100):
    out, i = [], 0
    while i < len(text):
        out.append(text[i:i+size])
        i += size - overlap
    return out

ids, docs, metas = [], [], []
for f in pathlib.Path("docs").glob("*.md"):
    for n, c in enumerate(chunk(f.read_text())):
        ids.append(f"{f.stem}-{n}")
        docs.append(c)
        metas.append({"source": f.name, "chunk": n})

col.upsert(ids=ids, documents=docs, metadatas=metas)
print(f"Indexed {len(ids)} chunks")