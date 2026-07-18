"""
Tests that exactly implement the success criteria from instruction.md.

instruction.md requirements verified:
- Produce a JSON report saved exactly at `/app/report.json`.
- The report must contain these keys: `total_requests` (int),
  `unique_ips` (int), and `top_path` (string).
- The report must be valid JSON and reflect analysis of every
  entry in `/app/access.log`.
"""

from pathlib import Path
import json
import re


def _read_report():
    p = Path("/app/report.json")
    with p.open() as f:
        return json.load(f)


def _read_access_log_lines():
    p = Path("/app/access.log")
    with p.open() as f:
        return [line.rstrip('\n') for line in f if line.strip()]


def test_report_file_exists_and_location():
    """instruction.md: report saved exactly at /app/report.json"""
    p = Path("/app/report.json")
    assert p.exists(), "/app/report.json not found"


def test_report_is_valid_json():
    """instruction.md: output file is valid JSON"""
    try:
        _ = _read_report()
    except Exception as exc:
        assert False, f"/app/report.json is not valid JSON: {exc}"


def test_total_requests_matches_access_log():
    """instruction.md: total_requests equals total number of log entries"""
    report = _read_report()
    lines = _read_access_log_lines()
    # total requests is number of non-empty lines in access.log
    expected = len(lines)
    assert isinstance(report.get("total_requests"), int), "total_requests is not an integer"
    assert report["total_requests"] == expected, f"total_requests {report['total_requests']} != {expected}"


def test_unique_ips_matches_access_log():
    """instruction.md: unique_ips equals number of distinct client IPs"""
    report = _read_report()
    lines = _read_access_log_lines()
    ips = set()
    for line in lines:
        # assume IP is the first whitespace-separated token
        parts = line.split()
        if parts:
            ips.add(parts[0])
    expected = len(ips)
    assert isinstance(report.get("unique_ips"), int), "unique_ips is not an integer"
    assert report["unique_ips"] == expected, f"unique_ips {report['unique_ips']} != {expected}"


def test_top_path_matches_access_log():
    """instruction.md: top_path equals the most frequently requested path"""
    report = _read_report()
    lines = _read_access_log_lines()
    path_counts = {}
    # parse common log request field: "METHOD PATH HTTP/.."
    req_re = re.compile(r'"[A-Z]+ ([^ ]+)')
    for line in lines:
        m = req_re.search(line)
        if m:
            path = m.group(1)
            path_counts[path] = path_counts.get(path, 0) + 1
    assert path_counts, "no request paths parsed from access.log"
    # find most common path (if tie, choose one deterministically)
    expected = max(sorted(path_counts.keys()), key=lambda k: (path_counts[k], k))
    assert isinstance(report.get("top_path"), str), "top_path is not a string"
    assert report["top_path"] == expected, f"top_path {report['top_path']} != {expected}"


def pytest_sessionfinish(session, exitstatus):
    _write_reward_files(1 if exitstatus == 0 else 0)
