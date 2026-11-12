import json
from pathlib import Path


CHUNK_SIZE = 50
OVERLAP = 10
STEP = CHUNK_SIZE - OVERLAP

TASK_DIRECTORY = Path(__file__).resolve().parent
PROJECT_ROOT = TASK_DIRECTORY.parents[2]
REPOSITORY_DIRECTORY = PROJECT_ROOT / "AI4SE_Playground"
OUTPUT_FILE = TASK_DIRECTORY / "repository_chunks.json"

SKIPPED_DIRECTORIES = {
    ".git",
    ".venv",
    "venv",
    "env",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    "dist",
}


def should_skip(file_path: Path) -> bool:
    relative_parts = file_path.relative_to(REPOSITORY_DIRECTORY).parts
    return any(part in SKIPPED_DIRECTORIES for part in relative_parts)


def create_chunks() -> list[dict[str, object]]:
    chunks: list[dict[str, object]] = []
    chunk_id = 0

    for file_path in sorted(REPOSITORY_DIRECTORY.rglob("*.py")):
        if should_skip(file_path):
            continue

        lines = file_path.read_text(encoding="utf-8").splitlines()
        source_path = file_path.relative_to(REPOSITORY_DIRECTORY).as_posix()

        for start_index in range(0, len(lines), STEP):
            chunk_lines = lines[start_index : start_index + CHUNK_SIZE]
            if not chunk_lines:
                continue

            chunk_id += 1
            chunks.append(
                {
                    "source_file": source_path,
                    "chunk_id": chunk_id,
                    "start_line": start_index + 1,
                    "end_line": start_index + len(chunk_lines),
                    "content": "\n".join(chunk_lines),
                }
            )

            if start_index + CHUNK_SIZE >= len(lines):
                break

    return chunks


def main() -> None:
    chunks = create_chunks()
    OUTPUT_FILE.write_text(
        json.dumps(chunks, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"Saved {len(chunks)} chunks to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
