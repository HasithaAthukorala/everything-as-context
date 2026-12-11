# Everything as Context

**A six-layer harness that lets AI coding agents build software safely.**

![Six layers: memory, world model, hands, eyes, guardrails, process](docs/cover.png)

The model is rarely the bottleneck when you build with AI agents. Context is. An agent that
cannot see why a decision was made, how the system is wired, or how to prove its change works
will write plausible code that is wrong.

This repository is a small, runnable example of one answer:

> **Every system of record lives in git, so every system of record is context the agent can read.**

It is a starter you can clone, run in a few minutes, and reshape for your own team. It suits
small teams and startups best: each engineer runs their own agents in parallel, and the shared
blueprint keeps everyone in step.

## The six layers

| Layer | What it gives the agent | Where it lives here |
|---|---|---|
| 🧠 **Memory** | Why things are the way they are. The spec comes before the code. | [`blueprint/`](blueprint/) |
| 🌍 **World model** | What actually exists: wiring and every endpoint, as files. | [`infra/`](infra/), [`api-collections/`](api-collections/) |
| ✋ **Hands** | A disposable place to run the system and prove a change. | [`local-env/`](local-env/) |
| 👁 **Eyes** | The Dev Console: where people test and verify behaviour without reading code. | [`console/`](console/), [`e2e/`](e2e/) |
| 🛡 **Guardrails** | Rules that tooling enforces, not just rules in a file. | [`AGENTS.md`](AGENTS.md), [`.agents/hooks/guard.py`](.agents/hooks/guard.py) |
| 🔁 **Process** | One path for people and agents: ticket → spec → code → review. | [`AGENTS.md`](AGENTS.md), [`.agents/skills/`](.agents/skills/) |

## One root, and everything hangs from it

```text
everything-as-context/        ← the root workspace: rules, skills, guardrails
├── AGENTS.md                 ← global rules and the five-step workflow
├── .agents/
│   ├── hooks/guard.py        ← blocks work on main, bad branch names, read-only edits
│   ├── repo-access.json      ← which folders are read-only for agents
│   └── skills/               ← create-ticket, verify-workspace, e2e-verify, reconcile-blueprint
├── scripts/doctor.sh         ← workspace health check, run before every task
├── scripts/reconcile_blueprint.py ← fails when the blueprint and the code disagree
├── blueprint/                ← Memory
├── infra/                    ← World model: how the system is wired
├── api-collections/          ← World model: every endpoint (Bruno)
├── local-env/                ← Hands: one command starts everything
├── services/notes-service/   ← a tiny example API, with its own rules file
├── console/                  ← Eyes: the Dev Console, run user stories from a web page
└── e2e/                      ← the user-story tree and its command-line runner
```

**In a real setup, each of these folders is its own repository**, cloned inside the root
workspace: the blueprint is one repository, infrastructure another, each service another. They are
folders here so you can clone one thing and run it. The root stays the same either way: it
holds what applies everywhere, each part adds its own `AGENTS.md`, and the root points to them.
Agents sync the root before every task, so a new rule or skill reaches everyone on their next
task.

## Quickstart

With Docker:

```bash
git clone https://github.com/HasithaAthukorala/everything-as-context.git
cd everything-as-context
./scripts/doctor.sh
./local-env/up.sh
```

Without Docker (Python 3.10+):

```bash
pip install -r services/notes-service/requirements.txt
python3 local-env/up_no_docker.py
```

Then:

1. Open the Dev Console at <http://localhost:8080> and press **Run all stories**.
2. Or run the same stories from the command line:

   ```bash
   python3 e2e/run_stories.py
   ```

3. Run the unit tests:

   ```bash
   python3 -m pytest tests
   cd services/notes-service && python3 -m pytest
   ```

## Try it with an agent

Open the repository in your coding agent and give it a small task, for example:

> Add an endpoint to delete a note. Follow the workspace rules.

A well-behaved agent will run the health check, draft a ticket, update
`blueprint/specs/notes_api.md` and show it to you before coding, create a
`feature/DEMO-2-delete-note` branch, change the service, update the Bruno request and the story
tree, run the stories, and only then propose a pull request.
[`docs/walkthrough.md`](docs/walkthrough.md) follows that task step by step.

The rules file is `AGENTS.md`, which most coding agents read. The guard hook is wired up for
Claude Code in `.claude/settings.json`; for another tool, point its pre-tool hook at
`.agents/hooks/guard.py`.

## The Dev Console as a remote control

`e2e/stories.json` lists what users do, grouped by role, as a tree: logging in sits at the
root, and the stories that depend on it branch out below. Each story is one end-to-end test.
The same file drives three things:

![The Dev Console after running all stories](docs/console.jpg)

- the **Dev Console**, where a person runs one story, a branch or the whole tree with a click
- the **command line**, which agents use to prove a change
- the **nightly job** ([`.github/workflows/nightly-e2e.yml`](.github/workflows/nightly-e2e.yml))

## A blueprint that stays true: the reconciliation job

A blueprint only helps agents while it is true. The **reconciliation job** checks the blueprint against
the code, because a memory that is quietly wrong is worse than no memory.

```bash
python3 scripts/reconcile_blueprint.py
```

It fails when an endpoint is in the code but in no spec, or in a spec but not in the code. It
runs in CI and every night. The [`reconcile-blueprint`](.agents/skills/reconcile-blueprint/SKILL.md)
skill has an agent do the deeper comparison and open pull requests for the gaps; a person
decides which side is right.

## Can your system work this way?

Four conditions:

1. **It can be described as code.** Wiring, schema and endpoints live in files.
2. **It can run somewhere disposable.** A laptop, a container stack or a short-lived cloud
   environment. Where a local copy is not possible, use emulators, simulators or mocks.
3. **Behaviour can be checked automatically.** Tests an agent can run to prove a change.
4. **Changes flow through pull requests.** One reviewed path to production.

## Bring your own planning method

Tools such as BMAD, GitHub Spec Kit, OpenSpec and Kiro decide *how agents plan and split the
work*. This harness decides *what agents can see, where they can act, and what keeps them
safe*. They fit together: any of them can replace the simple ticket-and-spec flow in the
Process layer. One rule keeps it healthy: the method's specs and stories go into your blueprint and
your tickets, not beside them.

## Make it yours

- Replace `services/notes-service` with your own service, and write its `AGENTS.md`.
- Move each folder into its own repository when it grows, and clone them inside the root.
- Add your rules to `AGENTS.md`, and enforce the important ones in `guard.py` and CI.
- Connect your ticket tracker and Git host to your agent, and update the `create-ticket` skill.

## Status

This is an example, kept small on purpose. The service uses demo users and in-memory storage.
The approach comes from running a production backend this way; all code here was written for
this repository.

## License

MIT. See [`LICENSE`](LICENSE).
