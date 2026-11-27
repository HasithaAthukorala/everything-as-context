# <Title>

| | |
|---|---|
| **Ticket** | <TICKET-ID> |
| **Status** | Draft / Approved / Implemented |
| **Owner** | <name> |

## 1. Why

One or two sentences: the problem, and who has it.

## 2. Behaviour

What the system does after this change. For an API, list each endpoint:

| Method and path | Request | Response | Errors |
|---|---|---|---|
| | | | |

## 3. Rules

Business rules and limits, as a short list.

## 4. Acceptance criteria

```gherkin
Scenario: <name>
  Given …
  When …
  Then …
```

Each scenario should map to a story in `e2e/stories.json`.

## 5. Out of scope

What this change does not do.
