# Chunk Embedding Report

## Embedding model

The script uses the local `sentence-transformers` model `all-MiniLM-L6-v2`. The model converts text into 384-number vectors that represent its semantic meaning. This model was chosen because it is small, fast, and widely used RAG projects. It runs locally after its first download.

## Embedded data

Only the `content` field of each chunk is passed to the embedding model. This field contains the Python source code whose meaning will later be compared with a user's query. The metadata is not included in the text sent to the model.

Each output record stores:

- source file path
- chunk ID
- start line
- end line
- original chunk content
- embedding vector

Keeping the metadata and source content next to the vector makes it possible to identify and display the original code after a relevant vector is found.

## Storage format

The results are stored in JSON because JSON is simple, human-readable, and supported by Python's standard library. It also preserves the chunk records and numeric embedding arrays in one file.
