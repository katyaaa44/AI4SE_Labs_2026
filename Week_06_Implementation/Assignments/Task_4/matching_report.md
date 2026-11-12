# Chunk Matching Report

## Embedding model

The script uses the same `all-MiniLM-L6-v2` model that was used to create the chunk embeddings in Task 3. The task and chunks must use the same model so their vectors have the same dimensions and represent text in the same embedding space.

## Cosine similarity

Cosine similarity measures the angle between two embedding vectors. It focuses on whether the vectors point in a similar semantic direction instead of comparing their raw size. A higher score means that the coding task and source-code chunk are more closely related according to the embedding model.

## Selecting the top n chunks

The script embeds the input task, calculates its cosine similarity with every stored chunk embedding, and adds a score to each chunk. It then sorts all chunks from the highest score to the lowest score and returns the first `n` results. Each result displays the source file path, chunk ID, line range, score, and original content.
