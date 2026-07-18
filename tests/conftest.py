import json
import os


def _try_write(path, contents):
    try:
        dirname = os.path.dirname(path)
        if dirname:
            os.makedirs(dirname, exist_ok=True)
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
        "/app/verifier/reward.txt",
        "/app/verifier/reward.json",
        "/tests/verifier/reward.txt",
        "/tests/verifier/reward.json",
        "/app/reward.txt",
        "/app/reward.json",
        "/tests/reward.txt",
        "/tests/reward.json",
        "/tmp/reward.txt",
        "/tmp/reward.json",
        "./verifier/reward.txt",
        "./verifier/reward.json",
        "../verifier/reward.txt",
        "../verifier/reward.json",
        "./reward.txt",
        "./reward.json",
    ]
    print("CWD=", os.getcwd(), flush=True)
    try:
        print("LISTROOT=", sorted(os.listdir("/")), flush=True)
    except Exception as exc:
        print("LISTROOT FAILED:", exc, flush=True)
    try:
        print("LISTAPP=", sorted(os.listdir("/app")), flush=True)
    except Exception as exc:
        print("LISTAPP FAILED:", exc, flush=True)
    try:
        print("LISTTESTS=", sorted(os.listdir("/tests")), flush=True)
    except Exception as exc:
        print("LISTTESTS FAILED:", exc, flush=True)
    for path in candidates:
        if path.endswith(".txt"):
            _try_write(path, text)
        else:
            _try_write(path, data)


# Ensure a reward file exists even if the session hooks are skipped.
_write_reward_files(0)


def pytest_sessionfinish(session, exitstatus):
    reward = 1 if exitstatus == 0 else 0
    _write_reward_files(reward)
