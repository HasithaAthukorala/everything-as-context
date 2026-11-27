# 0001: Keep notes in an in-memory SQLite database

**Status:** Accepted

## Context

The example service exists to show the workspace, not to be a product. Anyone should be able to
run it in a minute.

## Options

1. In-memory SQLite: nothing to install, data lost on restart.
2. A SQLite file: survives restarts, needs a volume.
3. Postgres in the local environment: realistic, slower to start, more to explain.

## Decision

Option 1. Set `NOTES_DB` to a file path to get option 2 without a code change.

## Consequences

- Story tests always start from an empty database, so they are repeatable.
- The storage code stays behind `app/repository.py`, so moving to Postgres later touches one file.

## Revisit when

The demo needs to show schema migrations as their own layer.
