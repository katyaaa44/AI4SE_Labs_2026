# Repository Guide

## Overview
This repository contains coursework for AI4SE Labs 2026. It combines assignment instructions and reports with Python implementations for prompting, requirements refinement, software design, implementation/RAG experiments, and AI-assisted code review.

## Important locations
- `README.md`: short repository title.
- `Week_03_Prompting/`: prompting tasks, inputs, model answers, evaluators, and results.
- `Week_04_Requirements/Task_1/`: LangGraph-based requirements refinement agent, corpus data, and generated requirements.
- `Week_05_Designing/`: architecture and ADR tasks and results.
- `Week_06_Implementation/`: repository chunking, embeddings, retrieval, and task-solving exercises.
- `Week_08_Dissecting/`: code-dissection assignments and reports.
- `AI4SE_Playground/playground/`: reusable Python playground package.
- `AI4SE_Playground/playground/tests/`: `unittest`-based test suite.
- `skills/`: repository-specific agent skills.

## Languages and tools
- Primary language: Python.
- Main libraries: LangGraph, LangChain OpenAI, Pydantic, python-dotenv, pytest/unittest, and sentence-transformers.
- Supporting formats: Markdown, CSV, JSON, plain text, and `.eml`.
- Python modules use standard-library and package relative imports where applicable.

## Running
- Requirements agent:
  - From `Week_04_Requirements/Task_1/`, install dependencies with `python -m pip install -r requirements.txt`.
  - Add `OPENAI_API_KEY` to a local `.env` file (not committed).
  - Run `python requirements_refinement.py data/corpus`.
  - Output is written to `output/requirements.md`.
- Playground tests:
  - From `AI4SE_Playground/playground/`, run `python -m pytest`.
  - The suite is implemented with `unittest` and can also be run through individual `tests/test_*.py` modules.
- Standalone assignment scripts under `Week_06_Implementation/Assignments/` can be run with `python <script-name>.py` after reading the matching `Task_*.md`.

## Conventions
- Follow the existing structure and keep each weekly task in its existing `Week_*`/`Task_*` directory.
- Python files use `snake_case` names and largely follow PEP 8 formatting.
- Many modules use `from __future__ import annotations`, explicit type hints, and Pydantic models for structured data.
- Add or update focused tests alongside changes to the playground package.
- Do not commit `.env` files, virtual environments, caches, generated caches, or API keys.
- Preserve source references and generated report formats when modifying requirements or RAG/implementation assignments.

## For AI coding agents
- Inspect the relevant `Task_*.md` or `README.md` before changing an assignment.
- Make surgical changes; do not alter unrelated weekly assignments or existing generated reports.
- Use confirmed repository inputs and commands; do not assume a build system or package configuration that is not present.
- For playground changes, run the smallest relevant test module, then `python -m pytest` if the change affects shared behavior.
- Never print or commit API keys or credential-bearing `.env` files.
