#!/bin/bash
set -e

echo "PWD=$(pwd)"
echo "LIST /" && ls -la / || true

echo "LIST /tests" && ls -la /tests || true

echo "LIST /verifier" && ls -la /verifier 2>/dev/null || true

echo "Running pytest"
pytest /tests/test_outputs.py -rA -s
STATUS=$?

echo "TEST STATUS=$STATUS"

echo "WRITING reward files"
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

if [ ! -f /app/ctrf.json ]; then
  echo '{"tests": []}' > /app/ctrf.json
fi

exit $STATUS
