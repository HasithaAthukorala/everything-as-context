# Infra: part of the world model

How the system is wired, as code. An agent that needs to know which port a service listens on,
or what sits in front of it, reads this folder instead of guessing.

- `docker-compose.yml`: the services and how they connect.
- `nginx.conf`: the single entry point. `/` serves the console, `/api/` goes to notes-service.

In a real setup this is its own repository and holds Terraform, Helm charts or Kubernetes
manifests for each environment. The idea is the same at any size: if it is not in a file, the
agent cannot see it.
