from google import genai
from google.genai import types
import os, sys, json, time, chromadb
from dotenv import load_dotenv

load_dotenv()
llm = genai.Client()
MODEL = os.environ["MODEL"]
col = chromadb.PersistentClient(path="./.chroma").get_collection("help_center")

SYSTEM = """You are a support assistant. Answer ONLY from the provided sources.
Cite sources like [1], [2]. If the sources do not contain the answer,
reply exactly: I don't know based on the available documentation."""

def retrieve(q, k=4):
    r = col.query(query_texts=[q], n_results=k)
    return [
        {"text": d, "source": m["source"], "distance": dist}
        for d, m, dist in zip(r["documents"][0], r["metadatas"][0], r["distances"][0])
    ]

def answer(q):
    chunks = retrieve(q)
    context = "\n\n".join(f"[{i+1}] ({c['source']})\n{c['text']}" for i, c in enumerate(chunks))
    t = time.time()
    resp = llm.messages.create(model=MODEL, max_tokens=500, system=SYSTEM,
        messages=[{"role": "user", "content": f"Sources:\n{context}\n\nQuestion: {q}"}],
    )
    log = {
        "question": q,
        "sources": [(c["source"], round(c["distance"], 3)) for c in chunks],
        "input_tokens": resp.usage.input_tokens,
        "output_tokens": resp.usage.output_tokens,
        "latency_s": round(time.time() - t, 2),
    }
    with open("runs.jsonl", "a") as f:
        f.write(json.dumps(log) + "\n")
    return resp.content[0].text, chunks

if __name__ == "__main__":
    text, chunks = answer(" ".join(sys.argv[1:]))
    print(text)
    print("\nSources:")
    for i, c in enumerate(chunks):
        print(f"[{i+1}] {c['source']} (distance {c['distance']:.3f})")