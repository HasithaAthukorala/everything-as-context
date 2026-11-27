#!/usr/bin/env python3
"""Blueprint reconciliation: compare what the code does with what the blueprint says.

A memory that is quietly wrong is worse than no memory, because agents trust it. This job
finds drift between the two:

  * endpoints in the code that no spec mentions
  * endpoints in a spec that the code does not have

It reads the routes from each service's app/router.py and the `METHOD /path` entries from
blueprint/specs/*.md. Exits 1 if they differ. Run it in CI and on a schedule; the
`reconcile-blueprint` skill tells an agent how to act on the report.

    python3 scripts/reconcile_blueprint.py
"""
import ast
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
METHODS = {"get", "post", "put", "patch", "delete"}
SPEC_ENDPOINT = re.compile(r"`(GET|POST|PUT|PATCH|DELETE) (/[^`\s]*)`")


def code_endpoints():
    """{(METHOD, path): file} for every @router.<method>("<path>") in the services."""
    found = {}
    for path in glob.glob(os.path.join(ROOT, "services", "*", "app", "router.py")):
        with open(path) as f:
            tree = ast.parse(f.read())
        for node in ast.walk(tree):
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            for decorator in node.decorator_list:
                if (
                    isinstance(decorator, ast.Call)
                    and isinstance(decorator.func, ast.Attribute)
                    and decorator.func.attr in METHODS
                    and decorator.args
                    and isinstance(decorator.args[0], ast.Constant)
                ):
                    key = (decorator.func.attr.upper(), decorator.args[0].value)
                    found[key] = os.path.relpath(path, ROOT)
    return found


def spec_endpoints():
    """{(METHOD, path): file} for every `METHOD /path` written in a spec."""
    found = {}
    for path in glob.glob(os.path.join(ROOT, "blueprint", "specs", "*.md")):
        with open(path) as f:
            for method, route in SPEC_ENDPOINT.findall(f.read()):
                found[(method, route)] = os.path.relpath(path, ROOT)
    return found


def main():
    code, spec = code_endpoints(), spec_endpoints()
    undocumented = sorted(set(code) - set(spec))
    unimplemented = sorted(set(spec) - set(code))

    print(f"Checked {len(code)} endpoint(s) in code against {len(spec)} in the blueprint.")
    for method, route in undocumented:
        print(f"  DRIFT  {method} {route} is in {code[(method, route)]} but in no spec")
    for method, route in unimplemented:
        print(f"  DRIFT  {method} {route} is in {spec[(method, route)]} but not in the code")

    if undocumented or unimplemented:
        print("\nThe blueprint and the code disagree. Decide which is right, then fix the other.")
        return 1
    print("The blueprint and the code agree.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
