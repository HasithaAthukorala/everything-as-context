# Blueprint: the memory layer

Agents have no memory between sessions. This folder is their long-term memory, and the team's.
In a real setup it is its own repository.

It is called the blueprint because it exists before anything is built, and because every
change to it is reviewed. It is not an informal wiki that anyone edits and nobody trusts.

- `specs/`: what the system does. One file per API, feature or algorithm.
- `specs/templates/`: the template every new spec starts from.
- `decisions/`: why we chose what we chose. One short record per decision.

**The rule:** the spec is written or updated, reviewed, and has its own pull request *before*
the code. That keeps the blueprint current because it is on the critical path.

## Keeping it true: the reconciliation job

Spec-first keeps new work documented, but code still drifts: a quick fix skips the spec, or an
endpoint gains a field nobody wrote down. A memory that is quietly wrong is worse than no
memory, because agents trust it. So the blueprint needs a reconciliation job:

- `scripts/reconcile_blueprint.py` compares the endpoints in the code with the endpoints in the
  specs and fails if they differ. It runs in CI on every pull request and every night.
- The `reconcile-blueprint` skill (`.agents/skills/reconcile-blueprint/`) has an agent do the deeper
  comparison on a schedule (fields, rules, scenarios) and open pull requests for the gaps. A
  person decides which side is right.
