# API collections: part of the world model

Every endpoint as a plain text file, in [Bruno](https://www.usebruno.com/) format. Because the
collection lives in git, an agent can read every endpoint directly, and a pull request that
changes an endpoint can change its request in the same diff.

- Open this folder in Bruno and pick the `local` environment, or
- run it from the command line: `npx @usebruno/cli run --env local` (from this folder).

Run `Log in` first: it stores the token the other requests use.

**Rule for agents:** when you add or change an endpoint, add or update its `.bru` file here.
