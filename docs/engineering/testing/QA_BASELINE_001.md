# QA-BASELINE-001 — First GRESS software QA record

> GRESS v1.0 · 2026-12-24 · Recorded execution

## Environment

- Baseline commit: `1f4ccc4784872443a54b7e4dad3935806d288fa7`.
- Application: GEN1 0.1.0.
- Environment: Linux x86_64, Python 3.12.16, Node.js v24.24.0.
- Local input files verified against GitHub blob identifiers for the baseline: 54/54.
- Scope: existing local unit tests, simulated DOM tests and fixed fictional documentation regression.

## Recorded runs

| Run | Command | Start (UTC) | Duration (s) | Exit code | Result |
|---|---|---|---:|---:|---|
| python-tests | `python -m unittest discover -s tests -v` | 2026-12-24T09:08:03.958+00:00 | 0.796 | 0 | 96/96 PASS |
| javascript-tests | `node --test tests/documentation_page.test.js tests/fire_documentation_page.test.js tests/fire_lab_regression_page.test.js tests/report_export.test.js tests/training_history.test.js` | 2026-12-24T09:08:04.754+00:00 | 0.244 | 0 | 20/20 PASS |
| fire-regression | `python -m gen1.fire_lab_regression` | 2026-12-24T09:08:04.998+00:00 | 0.023 | 0 | 8/8 cases, 32/32 checks PASS |

## Regression details

| Card | Expected | Actual | Checks | Result |
|---|---|---|---|---|
| SC-001 | paperwork_complete | paperwork_complete | 4/4 | PASS |
| SC-002 | paperwork_incomplete | paperwork_incomplete | 4/4 | PASS |
| SC-003 | format_invalid | format_invalid | 4/4 | PASS |
| SC-004 | conflict_recorded | conflict_recorded | 4/4 | PASS |
| SC-005 | unverified_statement | unverified_statement | 4/4 | PASS |
| SC-006 | unverified_statement | unverified_statement | 4/4 | PASS |
| SC-007 | reference_unavailable | reference_unavailable | 4/4 | PASS |
| SC-008 | outside_training_scope | outside_training_scope | 4/4 | PASS |

## Captured output digests (SHA-256)

| Run | stdout | stderr |
|---|---|---|
| python-tests | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `7660f273445aa44ebcfe0fac88abca07c465f55a9b5629e05518a3c3b5dfcc48` |
| javascript-tests | `1f6dd366130146238f22090cdce329a67edb020c614d321714397e396ac21ca2` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| fire-regression | `7c6e691698e206d67af12da144e254ed71faada4eb131fdea40697af1a97f2c8` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

## Captured result summary

```text
Ran 96 tests
OK
tests 20
pass 20
fail 0
Regression: total 8, passed 8, failed 0
```

## Disposition

- GRT-001: unit test subsets PASS; independent code review remains pending.
- GRT-011: PASS for the defined fixed software fixture matrix.
- Independent review: pending.
- Vulnerability assessment, physical hardware tests, real browser visual review and compliance assessment were outside this run.
- Raw command output digests identify the captured local execution; this public record includes aggregate results, not raw server request logs.
