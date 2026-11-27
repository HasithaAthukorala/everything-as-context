#!/usr/bin/env bash
# Build and start the whole system, then wait until it answers.
set -euo pipefail
cd "$(dirname "$0")/.."

docker compose -f infra/docker-compose.yml up --build -d

echo "Waiting for http://localhost:8080/api/healthz ..."
for _ in $(seq 1 30); do
  if curl -fsS http://localhost:8080/api/healthz >/dev/null 2>&1; then
    echo "Up. Console: http://localhost:8080"
    exit 0
  fi
  sleep 1
done
echo "The system did not become healthy. Check: docker compose -f infra/docker-compose.yml logs"
exit 1
