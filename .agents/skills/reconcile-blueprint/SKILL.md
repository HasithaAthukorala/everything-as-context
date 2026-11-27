---
name: reconcile-blueprint
description: Compare the code with the blueprint, and open pull requests for what has drifted.
---

# Reconcile the blueprint

Run this on a schedule (for example weekly), or when asked. The goal is a blueprint that stays true
to the code, so that agents and people can trust it.

1. Run the automatic check:

   ```bash
   python3 scripts/reconcile_blueprint.py
   ```

   It reports endpoints that are in the code but in no spec, and the reverse.

2. Go deeper than the script can. For each spec in `blueprint/specs/`, read the service code it
   describes and compare:
   - request and response fields
   - error codes
   - the rules in the spec's "Rules" section (limits, who may do what)
   - the acceptance scenarios against `e2e/stories.json`

3. For each difference, decide what it most likely is, and say so:
   - **The blueprint is stale** (the code changed on purpose and the spec was not updated).
   - **The code is wrong** (it does not do what an approved spec says).
   - **Unclear.** Do not guess.

4. Open one pull request per spec, on a branch named `feature/<TICKET-ID>-reconcile-<spec>`:
   - stale blueprint: update the spec to match the code
   - wrong code or unclear: do **not** change either side; list the difference in the pull
     request description and ask a person to decide

5. Never merge these pull requests yourself. A person decides which side is right.
