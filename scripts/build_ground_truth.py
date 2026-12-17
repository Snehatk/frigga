#!/usr/bin/env python3
"""Build static AST symbol index and import graph for the target repository."""

from __future__ import annotations

import argparse
import ast
import subprocess
import sys
from collections import defaultdict
from pathlib import Path


def project_root() -> Path:
    return Path(__file__).resolve().parent.parent


def run_git(repo: Path, args: list[str]) -> str:
    try:
        res = subprocess.run(
            ["git", "-C", str(repo), *args],
            capture_output=True,
            text=True,
            check=True,
        )
        return res.stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return "UNKNOWN"


def extract_symbols(py_file: Path, rel_path: str) -> list[dict]:
    source = py_file.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=rel_path)
    entries: list[dict] = []

    for node in tree.body:
        if isinstance(node, ast.ClassDef):
            bases = [ast.unparse(b) for b in node.bases] if node.bases else []
            entries.append(
                {
                    "kind": "class",
                    "name": node.name,
                    "qualname": node.name,
                    "bases": ", ".join(bases) if bases else "-",
                    "line": node.lineno,
                    "end_line": getattr(node, "end_lineno", node.lineno),
                }
            )
            for child in node.body:
                if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    args = [a.arg for a in child.args.args]
                    entries.append(
                        {
                            "kind": "method",
                            "name": child.name,
                            "qualname": f"{node.name}.{child.name}",
                            "bases": f"({', '.join(args)})",
                            "line": child.lineno,
                            "end_line": getattr(child, "end_lineno", child.lineno),
                        }
                    )
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            args = [a.arg for a in node.args.args]
            entries.append(
                {
                    "kind": "function",
                    "name": node.name,
                    "qualname": node.name,
                    "bases": f"({', '.join(args)})",
                    "line": node.lineno,
                    "end_line": getattr(node, "end_lineno", node.lineno),
                }
            )
    return entries


def extract_imports(py_file: Path, module_name: str, internal_modules: set[str]) -> tuple[list[str], list[str]]:
    source = py_file.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(py_file))
    internal: set[str] = set()
    external: set[str] = set()

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                top = alias.name.split(".")[0]
                if top == "requests" and len(alias.name.split(".")) > 1:
                    sub = alias.name.split(".")[1]
                    if sub in internal_modules:
                        internal.add(sub)
                    else:
                        internal.add(alias.name)
                elif top == "requests":
                    internal.add("__init__")
                else:
                    external.add(top)
        elif isinstance(node, ast.ImportFrom):
            if node.level > 0:
                if node.module:
                    target = node.module.split(".")[0]
                    internal.add(target)
                else:
                    for alias in node.names:
                        if alias.name in internal_modules:
                            internal.add(alias.name)
                        else:
                            internal.add(f".{alias.name}")
            elif node.module:
                top = node.module.split(".")[0]
                if top == "requests":
                    parts = node.module.split(".")
                    if len(parts) > 1 and parts[1] in internal_modules:
                        internal.add(parts[1])
                    else:
                        internal.add(node.module)
                else:
                    external.add(top)

    internal.discard(module_name)
    return sorted(internal), sorted(external)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate ground-truth symbol_index.md and import_graph.md using Python AST."
    )
    parser.add_argument(
        "--repo",
        default="target-repo/requests",
        help="Path to the local clone of psf/requests (default: target-repo/requests).",
    )
    args = parser.parse_args()

    root = project_root()
    repo = Path(args.repo)
    if not repo.is_absolute():
        repo = root / repo

    pkg_dir = repo / "src" / "requests"
    if not pkg_dir.is_dir():
        print(f"ERROR: Could not find src/requests directory at {pkg_dir}", file=sys.stderr)
        return 1

    sha = run_git(repo, ["rev-parse", "HEAD"])
    short_sha = run_git(repo, ["rev-parse", "--short", "HEAD"])
    tag = run_git(repo, ["describe", "--tags", "--always"])

    py_files = sorted(pkg_dir.glob("*.py"))
    internal_modules = {p.stem for p in py_files}

    # Build symbol_index.md
    sym_lines: list[str] = [
        "# Ground Truth: Symbol Index",
        "",
        f"- **Repository:** `psf/requests` (`{repo.relative_to(root).as_posix() if repo.is_relative_to(root) else repo}`)",
        f"- **Commit SHA:** `{sha}` (`{short_sha}`)",
        f"- **Nearest Tag:** `{tag}`",
        "",
        "Generated mechanically with Python's `ast` module (`scripts/build_ground_truth.py`).",
        "",
    ]

    for py_file in py_files:
        rel = py_file.relative_to(repo).as_posix()
        entries = extract_symbols(py_file, rel)
        sym_lines.append(f"## `{rel}`")
        sym_lines.append("")
        if not entries:
            sym_lines.append("_No top-level classes or functions defined._")
            sym_lines.append("")
            continue
        sym_lines.append("| Kind | Symbol | Signature / Bases | Line Range |")
        sym_lines.append("| --- | --- | --- | --- |")
        for e in entries:
            sym_lines.append(
                f"| {e['kind']} | `{e['qualname']}` | `{e['bases']}` | `{rel}:{e['line']}-{e['end_line']}` |"
            )
        sym_lines.append("")

    gt_dir = root / "ground-truth"
    gt_dir.mkdir(parents=True, exist_ok=True)
    (gt_dir / "symbol_index.md").write_text("\n".join(sym_lines), encoding="utf-8")

    # Build import_graph.md
    reverse_map: dict[str, set[str]] = defaultdict(set)
    imp_lines: list[str] = [
        "# Ground Truth: Import Graph",
        "",
        f"- **Repository:** `psf/requests`",
        f"- **Commit SHA:** `{sha}` (`{short_sha}`)",
        f"- **Nearest Tag:** `{tag}`",
        "",
        "Generated mechanically with Python's `ast` module (`scripts/build_ground_truth.py`).",
        "",
        "## Module Imports",
        "",
        "| Module (`src/requests/`) | Internal Imports | External / Stdlib Imports |",
        "| --- | --- | --- |",
    ]

    for py_file in py_files:
        mod = py_file.stem
        internal, external = extract_imports(py_file, mod, internal_modules)
        for target in internal:
            reverse_map[target].add(mod)
        int_str = ", ".join(f"`{m}`" for m in internal) if internal else "-"
        ext_str = ", ".join(f"`{m}`" for m in external) if external else "-"
        imp_lines.append(f"| `{mod}.py` | {int_str} | {ext_str} |")

    imp_lines.extend(
        [
            "",
            "## Reverse Dependencies (Who Imports This Module)",
            "",
            "| Target Module | Imported By (`src/requests/`) |",
            "| --- | --- |",
        ]
    )

    for py_file in py_files:
        mod = py_file.stem
        importers = sorted(reverse_map.get(mod, set()))
        imp_str = ", ".join(f"`{m}.py`" for m in importers) if importers else "-"
        imp_lines.append(f"| `{mod}.py` | {imp_str} |")

    imp_lines.append("")
    (gt_dir / "import_graph.md").write_text("\n".join(imp_lines), encoding="utf-8")

    print(f"Ground truth generated successfully against commit {sha} (tag: {tag}).")
    print(f"Wrote: {gt_dir / 'symbol_index.md'}")
    print(f"Wrote: {gt_dir / 'import_graph.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
