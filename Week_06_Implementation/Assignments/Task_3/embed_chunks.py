import json
from pathlib import Path

from sentence_transformers import SentenceTransformer


MODEL_NAME = "all-MiniLM-L6-v2"
TASK_DIRECTORY = Path(__file__).resolve().parent
INPUT_FILE = TASK_DIRECTORY.parent / "Task_2" / "repository_chunks.json"
OUTPUT_FILE = TASK_DIRECTORY / "chunk_embeddings.json"


def main() -> None:
    # Load chunks, embed their content, and save the combined records
    chunks = json.loads(INPUT_FILE.read_text(encoding="utf-8"))
    chunk_contents = [chunk["content"] for chunk in chunks]

    model = SentenceTransformer(MODEL_NAME)
    embeddings = model.encode(chunk_contents, show_progress_bar=True)

    chunks_with_embeddings = []
    for chunk, embedding in zip(chunks, embeddings, strict=True):
        chunk_with_embedding = dict(chunk)
        chunk_with_embedding["embedding"] = embedding.tolist()
        chunks_with_embeddings.append(chunk_with_embedding)

    OUTPUT_FILE.write_text(
        json.dumps(chunks_with_embeddings, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"Saved {len(chunks_with_embeddings)} embedded chunks to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
