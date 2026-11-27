# Notes API

| | |
|---|---|
| **Ticket** | DEMO-1 |
| **Status** | Implemented |
| **Service** | `services/notes-service` |

## 1. Why

A deliberately tiny API so the workspace has something real to run, test and change.

## 2. Behaviour

| Method and path | Request | Response | Errors |
|---|---|---|---|
| `GET /healthz` | none | `200 {"status": "ok"}` | none |
| `POST /v1/sessions` | `{"username", "password"}` | `201 {"token", "username", "role"}` | `401 invalid_credentials` |
| `POST /v1/notes` | Bearer token, `{"text"}` | `201 {"id", "owner", "text", "created_at"}` | `400 invalid_note`, `401 not_authenticated` |
| `GET /v1/notes` | Bearer token | `200 {"notes": [...]}` | `401 not_authenticated` |

Errors have the shape `{"error": "<code>"}`.

## 3. Rules

- There are two demo users: `member` (role `member`) and `admin` (role `admin`).
- A note's text is trimmed. It must be 1 to 500 characters after trimming.
- A member sees only their own notes. An admin sees everyone's notes.
- Notes are listed oldest first.
- Sessions and notes live in memory and are lost on restart (see `decisions/0001`).

## 4. Acceptance criteria

```gherkin
Scenario: Member logs in
  When "member" logs in with the demo password
  Then the response is 201 and contains a token

Scenario: Member creates a note and sees it
  Given "member" is logged in
  When they create a note "Story test note"
  Then the response is 201 and the owner is "member"
  And the note appears in their list

Scenario: An empty note is rejected
  Given "member" is logged in
  When they create a note with only spaces
  Then the response is 400

Scenario: Admin sees everyone's notes
  Given "admin" is logged in
  When they list notes
  Then the response is 200

Scenario: A request without a token is rejected
  When notes are listed with no token
  Then the response is 401
```

These scenarios are the stories in `e2e/stories.json`.

## 5. Out of scope

Real user accounts, password storage, pagination, editing and deleting notes.
