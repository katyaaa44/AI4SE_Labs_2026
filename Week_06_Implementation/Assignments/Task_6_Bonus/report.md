# Task 6 Bonus – Repository-aware Code Generation Pipeline

## Introduction

In previous tasks I used embeddings and cosine similarity to find relevant chunks from repository. This worked quite good, but there are better possible solution for code generation.

For bigger repository I would use more information.

## Is embedding matching the best strategy?

Embedding matching is useful because it can find code which is similar to the task description.

But for source code it is not always enough.

For example, if task is about one method, the most important code can be:
- the class where method is located
- methods which are called from this method
- parent classes
- used data models
- tests for this method

These files are not always semantically similar to task text, so embedding search can miss them. Because of this, I would use embeddings with some other ways of finding code.

## Better pipeline

The better pipeline would be:

1. Read the coding task.
2. Find the target file, class and method if this information is available.
3. Add code around the target method to context.
4. Find related classes, imports and methods which are used there.
5. Search repository with embeddings for other relevant code.
6. Search tests connected with the target class or method.
7. Combine all found code into one context.
8. Send task and context to LLM.
9. Generate the implementation.
10. Write generated code into target file.
11. Run unit tests.
12. If tests fail, send error messages and important code back to LLM and try to fix implementation.

This pipeline give more important information.

## Number of chunks

Fixed top 5 chunks is not always the best choice. I would choose amount of context depending on the task and repository. It is also important to not send too much code, because too much unrelated context can confuse the model.

## Better chunking

Splitting code every 50 lines is simple, but it can split one function or class into two different chunks.

For source code I think better option is splitting by code structure.

For example:
- one function can be one chunk
- one class can be one or more chunks
- imports can be stored together
- file name and class name can be stored as metadata.

Python AST can be used for this because it can find functions and classes in Python files.
But I would still keep small overlap when it is needed.

## Final proposed pipeline

The final pipeline would use combination of:

- structural code search
- target file and method context
- imports and dependencies
- tests
- embedding similarity
- LLM code generation
- automatic unit tests
- one more repair step if tests fail
