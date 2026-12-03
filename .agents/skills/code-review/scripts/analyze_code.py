import ast
import json
import re
import sys

from pathlib import Path


def analyze_code(file_path):
    issues = []

    try:
        source = Path(file_path).read_text(encoding="utf-8")
        tree = ast.parse(source)

    except SyntaxError as error:
        return {
            "status": "syntax_error",
            "issues": [{"line": error.lineno, "severity": "high", "message": error.msg}]
        }

    except (OSError, UnicodeError) as error:
        return {"status": "error", "message": str(error)}

    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            # Check function name
            if not re.fullmatch(r"[a-z_][a-z0-9_]*", node.name):
                issues.append({"line": node.lineno, "severity": "medium", "message": "Function must use snake_case."})

            # Check docstring
            if not ast.get_docstring(node):
                issues.append({"line": node.lineno, "severity": "medium", "message": "Missing docstring."})

            # Check parameter annotations
            parameters = node.args.posonlyargs + node.args.args + node.args.kwonlyargs
            if node.args.vararg:
                parameters.append(node.args.vararg)
            if node.args.kwarg:
                parameters.append(node.args.kwarg)

            for argument in parameters:
                if argument.arg in ("self", "cls"):
                    continue
                if argument.annotation is None:
                    issues.append({"line": node.lineno, "severity": "medium", "message": f"Missing type annotation: {argument.arg}"})

            # Check return annotation
            if node.returns is None:
                issues.append({"line": node.lineno, "severity": "medium", "message": "Missing return annotation."})

        # Check bare except
        if isinstance(node, ast.ExceptHandler) and node.type is None:
            issues.append({"line": node.lineno, "severity": "medium", "message": "Avoid bare except statements."})

    return {"status": "completed", "file": str(file_path), "total_issues": len(issues), "issues": issues}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python analyze_code.py <file.py>")
        sys.exit(1)

    result = analyze_code(sys.argv[1])
    print(json.dumps(result, indent=4, ensure_ascii=False))
    if result["status"] != "completed":
        sys.exit(1)
