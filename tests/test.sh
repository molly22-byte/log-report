#!/bin/bash
set -e

# pytest is baked into the environment image (environment/Dockerfile).
echo "PWD=$(pwd)"
echo "ROOT LISTING:" 
ls -la / || true

echo "VERIFIER PATHS BEFORE TESTS:" 
ls -la /verifier /app /tests 2>/dev/null || true

pytest /tests/test_outputs.py -rA
STATUS=$?

echo "TEST STATUS=$STATUS"

echo "WRITING reward files..."
mkdir -p /verifier 2>/dev/null || true
mkdir -p ./verifier 2>/dev/null || true
mkdir -p /app/verifier 2>/dev/null || true
mkdir -p /tests/verifier 2>/dev/null || true

echo $([ "$STATUS" -eq 0 ] && echo 1 || echo 0) > /app/reward.txt 2>/dev/null || true
printf '{"reward": %d}' $([ "$STATUS" -eq 0 ] && echo 1 || echo 0) > /app/reward.json 2>/dev/null || true
printf '%d' $([ "$STATUS" -eq 0 ] && echo 1 || echo 0) > /tests/reward.txt 2>/dev/null || true
printf '{"reward": %d}' $([ "$STATUS" -eq 0 ] && echo 1 || echo 0) > /tests/reward.json 2>/dev/null || true
printf '%d' $([ "$STATUS" -eq 0 ] && echo 1 || echo 0) > /verifier/reward.txt 2>/dev/null || true
printf '{"reward": %d}' $([ "$STATUS" -eq 0 ] && echo 1 || echo 0) > /verifier/reward.json 2>/dev/null || true
printf '%d' $([ "$STATUS" -eq 0 ] && echo 1 || echo 0) > ./verifier/reward.txt 2>/dev/null || true
printf '{"reward": %d}' $([ "$STATUS" -eq 0 ] && echo 1 || echo 0) > ./verifier/reward.json 2>/dev/null || true
printf '%d' $([ "$STATUS" -eq 0 ] && echo 1 || echo 0) > /app/verifier/reward.txt 2>/dev/null || true
printf '{"reward": %d}' $([ "$STATUS" -eq 0 ] && echo 1 || echo 0) > /app/verifier/reward.json 2>/dev/null || true
printf '%d' $([ "$STATUS" -eq 0 ] && echo 1 || echo 0) > /tests/verifier/reward.txt 2>/dev/null || true
printf '{"reward": %d}' $([ "$STATUS" -eq 0 ] && echo 1 || echo 0) > /tests/verifier/reward.json 2>/dev/null || true

ls -la /verifier /app /tests ./verifier 2>/dev/null || true

# Ensure a minimal CTRF file exists for environments that expect it
if [ ! -f /app/ctrf.json ]; then
  echo '{"tests": []}' > /app/ctrf.json
fi

exit $STATUS

# Ensure a minimal CTRF file exists for environments that expect it
if [ ! -f /app/ctrf.json ]; then
  echo '{"tests": []}' > /app/ctrf.json
fi
