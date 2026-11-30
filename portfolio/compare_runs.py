import argparse
import json
import math
from pathlib import Path


def index(rows):
    result = {}
    for row in rows:
        if row["status"] not in {"ok", "timeout", "error"}:
            raise ValueError("Invalid status")
        if row["status"] == "ok" and not math.isfinite(row["score"]):
            raise ValueError("Invalid score")
        result[row["case_id"]] = row
    return result


def compare(baseline, candidate):
    baseline, candidate = index(baseline), index(candidate)
    out = []
    for case_id in sorted(baseline.keys() | candidate.keys()):
        old, new = baseline.get(case_id), candidate.get(case_id)
        if new is None or old is None:
            status = "missing"
        elif new["status"] != "ok":
            status = new["status"]
        elif old["status"] != "ok":
            status = "recovered"
        else:
            status = "regressed" if new["score"] < old["score"] else "ok"
        out.append({"case_id": case_id, "status": status,
                    "baseline_trace": old.get("trace_id") if old else None,
                    "candidate_trace": new.get("trace_id") if new else None})
    return out


def data(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("exports", type=Path, nargs="*")
    args = p.parse_args()
    if args.exports:
        if len(args.exports) != 2:
            p.error("provide baseline and candidate JSONL files")
        rows = compare(*(data(path) for path in args.exports))
    else:
        a = {"case_id": "password-reset", "status": "ok", "score": 1, "trace_id": "old"}
        b = {"case_id": "shipment", "status": "ok", "score": 1, "trace_id": "old-2"}
        rows = compare([a, b], [dict(a,status="timeout",trace_id="attempt-1"),
                               dict(a,score=0,trace_id="retry")])
        assert [(row["status"],row["candidate_trace"]) for row in rows] == [("regressed","retry"),("missing",None)]
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
