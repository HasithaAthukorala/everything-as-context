# Walkthrough: one change, through all six layers

The task: **add an endpoint to delete a note.** This is what the workflow in `AGENTS.md` asks
an agent to do, and which layer each step uses.

## 1. Sync and check the workspace

```bash
git pull --ff-only
./scripts/doctor.sh
```

Every line should read `ok` or `warn`. A `FAIL` stops the task.

## 2. Ticket first (Process)

No ticket was given, so the agent drafts one with the `create-ticket` skill and asks you to
confirm it:

```markdown
**Title:** Delete a note
**Why:** Members cannot remove a note they created by mistake.
**Scope:** spec, notes-service, api-collections, story tree
**Acceptance criteria:**
- Given a member has a note, when they delete it, then the response is 204 and the note is gone
- Given a member, when they delete another user's note, then the response is 404
**Spec:** blueprint/specs/notes_api.md
```

It becomes `DEMO-2`.

## 3. Spec second (Memory)

On a branch named `feature/DEMO-2-delete-note`, the agent updates `blueprint/specs/notes_api.md`:
a new row for `DELETE /v1/notes/{id}`, a rule about who may delete, and two scenarios. It shows
you the change and opens a pull request for the spec **before** writing code.

If the agent tries another branch name, or tries to commit on `main`, the guard hook blocks it:

```text
guard: Branch 'delete-note' must be named feature/<TICKET-ID>-<short-name>, e.g. feature/DEMO-12-note-search.
```

## 4. Implement (World model)

The agent reads `infra/` to see how requests reach the service, then changes three layers of
`services/notes-service`, following that service's own `AGENTS.md`:

- `app/repository.py`: a `delete` method
- `app/service.py`: the rule (a member may delete only their own notes)
- `app/router.py`: the route, which only unpacks the request and calls the service

Because the endpoint changed, it also adds `api-collections/Delete note.bru`.

## 5. Verify (Hands and Eyes)

```bash
cd services/notes-service && python3 -m pytest     # unit tests
./local-env/up.sh                                   # start the whole system
python3 e2e/run_stories.py                          # every user story
```

The agent adds a story under `member-creates-note` in `e2e/stories.json`, so the new behaviour
is covered by the tree. You open <http://localhost:8080>, find **Member deletes the note** and
press **Run** to see it for yourself.

## 6. Pull request (Guardrails)

The agent reviews its own diff, then opens a pull request titled `DEMO-2: Delete a note`, with
the story results in the description and a `Co-Authored-By:` line on each commit. CI runs the
tests again. A person reviews and merges; the agent never merges its own work.

## What just happened

| Step | Layer |
|---|---|
| Ticket and branch | Process |
| Spec before code | Memory |
| Reading the wiring, updating the API collection | World model |
| Running the system and the stories | Hands |
| Clicking **Run** in the console | Eyes |
| Guard hook, CI, human review | Guardrails |
