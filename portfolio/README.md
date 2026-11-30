# Portfolio extension

Input is normalized JSONL from experiment results, with case_id, status, trace_id, and an OK score. Place retries in recording order. It reports pending and regressed cases while retaining trace identifiers. The bundled scenario runs without a model API.

Run from the repository root: `python portfolio/compare_runs.py`

Upstream: https://github.com/langfuse/langfuse

Baseline: `97d34227406e8dc2631557deab449a4032a1762c`
