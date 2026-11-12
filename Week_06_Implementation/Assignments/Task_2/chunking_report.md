# Repository Chunking Report

## Chunk size

The script uses **50 lines per chunk**. This is large enough to keep related code, such as a function or a small class, together in many cases, at the same time, it is small enough for a simple RAG system to retrieve only the relevant part of a source file instead of sending the whole file to a language model.

## Overlap

Neighbouring chunks overlap by **10 lines**. Code near a chunk boundary may depend on the lines directly before or after it. The overlap preserves some of this context, so a function signature, comment, condition, or related statement is less likely to be separated from the code that explains it.

## JSON output

Each JSON object stores the source file path, chunk ID, start line, end line, and content. This structure can later be easily used.

## Skipped files and folders

Only files ending in `.py` are processed. The empty `playground/tests/__init__.py` file is found by the script, but it produces no chunk because it contains no source lines. The script also skips common metadata, virtual-environment, cache, build, and dependency folders.
