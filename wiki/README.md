# Wiki: the memory layer

Agents have no memory between sessions. This folder is their long-term memory, and the team's.
In a real setup it is its own repository.

- `specs/`: what the system does. One file per API, feature or algorithm.
- `specs/templates/`: the template every new spec starts from.
- `decisions/`: why we chose what we chose. One short record per decision.

**The rule:** the spec is written or updated, reviewed, and has its own pull request *before*
the code. That keeps the wiki current because it is on the critical path.
