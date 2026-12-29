# src/ingest.py
import pathlib
import chromadb

try:
    from . import config
except ImportError:
    import config


def chunk(text, size=config.CHUNK_SIZE, overlap=config.CHUNK_OVERLAP):
    out, i = [], 0
    while i < len(text):
        out.append(text[i : i + size])
        i += size - overlap
    return out


def ingest():
    client = chromadb.PersistentClient(path=config.CHROMA_PATH)
    col = client.get_or_create_collection(
        config.COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"},
    )

    ids, docs, metas = [], [], []
    for f in sorted(pathlib.Path(config.DOCS_DIR).glob("*.md")):
        text = f.read_text(encoding="utf-8")
        for n, c in enumerate(chunk(text)):
            ids.append(f"{f.stem}-{n}")
            docs.append(c)
            metas.append({"source": f.name, "chunk": n})

    col.upsert(ids=ids, documents=docs, metadatas=metas)
    print(f"Indexed {len(ids)} chunks")


if __name__ == "__main__":
    ingest()