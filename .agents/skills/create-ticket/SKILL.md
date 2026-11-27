---
name: create-ticket
description: Draft a ticket for a change when the developer has not given a ticket ID.
---

# Create a ticket

Use this before any spec or code when there is no ticket yet.

1. Ask the developer for anything you cannot work out: who needs the change, and why.
2. Draft the ticket in this shape and show it to the developer:

   ```markdown
   **Title:** <verb> <thing>, under 70 characters
   **Why:** one or two sentences on the problem and who has it
   **Scope:** what will change (spec, service, infra, api-collections, console)
   **Out of scope:** what will not change
   **Acceptance criteria:**
   - Given … when … then …
   **Spec:** blueprint/specs/<file>.md (existing or to be created)
   ```

3. Once the developer confirms, create the ticket in your tracker (through its MCP server or
   CLI if one is connected; otherwise ask the developer to create it) and note the ID.
4. Use the ID in the branch name (`feature/<TICKET-ID>-<short-name>`) and the pull-request title.

In this demo there is no tracker connected: save the confirmed ticket as
`agent-workspace/tickets/<TICKET-ID>.md` and use an ID such as `DEMO-1`.
