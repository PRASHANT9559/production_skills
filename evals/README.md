# Evals & Buggy Demo Fixture

Minimal verification harness proving this repo's **structural hygiene** and **deterministic secret pre-scan regexes** actually work against seeded bugs.

> **Honesty note:** Running `python3 evals/run_eval.py` tests **deterministic checks only** (frontmatter placement, Markdown table pipe escaping, relative links, stale version strings, and secret pre-scan regex recall/precision on synthetic fixtures). It does **not** claim to measure end-to-end LLM audit accuracy — run an agent against `evals/buggy_demo_app/` using [`../SKILL.md`](../SKILL.md) to benchmark semantic recall.

## Seeded bugs in `buggy_demo_app/`

All secrets are obviously fake `EVAL_DUMMY_*` placeholders.

| # | File | Seeded defect | Tested by `run_eval.py`? |
| --- | --- | --- | --- |
| 1 | `config.json` | JSON `"api_key"` hardcoded literal | Yes (regex) |
| 2 | `config.json` | `sk-proj-...` key shape | Yes (regex) |
| 3 | `config.json` | `sk-ant-...` key shape | Yes (regex) |
| 4 | `app.dart` | `authToken = "..."` hardcoded literal | Yes (regex) |
| 5 | `app.dart` | SQL string interpolation (`rawQuery("... '$userId'")`) | Semantic / manual agent eval |
| 6 | `app.dart` | `print("debug token: $authToken")` secret log leak | Semantic / manual agent eval |
| 7 | `app.dart` | `apiResponse!['revenue']` null-assertion crash | Semantic / manual agent eval |
| 8 | `app.dart` | `setState()` after `await` without `if (!mounted) return;` | Semantic / manual agent eval |
| 9 | `app.dart` | Hardcoded mock analytics (`99999`) returned with `'source': 'real'` | Semantic / manual agent eval |
| 10 | `schema.sql` | `CREATE TABLE` missing `ENABLE ROW LEVEL SECURITY` + `USING (true)` policy | Semantic / manual agent eval |
| 11 | `AndroidManifest.xml` | `allowBackup="true"`, `usesCleartextTraffic="true"`, exported activity without permission | Semantic / manual agent eval |

## Run

```sh
python3 evals/run_eval.py
```

Exit code `0` means all hygiene invariants and deterministic secret regex checks passed with zero false positives on negative controls.
