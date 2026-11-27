# notes-service rules

These add to the root `AGENTS.md`.

- **Spec:** `blueprint/specs/notes_api.md`. Update it before changing an endpoint.
- **Layers:** `app/router.py` (HTTP only) → `app/service.py` (use cases) → `app/repository.py`
  (storage). `app/domain.py` holds plain data types and errors. `sqlite3` is imported only in
  `repository.py`.
- **Test:** from this folder, `python3 -m pytest`. Tests must pass before a pull request.
- **When an endpoint changes,** also update `api-collections/` and `e2e/stories.json`.
- The users and passwords in `app/service.py` are demo values. Never put real credentials here.
