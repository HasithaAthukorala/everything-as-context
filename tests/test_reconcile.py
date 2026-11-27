"""The blueprint and the code must agree. Run from the workspace root: python3 -m pytest tests"""
import importlib.util
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location(
    "reconcile_blueprint", os.path.join(ROOT, "scripts", "reconcile_blueprint.py")
)
reconcile = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reconcile)


def test_code_endpoints_are_found():
    assert ("POST", "/v1/notes") in reconcile.code_endpoints()
    assert ("GET", "/healthz") in reconcile.code_endpoints()


def test_spec_endpoints_are_found():
    assert ("POST", "/v1/sessions") in reconcile.spec_endpoints()


def test_blueprint_and_code_agree():
    assert set(reconcile.code_endpoints()) == set(reconcile.spec_endpoints())
