---
name: verify-workspace
description: Check the workspace is healthy before starting any task.
---

# Verify the workspace

Run this at the start of every task, after syncing the root.

1. From the workspace root, run:

   ```bash
   ./scripts/doctor.sh
   ```

2. Read the output. Every line is `ok`, `warn` or `FAIL`.
   - `FAIL`: stop. Tell the developer which check failed and how to fix it.
   - `warn`: carry on, and mention it in your summary (for example, Docker is not running, so
     the local environment cannot start).
3. Do not start the task until there are no `FAIL` lines.
