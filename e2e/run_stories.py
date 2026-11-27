#!/usr/bin/env python3
"""Run the user-story tree against a running system.

    python3 e2e/run_stories.py                 # every story
    python3 e2e/run_stories.py member-login    # one story and the stories under it

A story runs only if its parent passed; values a parent saves (such as a token) are passed
down. BASE_URL defaults to http://localhost:8080/api. Exits 1 if any story fails.
"""
import json
import os
import sys
import urllib.error
import urllib.request

BASE_URL = os.environ.get("BASE_URL", "http://localhost:8080/api").rstrip("/")
STORIES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "stories.json")


def call(request, context):
    headers = {"Content-Type": "application/json"}
    if request.get("token"):
        headers["Authorization"] = f"Bearer {context.get(request['token'], '')}"
    body = request.get("body")
    http_request = urllib.request.Request(
        BASE_URL + request["path"],
        data=json.dumps(body).encode() if body is not None else None,
        method=request["method"],
        headers=headers,
    )
    try:
        with urllib.request.urlopen(http_request, timeout=10) as response:
            return response.status, response.read().decode()
    except urllib.error.HTTPError as error:
        return error.code, error.read().decode()


def check(expect, status, text):
    """Return None if the response matches, else the reason it does not."""
    if status != expect["status"]:
        return f"expected status {expect['status']}, got {status}"
    if "contains" in expect and expect["contains"] not in text:
        return f"response does not contain '{expect['contains']}'"
    if "body" in expect:
        data = json.loads(text)
        for key, value in expect["body"].items():
            if data.get(key) != value:
                return f"expected {key}={value!r}, got {data.get(key)!r}"
    return None


def run(story, context, depth, results, descend=True):
    try:
        status, text = call(story["request"], context)
        problem = check(story["expect"], status, text)
    except (OSError, ValueError) as error:
        problem, text = f"request failed: {error}", ""
    results.append(problem is None)
    print(f"{'  ' * depth}{'PASS' if problem is None else 'FAIL'}  {story['title']}" + (f"  ({problem})" if problem else ""))
    if problem is not None:
        skipped = count(story.get("children", [])) if descend else 0
        if skipped:
            print(f"{'  ' * (depth + 1)}skipped {skipped} dependent stor{'y' if skipped == 1 else 'ies'}")
        return False
    for name, key in story.get("save", {}).items():
        context[name] = json.loads(text).get(key)
    if descend:
        for child in story.get("children", []):
            run(child, context, depth + 1, results)
    return True


def count(stories):
    return sum(1 + count(s.get("children", [])) for s in stories)


def path_to(stories, story_id, trail=()):
    for story in stories:
        here = trail + (story,)
        if story["id"] == story_id:
            return here
        found = path_to(story.get("children", []), story_id, here)
        if found:
            return found
    return None


def main():
    with open(STORIES) as f:
        stories = json.load(f)
    results, context = [], {}
    if len(sys.argv) > 1:
        trail = path_to(stories, sys.argv[1])
        if not trail:
            sys.exit(f"No story with id '{sys.argv[1]}'")
        for depth, story in enumerate(trail):
            is_target = story is trail[-1]
            if not run(story, context, depth, results, descend=is_target):
                break
    else:
        for story in stories:
            run(story, context, 0, results)
    failed = results.count(False)
    print(f"\n{results.count(True)} passed, {failed} failed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
