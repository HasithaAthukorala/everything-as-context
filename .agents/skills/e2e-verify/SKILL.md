---
name: e2e-verify
description: Prove a change works by running the user-story tests against the local environment.
---

# End-to-end verify

Use this after unit tests pass and before opening a pull request.

1. Start the local environment:

   ```bash
   ./local-env/up.sh
   ```

2. Run the whole story tree, or one branch of it:

   ```bash
   python3 e2e/run_stories.py                 # every story
   python3 e2e/run_stories.py member-login    # one story and the stories under it
   ```

3. If you added or changed an endpoint:
   - add or update its request in `api-collections/`
   - add or update the user story in `e2e/stories.json`

4. Report the result in the pull request: which stories ran, and the pass/fail line for each.
   If a story fails, fix the cause. Never edit a story to make it pass unless the spec changed.

5. Stop the environment when you are done:

   ```bash
   ./local-env/down.sh
   ```

People can run the same stories by hand in the console at http://localhost:8080.
