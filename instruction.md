Read the provided `access.log` file from the working directory.

Analyze every log entry and produce a JSON report saved exactly at `/app/report.json` containing these keys:
- `total_requests`: integer, total number of requests
- `unique_ips`: integer, number of unique client IP addresses
- `top_path`: string, the most frequently requested path (URL)

Ensure the output file is valid JSON and located at `/app/report.json` so the verifier can find it.
 