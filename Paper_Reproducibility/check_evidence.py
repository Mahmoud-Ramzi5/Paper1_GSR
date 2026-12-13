"""Check that no recorded result was changed after its run. Python 3 standard library only.

    python check_evidence.py

1. every file of every run still has the SHA-256 written in that run's SHA256SUMS;
2. every SHA256SUMS still has the digest written in evidence/store/ledger.jsonl;
3. every ledger line still holds the hash of the line before it (a hash chain), so no run was edited,
   removed or inserted after it was recorded.
"""
import hashlib
import json
import os
import sys

STORE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "evidence", "store")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def check(store=STORE):
    problems, prev, runs = [], "0" * 64, 0
    with open(os.path.join(store, "ledger.jsonl"), encoding="utf-8") as fh:
        entries = [json.loads(line) for line in fh if line.strip()]
    for i, e in enumerate(entries, 1):
        where = f"ledger line {i} ({e['recipe']}/{e['run_id']})"
        body = {k: v for k, v in e.items() if k != "entry_hash"}
        if e.get("prev_hash") != prev:
            problems.append(f"{where}: chain broken")
        if hashlib.sha256(json.dumps(body, sort_keys=True).encode("utf-8")).hexdigest() != e.get("entry_hash"):
            problems.append(f"{where}: line edited")
        prev = e.get("entry_hash", "")
        run = os.path.join(store, "runs", e["recipe"], e["run_id"])
        sums = os.path.join(run, "SHA256SUMS")
        if not os.path.isfile(sums) or sha256_file(sums) != e.get("sha256sums"):
            problems.append(f"{where}: SHA256SUMS missing or changed")
            continue
        with open(sums, encoding="utf-8") as fh:
            for line in filter(str.strip, fh):
                digest, rel = line.rstrip("\n").split("  ", 1)
                f = os.path.join(run, rel)
                if not os.path.isfile(f) or sha256_file(f) != digest:
                    problems.append(f"{where}: {rel} missing or changed")
        runs += 1
    return runs, problems


if __name__ == "__main__":
    runs, problems = check()
    print("\n".join(problems) or f"OK: {runs} runs, ledger chain intact, every file matches its SHA-256")
    sys.exit(1 if problems else 0)
