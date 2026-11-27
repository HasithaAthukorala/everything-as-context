#!/usr/bin/env python3
"""Pre-tool guard hook: the rules an agent must not be able to forget.

Reads one hook event as JSON on stdin (the Claude Code PreToolUse shape:
{"tool_name": ..., "tool_input": {...}, "cwd": ...}) and exits 2 with a reason on
stderr to block the call. Exit 0 allows it.

Blocks:
  * git commit while on a protected branch
  * git push to a protected branch
  * creating a branch not named feature/<TICKET-ID>-<short-name>
  * editing files under a read-only folder (.agents/repo-access.json)
"""
import json
import os
import re
import shlex
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PROTECTED = {"main", "master"}
BRANCH_PATTERN = re.compile(r"^feature/[A-Z][A-Z0-9]*-\d+-[a-z0-9]+(-[a-z0-9]+)*$")
EDIT_TOOLS = {"Edit", "Write", "NotebookEdit"}


def read_only_folders():
    try:
        with open(os.path.join(ROOT, ".agents", "repo-access.json")) as f:
            return json.load(f).get("read_only", [])
    except (OSError, ValueError):
        return []


def current_branch(cwd):
    try:
        out = subprocess.run(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"],
            cwd=cwd, capture_output=True, text=True, timeout=5,
        )
        return out.stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return ""


def git_invocations(command):
    """Yield the argument list after `git` for each git call in a shell command."""
    for part in re.split(r"&&|\|\||;|\|", command):
        try:
            words = shlex.split(part)
        except ValueError:
            continue
        if "git" not in words:
            continue
        args = words[words.index("git") + 1:]
        # skip global options such as `-C <dir>` and `-c <key=value>`
        while args and args[0].startswith("-"):
            args = args[2:] if args[0] in ("-C", "-c") else args[1:]
        if args:
            yield args


def check_bash(command, cwd):
    for args in git_invocations(command):
        verb, rest = args[0], args[1:]
        if verb == "commit" and current_branch(cwd) in PROTECTED:
            return "Commits on a protected branch are not allowed. Create feature/<TICKET-ID>-<short-name> first."
        if verb == "push":
            targets = [a.split(":")[-1] for a in rest if not a.startswith("-")]
            if any(t in PROTECTED for t in targets) or (
                len(targets) <= 1 and current_branch(cwd) in PROTECTED
            ):
                return "Pushing to a protected branch is not allowed. Open a pull request instead."
        new_branch = None
        if verb in ("checkout", "switch"):
            for flag in ("-b", "-B", "-c", "-C"):
                if flag in rest and rest.index(flag) + 1 < len(rest):
                    new_branch = rest[rest.index(flag) + 1]
        if new_branch and not BRANCH_PATTERN.match(new_branch):
            return f"Branch '{new_branch}' must be named feature/<TICKET-ID>-<short-name>, e.g. feature/DEMO-12-note-search."
    return None


def check_edit(file_path):
    if not file_path:
        return None
    rel = os.path.relpath(os.path.abspath(file_path), ROOT)
    for folder in read_only_folders():
        folder = folder.strip("/")
        if rel == folder or rel.startswith(folder + os.sep):
            return f"'{folder}/' is read-only for agents. Describe the change and ask the developer to make it."
    return None


def decide(event):
    tool = event.get("tool_name", "")
    tool_input = event.get("tool_input") or {}
    if tool == "Bash":
        return check_bash(tool_input.get("command", ""), event.get("cwd") or ROOT)
    if tool in EDIT_TOOLS:
        return check_edit(tool_input.get("file_path") or tool_input.get("notebook_path"))
    return None


def main():
    try:
        event = json.load(sys.stdin)
    except ValueError:
        return 0
    reason = decide(event)
    if reason:
        print(f"guard: {reason}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
