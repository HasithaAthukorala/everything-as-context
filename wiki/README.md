# Wiki: the memory layer

Agents have no memory between sessions. This folder is their long-term memory, and the team's.
In a real setup it is its own repository.

- `specs/`: what the system does. One file per API, feature or algorithm.
- `specs/templates/`: the template every new spec starts from.
- `decisions/`: why we chose what we chose. One short record per decision.

**The rule:** the spec is written or updated, reviewed, and has its own pull request *before*
the code. That keeps the wiki current because it is on the critical path.

## Keeping it true: the reconciliation job

Spec-first keeps new work documented, but code still drifts: a quick fix skips the spec, or an
endpoint gains a field nobody wrote down. A memory that is quietly wrong is worse than no
memory, because agents trust it. So the wiki needs a reconciliation job:

- `scripts/reconcile_wiki.py` compares the endpoints in the code with the endpoints in the
  specs and fails if they differ. It runs in CI on every pull request and every night.
- The `reconcile-wiki` skill (`.agents/skills/reconcile-wiki/`) has an agent do the deeper
  comparison on a schedule (fields, rules, scenarios) and open pull requests for the gaps. A
  person decides which side is right.
