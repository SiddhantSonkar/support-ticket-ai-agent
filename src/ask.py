# src/ask.py
import json
import sys
import time
import chromadb
from google import genai
from google.genai import types

try:
    from . import config
except ImportError:
    import config

FALLBACK_ANSWER = "I don't know based on the available documentation."

SYSTEM = f"""You are a support assistant. Answer ONLY from the provided sources.
Cite sources like [1], [2]. If the sources do not contain the answer,
reply exactly: {FALLBACK_ANSWER}"""


def get_collection():
    return chromadb.PersistentClient(path=config.CHROMA_PATH).get_collection(
        config.COLLECTION_NAME
    )


def get_client():
    if not config.GEMINI_API_KEY:
        raise RuntimeError(
            "GEMINI_API_KEY is not set. Add it to your .env file or environment."
        )
    return genai.Client(api_key=config.GEMINI_API_KEY)


def retrieve(q, k=config.TOP_K):
    col = get_collection()
    r = col.query(query_texts=[q], n_results=k)
    return [
        {"text": d, "source": m["source"], "distance": dist}
        for d, m, dist in zip(r["documents"][0], r["metadatas"][0], r["distances"][0])
    ]


def write_log(entry):
    with open(config.LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")


def estimate_input_tokens(llm, prompt):
    full_text = f"{SYSTEM}\n\n{prompt}"
    try:
        counted = llm.models.count_tokens(model=config.MODEL, contents=full_text)
        return counted.total_tokens
    except Exception:
        # Rough fallback if token counting fails
        return max(1, len(full_text) // 4)


def answer(q):
    chunks = retrieve(q)
    best_distance = chunks[0]["distance"] if chunks else None

    if not chunks or best_distance > config.MAX_DISTANCE:
        log = {
            "question": q,
            "sources": [(c["source"], round(c["distance"], 3)) for c in chunks],
            "skipped_llm": True,
            "reason": "weak_retrieval",
            "best_distance": round(best_distance, 3) if best_distance is not None else None,
            "input_tokens": 0,
            "output_tokens": 0,
            "latency_s": 0.0,
        }
        write_log(log)
        return FALLBACK_ANSWER, chunks

    context = "\n\n".join(
        f"[{i+1}] ({c['source']})\n{c['text']}" for i, c in enumerate(chunks)
    )
    user_prompt = f"Sources:\n{context}\n\nQuestion: {q}"

    llm = get_client()
    estimated_tokens = estimate_input_tokens(llm, user_prompt)
    if estimated_tokens > config.MAX_INPUT_TOKENS_PER_REQUEST:
        log = {
            "question": q,
            "sources": [(c["source"], round(c["distance"], 3)) for c in chunks],
            "skipped_llm": True,
            "reason": "input_token_limit_exceeded",
            "estimated_input_tokens": estimated_tokens,
            "input_tokens": 0,
            "output_tokens": 0,
            "latency_s": 0.0,
        }
        write_log(log)
        raise ValueError(
            f"Input exceeds MAX_INPUT_TOKENS_PER_REQUEST "
            f"({estimated_tokens} > {config.MAX_INPUT_TOKENS_PER_REQUEST})."
        )

    t = time.time()
    resp = llm.models.generate_content(
        model=config.MODEL,
        contents=user_prompt,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM,
            max_output_tokens=config.MAX_OUTPUT_TOKENS,
        ),
    )
    usage = resp.usage_metadata
    input_tokens = getattr(usage, "prompt_token_count", 0) or 0
    output_tokens = getattr(usage, "candidates_token_count", 0) or 0

    log = {
        "question": q,
        "sources": [(c["source"], round(c["distance"], 3)) for c in chunks],
        "skipped_llm": False,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "latency_s": round(time.time() - t, 2),
    }
    write_log(log)
    return resp.text or FALLBACK_ANSWER, chunks


if __name__ == "__main__":
    text, chunks = answer(" ".join(sys.argv[1:]))
    print(text)
    print("\nSources:")
    for i, c in enumerate(chunks):
        print(f"[{i+1}] {c['source']} (distance {c['distance']:.3f})")