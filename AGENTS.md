# Workspace Agent Rules

You are an AI coding agent working in this workspace. This root holds the rules, skills and
guardrails for everything inside it. Each top-level folder stands in for what would be its own
repository in a real setup (see `README.md`).

## The workflow: five steps, in order

1. **Sync and check the workspace.** Pull the latest root (`git pull --ff-only`), then run
   `./scripts/doctor.sh`. If a check fails, stop and help the developer fix it.
2. **Ticket first.** Every change needs a ticket ID (for example `DEMO-12`). If the developer
   did not give one, draft a ticket with `.agents/skills/create-ticket/SKILL.md` and confirm it
   with them.
3. **Spec second.** Find the spec in `blueprint/specs/`. Update it, or create one from
   `blueprint/specs/templates/spec_template.md`. Show the spec to the developer and open its pull
   request **before** writing implementation code.
4. **Implement, using the layers as context.**
   - `blueprint/`: why things are the way they are.
   - `infra/`: what runs, and how it is wired.
   - `api-collections/`: every endpoint, as plain text. Update it when an endpoint changes.
   - `local-env/`: where you run the system to prove your change.
5. **Verify, then open the pull request.** Run the unit tests, start the local environment and
   run the story tests (`.agents/skills/e2e-verify/SKILL.md`). Review your own diff. Then open
   the pull request with the ticket ID in its title.

## Engineering rules

1. **The blueprint is the single source of truth.** Do not make architectural assumptions. If the
   spec and the code disagree, say so and ask which is right.
2. **Clean architecture.** Keep domain logic apart from HTTP and storage code. Storage imports
   stay in the repository layer.
3. **Routers are pass-throughs.** A router unpacks the request and calls a service. No business
   logic in routers.
4. **Branch naming.** `feature/<TICKET-ID>-<short-name>`, for example
   `feature/DEMO-12-note-search`. Never commit or push directly to `main`.
5. **Read-only folders.** Folders listed under `read_only` in `.agents/repo-access.json` may be
   read but not changed. Describe the change you need and ask the developer.
6. **Scratch files** go in `agent-workspace/` (git-ignored), never in the root or a service.
7. **Record authorship.** End every commit message with a `Co-Authored-By:` line naming the
   agent.

These rules are also enforced where they can be: `.agents/hooks/guard.py` blocks direct work on
`main`, badly named branches and edits to read-only folders. Do not work around a block.

## Rules for each part

Each part can add its own rules, and this root points to them:

- notes-service: @services/notes-service/AGENTS.md
- blueprint: @blueprint/AGENTS.md
