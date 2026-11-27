"""Tests for the guard hook. Run from the workspace root: python3 -m pytest tests"""
import importlib.util
import os
import subprocess

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location(
    "guard", os.path.join(ROOT, ".agents", "hooks", "guard.py")
)
guard = importlib.util.module_from_spec(spec)
spec.loader.exec_module(guard)


@pytest.fixture
def repo(tmp_path):
    """A throwaway git repository on main with one commit."""
    def git(*args):
        subprocess.run(["git", *args], cwd=tmp_path, check=True, capture_output=True)
    git("init", "-b", "main")
    git("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "--allow-empty", "-m", "init")
    return tmp_path, git


def bash(command, cwd):
    return guard.decide({"tool_name": "Bash", "tool_input": {"command": command}, "cwd": str(cwd)})


def test_commit_on_main_is_blocked(repo):
    path, _ = repo
    assert "protected branch" in bash("git commit -m 'x'", path)


def test_commit_on_feature_branch_is_allowed(repo):
    path, git = repo
    git("checkout", "-b", "feature/DEMO-1-add-search")
    assert bash("git add . && git commit -m 'x'", path) is None


def test_push_to_main_is_blocked(repo):
    path, git = repo
    git("checkout", "-b", "feature/DEMO-1-add-search")
    assert "protected branch" in bash("git push origin main", path)
    assert "protected branch" in bash("git push origin HEAD:main", path)
    assert bash("git push -u origin feature/DEMO-1-add-search", path) is None


def test_bare_push_from_main_is_blocked(repo):
    path, _ = repo
    assert "protected branch" in bash("git push", path)


@pytest.mark.parametrize("name", ["fix-stuff", "feature/add-search", "feature/demo-1-x", "feature/DEMO-1-Bad_Name"])
def test_badly_named_branch_is_blocked(repo, name):
    path, _ = repo
    assert "must be named" in bash(f"git checkout -b {name}", path)
    assert "must be named" in bash(f"git switch -c {name}", path)


def test_well_named_branch_is_allowed(repo):
    path, _ = repo
    assert bash("git checkout -b feature/DEMO-12-note-search", path) is None


def test_other_commands_are_allowed(repo):
    path, _ = repo
    assert bash("ls && git status && git log --oneline", path) is None


def test_edit_in_read_only_folder_is_blocked():
    blocked = guard.decide({"tool_name": "Edit", "tool_input": {"file_path": os.path.join(ROOT, "vendor", "lib.py")}})
    assert "read-only" in blocked


def test_edit_elsewhere_is_allowed():
    allowed = guard.decide({"tool_name": "Write", "tool_input": {"file_path": os.path.join(ROOT, "blueprint", "specs", "x.md")}})
    assert allowed is None
