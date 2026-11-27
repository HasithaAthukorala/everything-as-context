# blueprint rules

These add to the root `AGENTS.md`.

- Start every new spec from `specs/templates/spec_template.md`.
- Write acceptance criteria as Given / When / Then, so they can become story tests.
- When a decision is made (a trade-off between real options), add a record under `decisions/`.
  Never rewrite an old decision; add a new one that supersedes it.
- If the code and a spec disagree, do not silently fix either. Report it and ask which is right.
