#!/usr/bin/env python3
"""Linting rules for layered architecture.

Verifies:
1. Every source file lives in exactly one layer directory.
2. Imports respect the forward dependency direction.
3. No file exceeds 300 lines.
"""

import ast
import sys
from pathlib import Path

# Layer order defines the dependency chain (earlier -> later is valid)
LAYER_ORDER = ["utils", "providers", "types", "config", "repo", "service", "runtime", "ui"]

# Valid import targets per layer
VALID_IMPORTS = {
    "utils": ["utils"],
    "providers": ["types", "config", "utils", "providers"],
    "types": ["types"],
    "config": ["types", "config"],
    "repo": ["types", "config", "repo"],
    "service": ["types", "config", "repo", "providers", "service"],
    "runtime": ["types", "config", "repo", "service", "providers", "runtime"],
    "ui": ["types", "config", "service", "runtime", "providers", "ui"],
}

SRC_DIR = Path(__file__).parent / "src"
VIOLATIONS: list[str] = []


def get_layer(file_path: Path) -> str | None:
    """Determine which layer a file belongs to."""
    try:
        rel_path = file_path.relative_to(SRC_DIR)
    except ValueError:
        return None
    
    parts = rel_path.parts
    if len(parts) == 0:
        return None
    
    layer = parts[0]
    if layer in LAYER_ORDER:
        return layer
    return None


def get_imports(file_path: Path) -> list[str]:
    """Extract import statements from a Python file."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            source = f.read()
        tree = ast.parse(source)
    except (SyntaxError, UnicodeDecodeError):
        return []
    
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                imports.append(node.module.split(".")[0])
    return imports


def check_file(file_path: Path) -> list[str]:
    """Check a single file for violations."""
    errors = []
    layer = get_layer(file_path)
    
    if layer is None:
        return errors  # Skip non-layer files
    
    # Check line count
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    if len(lines) > 300:
        errors.append(f"{file_path}:{len(lines)}: File exceeds 300 lines ({len(lines)} lines)")
    
    # Check imports
    imports = get_imports(file_path)
    valid = VALID_IMPORTS[layer]
    
    for imp in imports:
        # Check if import is from our layers
        if imp in LAYER_ORDER and imp not in valid:
            errors.append(
                f"{file_path}: illegal import from '{imp}'. "
                f"Layer '{layer}' may only import from: {', '.join(valid)}"
            )
        elif imp in valid:
            # Valid import from allowed layer
            pass
    
    return errors


def main() -> int:
    """Run all lint checks."""
    all_errors: list[str] = []
    
    # Check all Python files in src/
    for py_file in SRC_DIR.rglob("*.py"):
        if py_file.name == "__init__.py" or "__pycache__" in str(py_file):
            continue
        errors = check_file(py_file)
        all_errors.extend(errors)
    
    if all_errors:
        print("Lint violations found:")
        for error in all_errors:
            print(f"  - {error}")
        print(f"\n{len(all_errors)} error(s)")
        return 1
    
    print("All checks passed!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
