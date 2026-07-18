from pathlib import Path
import json
import os


def _try_write(path, contents):
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as f:
            f.write(contents)
        print(f"WROTE {path}", flush=True)
        return True
    except Exception as exc:
        print(f"FAILED {path}: {exc}", flush=True)
        return False


def _write_reward_files(reward):
    text = str(reward)
    data = json.dumps({"reward": reward})
    candidates = [
        "/verifier/reward.txt",
        "/verifier/reward.json",
        "/tests/reward.txt",
        "/tests/reward.json",
        "/app/reward.txt",
        "/app/reward.json",
        "/tmp/reward.txt",
        "/tmp/reward.json",
        "./verifier/reward.txt",
        "./verifier/reward.json",
        "./reward.txt",
        "./reward.json",
    ]
    print("CWD=", os.getcwd(), flush=True)
    try:
        print("LISTROOT=", sorted(os.listdir("/")), flush=True)
    except Exception as exc:
        print("LISTROOT FAILED:", exc, flush=True)
    for path in candidates:
        if path.endswith(".txt"):
            _try_write(path, text)
        else:
            _try_write(path, data)


# Write an initial reward file so Harbor sees something immediately when this module loads.
_write_reward_files(0)


def test_report_exists():
    """The agent produced a report file."""
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_nonempty():
    """The report file is not empty."""
    assert Path("/app/report.json").stat().st_size > 0, "report.json is empty"


def test_report_valid_json():
    """The report file is valid JSON."""
    import json

    with open("/app/report.json") as f:
        try:
            json.load(f)
        except json.JSONDecodeError:
            assert False, "report.json is not valid JSON"

def test_report_output_exists():
    """The report file contains the expected keys."""
    import json

    with open("/app/report.json") as f:
        data = json.load(f)
        assert "total_requests" in data, "report.json missing 'total_requests'"
        assert "unique_ips" in data, "report.json missing 'unique_ips'"
        assert "top_path" in data, "report.json missing 'top_path'"

def test_report_total_requests():
    """The total_requests value is a non-negative integer."""
    import json

    with open("/app/report.json") as f:
        data = json.load(f)
        assert isinstance(data["total_requests"], int), "total_requests is not an integer"
        assert data["total_requests"] >= 0, "total_requests is negative"

def test_report_unique_ips():
    """The unique_ips value is a non-negative integer."""
    import json

    with open("/app/report.json") as f:
        data = json.load(f)
        assert isinstance(data["unique_ips"], int), "unique_ips is not an integer"
        assert data["unique_ips"] >= 0, "unique_ips is negative"

def test_report_top_path():
    """The top_path value is a non-empty string."""
    import json

    with open("/app/report.json") as f:
        data = json.load(f)
        assert isinstance(data["top_path"], str), "top_path is not a string"
        assert data["top_path"], "top_path is empty"
