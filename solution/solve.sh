#!/bin/bash
set -euo pipefail

# Intentionally buggy: run the real solution then overwrite with incorrect counts
python3 /solution/solve.py || true

# Overwrite with a wrong report to simulate a buggy submission
cat > /app/report.json <<'JSON'
{"total_requests": 0, "unique_ips": 0, "top_path": "/wrong"}
JSON

echo "wrote buggy /app/report.json"
