#!/usr/bin/env bash
# Stop and remove the local system.
set -euo pipefail
cd "$(dirname "$0")/.."
docker compose -f infra/docker-compose.yml down --remove-orphans
