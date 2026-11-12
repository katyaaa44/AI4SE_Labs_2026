import ast
import json
import os
import sys
import textwrap
from pathlib import Path

from openai import OpenAI


TASK_DIRECTORY = Path(__file__).resolve().parent
ASSIGNMENTS_DIRECTORY = TASK_DIRECTORY.parent
PROJECT_ROOT = TASK_DIRECTORY.parents[2]
REPOSITORY_DIRECTORY = PROJECT_ROOT / "AI4SE_Playground"
TASKS_FILE = ASSIGNMENTS_DIRECTORY / "missing_code.json"

# Make the Task 4 retrieval module importable and reuse its existing RAG code.
sys.path.insert(0, str(ASSIGNMENTS_DIRECTORY))
from Task_4.retrieve_chunks import retrieve_chunks 


ALLOWED_MODELS = {
    "gpt-6-luna",
    "gpt-5.6-luna",
    "gpt-5.4-nano",
    "gpt-5-nano",
    "gpt-5-mini",
    "gpt-4.1-nano",
    "gpt-4o-mini",
}
DEFAULT_MODEL = "gpt-5.6-luna"
NUMBER_OF_CHUNKS = 5


def format_chunks(chunks: list[dict[str, object]]) -> str:
    # Format retrieved chunks for inclusion in an LLM prompt
    formatted = []
    for rank, chunk in enumerate(chunks, start=1):
        formatted.append(
            f"Chunk {rank}\n"
            f"File: {chunk['source_file']}\n"
            f"Chunk ID: {chunk['chunk_id']}\n"
            f"Lines: {chunk['start_line']}-{chunk['end_line']}\n"
            f"Similarity: {chunk['similarity']:.4f}\n"
            f"Content:\n{chunk['content']}"
        )
    return "\n\n".join(formatted)


def create_prompt(task: dict[str, str], chunks: list[dict[str, object]]) -> str:
    return f"""Implement one missing Python method using the repository context below.

Task description:
{task['docstring'].strip()}

Target file: {task['file']}
Target class: {task['class']}
Target method: {task['method']}

Relevant repository chunks:
{format_chunks(chunks)}

Return only the method body statements. Do not return Markdown fences, a def line,
the method signature, a class definition, or an explanation. Match the existing
project style and use only names available in the target file or standard Python.
"""


def request_implementation(client: OpenAI, model: str, prompt: str) -> str:
    # Request only a missing method body from the LLM
    response = client.responses.create(
        model=model,
        instructions=(
            "You implement only missing Python method bodies. "
            "Follow the output restrictions in the user prompt exactly."
        ),
        input=prompt,
    )
    implementation = response.output_text.strip()
    if not implementation:
        raise ValueError("the LLM returned an empty implementation")
    if implementation.startswith("```") or implementation.endswith("```"):
        raise ValueError("the LLM returned Markdown instead of only source code")
    return textwrap.dedent(implementation)


def find_placeholder(
    source: str, class_name: str, method_name: str
) -> tuple[ast.FunctionDef | ast.AsyncFunctionDef, ast.Pass]:
    # Find the exact pass placeholder for a method inside a named class
    tree = ast.parse(source)
    classes = [
        node
        for node in tree.body
        if isinstance(node, ast.ClassDef) and node.name == class_name
    ]
    if len(classes) != 1:
        raise ValueError(f"expected one class named {class_name!r}")

    methods = [
        node
        for node in classes[0].body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        and node.name == method_name
    ]
    if len(methods) != 1:
        raise ValueError(
            f"expected one method named {method_name!r} in class {class_name!r}"
        )

    method = methods[0]
    passes = [statement for statement in method.body if isinstance(statement, ast.Pass)]
    non_docstring_statements = [
        statement
        for statement in method.body
        if not (
            isinstance(statement, ast.Expr)
            and isinstance(statement.value, ast.Constant)
            and isinstance(statement.value.value, str)
        )
    ]
    if len(passes) != 1 or non_docstring_statements != passes:
        raise ValueError(
            f"{class_name}.{method_name} is not an untouched pass placeholder"
        )
    return method, passes[0]


def validate_implementation(implementation: str) -> None:
    wrapped = "def _generated_method():\n" + textwrap.indent(implementation, "    ")
    tree = ast.parse(wrapped)
    body = tree.body[0].body
    if any(isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) for node in body):
        raise ValueError("the LLM returned a definition instead of method body statements")


def replace_method_body(
    file_path: Path, class_name: str, method_name: str, implementation: str
) -> None:
    # Replace only a method's pass placeholder and preserve all other source
    source = file_path.read_text(encoding="utf-8")
    method, placeholder = find_placeholder(source, class_name, method_name)
    validate_implementation(implementation)

    newline = "\r\n" if "\r\n" in source else "\n"
    indentation = " " * (method.col_offset + 4)
    replacement = "".join(
        f"{indentation}{line}{newline}" if line else newline
        for line in implementation.splitlines()
    )

    lines = source.splitlines(keepends=True)
    lines[placeholder.lineno - 1 : placeholder.end_lineno] = [replacement]
    updated_source = "".join(lines)

    # Do not save an LLM response that makes the target file invalid Python.
    ast.parse(updated_source)
    file_path.write_text(updated_source, encoding="utf-8", newline="")


def main() -> None:
    # Retrieve context, ask the LLM, and update each missing method
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise SystemExit("Set the OPENAI_API_KEY environment variable before running.")

    model = os.environ.get("OPENAI_MODEL", DEFAULT_MODEL)
    if model not in ALLOWED_MODELS:
        allowed = ", ".join(sorted(ALLOWED_MODELS))
        raise SystemExit(f"OPENAI_MODEL must be one of: {allowed}")

    tasks = json.loads(TASKS_FILE.read_text(encoding="utf-8"))
    client = OpenAI(api_key=api_key)

    for number, task in enumerate(tasks, start=1):
        target = f"{task['class']}.{task['method']}"
        print(f"Processing task {number}/{len(tasks)}: {target}")
        try:
            description = task["docstring"].strip()
            chunks = retrieve_chunks(description, NUMBER_OF_CHUNKS)
            prompt = create_prompt(task, chunks)
            implementation = request_implementation(client, model, prompt)

            target_file = (REPOSITORY_DIRECTORY / task["file"]).resolve()
            if REPOSITORY_DIRECTORY.resolve() not in target_file.parents:
                raise ValueError("target file is outside the cloned repository")

            replace_method_body(
                target_file,
                task["class"],
                task["method"],
                implementation,
            )
            print(f"Updated {task['file']} ({target})")
        except Exception as error:
            print(f"Could not complete {target}: {error}")


if __name__ == "__main__":
    main()
