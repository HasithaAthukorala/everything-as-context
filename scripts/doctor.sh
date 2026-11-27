#!/usr/bin/env bash
# Workspace health check. Run before every task: ./scripts/doctor.sh
set -u
cd "$(dirname "$0")/.."

fails=0
ok()   { echo "  ok    $1"; }
warn() { echo "  warn  $1"; }
fail() { echo "  FAIL  $1"; fails=$((fails + 1)); }

echo "Rules and guardrails"
for f in AGENTS.md .agents/hooks/guard.py .agents/repo-access.json .claude/settings.json; do
  [ -f "$f" ] && ok "$f" || fail "$f is missing"
done
for s in create-ticket verify-workspace e2e-verify reconcile-blueprint; do
  [ -f ".agents/skills/$s/SKILL.md" ] && ok "skill: $s" || fail "skill $s is missing"
done

echo "Layers"
for d in blueprint/specs infra api-collections local-env services/notes-service console e2e; do
  [ -d "$d" ] && ok "$d/" || fail "$d/ is missing"
done

echo "Tools"
command -v git >/dev/null && ok "git" || fail "git is not installed"
command -v python3 >/dev/null && ok "python3" || fail "python3 is not installed"
if command -v docker >/dev/null; then
  docker info >/dev/null 2>&1 && ok "docker is running" || warn "docker is installed but not running (local-env cannot start)"
else
  warn "docker is not installed (local-env cannot start)"
fi

echo
if [ "$fails" -eq 0 ]; then
  echo "Workspace is healthy."
else
  echo "$fails check(s) failed. Fix them before starting a task."
  exit 1
fi
