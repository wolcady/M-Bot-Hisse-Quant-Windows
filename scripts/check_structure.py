"""Check handwritten Python source boundaries."""

import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "src"
errors = []
for path in sorted(SOURCE.rglob("*.py")):
    name = path.relative_to(ROOT).as_posix()
    raw = path.read_bytes()
    if not name.isascii() or not raw.isascii():
        errors.append(f"{name}: non-ASCII source or path")
        continue
    source = raw.decode("ascii")
    count = len(source.splitlines())
    if count > 800:
        errors.append(f"{name}: {count} lines; split or document an approved exception")
    elif count >= 500:
        print(f"REVIEW: {name}: {count} lines")
    try:
        tree = ast.parse(source, filename=name)
    except SyntaxError as exc:
        errors.append(f"{name}: {exc}")
        continue
    if "domain" in path.relative_to(SOURCE).parts[:-1] or path.name == "contracts.py":
        for node in ast.walk(tree):
            modules = []
            if isinstance(node, ast.Import):
                modules = [alias.name for alias in node.names]
            elif isinstance(node, ast.ImportFrom):
                modules = [node.module or ""] + [alias.name for alias in node.names]
            for module in modules:
                if set(module.split(".")) & {"interfaces", "infrastructure", "ui"}:
                    errors.append(f"{name}: forbidden domain dependency {module}")
for error in errors:
    print(error)
print(f"Structure check: {len(errors)} error(s)")
sys.exit(bool(errors))
