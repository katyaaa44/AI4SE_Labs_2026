import argparse
import json
from pathlib import Path

import numpy as np
from sentence_transformers import SentenceTransformer


MODEL_NAME = "all-MiniLM-L6-v2"
TASK_DIRECTORY = Path(__file__).resolve().parent
EMBEDDINGS_FILE = TASK_DIRECTORY.parent / "Task_3" / "chunk_embeddings.json"


def cosine_similarity(vector_a: np.ndarray, vector_b: np.ndarray) -> float:
    return float(np.dot(vector_a, vector_b) / (np.linalg.norm(vector_a) * np.linalg.norm(vector_b)))


def retrieve_chunks(task: str, n: int) -> list[dict[str, object]]:
    # Return the top n chunks for the supplied coding task
    chunks = json.loads(EMBEDDINGS_FILE.read_text(encoding="utf-8"))

    model = SentenceTransformer(MODEL_NAME)
    task_embedding = model.encode(task)

    scored_chunks = []
    for chunk in chunks:
        chunk_embedding = np.array(chunk["embedding"])
        scored_chunk = dict(chunk)
        scored_chunk["similarity"] = cosine_similarity(task_embedding, chunk_embedding)
        scored_chunks.append(scored_chunk)

    scored_chunks.sort(key=lambda chunk: chunk["similarity"], reverse=True)
    return scored_chunks[:n]


def print_chunks(chunks: list[dict[str, object]]) -> None:
    for rank, chunk in enumerate(chunks, start=1):
        print(f"\n--- Result {rank} ---")
        print(f"File: {chunk['source_file']}")
        print(f"Chunk ID: {chunk['chunk_id']}")
        print(f"Lines: {chunk['start_line']}-{chunk['end_line']}")
        print(f"Similarity: {chunk['similarity']:.4f}")
        print("Content:")
        print(chunk["content"])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", help="Coding task text, enclosed in quotes")
    parser.add_argument("n", type=int, help="Number of chunks to return")
    args = parser.parse_args()

    if args.n < 1:
        parser.error("n must be at least 1")

    results = retrieve_chunks(args.task, args.n)
    print_chunks(results)


if __name__ == "__main__":
    main()
