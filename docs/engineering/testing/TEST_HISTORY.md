# Test history register

> GRESS v1.0 · Effective 2026-12-24 · Approved internal standard

## История обзоров и тестов
| Record | Date | Scope | Result | Evidence |
|---|---|---|---|---|
| DOC-REV-001 | 2026-12-24 | GitHub metadata, main tree и 8 документов | Просмотр выполнен; программные тесты не выполнялись | [REPOSITORY_BASELINE](../REPOSITORY_BASELINE.md) |

README проекта описывает существующий набор проверок. В FIRE_LAB_REGRESSION указаны восемь фикстур и четыре проверки на фикстуру. Доказательства фактического прогона приведены в записи QA-BASELINE-001. История браузера GEN1 не заменяет настоящий журнал QA.

## Регистр прогонов
| Run ID | UTC | Commit SHA | Test ID | App/version/environment | Expected | Actual | Result | Evidence | Reviewer |
|---|---|---|---|---|---|---|---|---|---|
| QA-BASELINE-001A | 2026-12-24 09:08 UTC | 1f4ccc4784872443a54b7e4dad3935806d288fa7 | GRT-001 (unit subset) | GEN1 0.1.0, Python 3.12.16, Linux | Suite passes | 96/96 | PASS (unit only) | [QA-BASELINE-001](QA_BASELINE_001.md) | Независимый review не выполнен |
| QA-BASELINE-001B | 2026-12-24 09:08 UTC | 1f4ccc4784872443a54b7e4dad3935806d288fa7 | GRT-001 (JS subset) | GEN1 0.1.0, Node v24.24.0, Linux | Suite passes | 20/20 | PASS (unit only) | [QA-BASELINE-001](QA_BASELINE_001.md) | Независимый review не выполнен |
| QA-BASELINE-001C | 2026-12-24 09:08 UTC | 1f4ccc4784872443a54b7e4dad3935806d288fa7 | GRT-011 | GEN1 0.1.0, Python 3.12.16, Linux | 8 cases, 32 checks | 8/8, 32/32 | PASS | [QA-BASELINE-001](QA_BASELINE_001.md) | Независимый review не выполнен |

## Форма
- Run ID:
- Версия/SHA, ОС/интерпретатор:
- Test ID, фикстура и ожидаемый результат:
- Время UTC, продолжительность, повторы:
- Фактический результат, exit code:
- PASS/FAIL/BLOCKED/INCONCLUSIVE:
- Артефакт и SHA-256:
- Отклонения, дефект, ответственный:
- Подписант, дата:

## QA-011 — Documentation library release 0.1.1

- Candidate commit: `d714c166c2121c48f35cc76b2dde85195f6f0b24`.
- Verified local inputs against GitHub: 80/80 source, test, profile, web and documentation files.
- Environment: Linux x86_64, Python 3.12.16, Node.js v24.24.0.
- Scope: existing software tests, read-only catalog/QA records, history compatibility and fixed fictional regression.
- Release decision: software checks PASS; independent review and other GRESS gates remain separate.

| Suite | Start UTC | Duration (s) | Exit | Result |
|---|---|---:|---:|---|
| Python suite | 2026-12-25T16:15:30.870+00:00 | 0.971 | 0 | 99/99 PASS |
| JavaScript suite | 2026-12-25T16:15:31.841+00:00 | 0.402 | 0 | 22/22 PASS |
| Fixed regression | 2026-12-25T16:15:32.243+00:00 | 0.033 | 0 | 8/8 cases, 32/32 checks PASS |

Commands: `python -m unittest discover -s tests -v`, `node --test tests/*.test.js` (expanded test file list), `python -m gen1.fire_lab_regression`.

| Suite | Captured stdout SHA-256 | Captured stderr SHA-256 |
|---|---|---|
| Python suite | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `ed2a686283a6a50a2104505af49e68b035a5cf831e2d276bdb7c1bd4da5849ef` |
| JavaScript suite | `ed747c5e879d6838ced85193f9a54f4efd08cea2c4aa2d89f4609962d1047988` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| Fixed regression | `c89e08174fd988e4b3e0ef255dbbb4e00b878050930c83677a9baf6ae2939720` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

This record summarizes the candidate run. No third-party scans, physical equipment, real-browser visual review or regulatory conformity assessment were part of the run.

## QA-012 — Robot Status interface 0.1.2

- Candidate commit: `9b161541530db0b837a124b38061a434083ae155`.
- Verified local inputs against GitHub: 83/83 source, test, profile, web and documentation files.
- Environment: Linux x86_64, Python 3.12.16, Node.js v24.24.0.
- Scope: existing software tests, local fixed-sample status rendering, component selection, missing-value handling and history compatibility.
- Software checks PASS; independent review and other GRESS gates remain separate.

| Suite | Start UTC | Duration (s) | Exit | Result |
|---|---|---:|---:|---|
| Python suite | 2026-12-25T16:21:09.859+00:00 | 0.963 | 0 | 100/100 PASS |
| JavaScript suite | 2026-12-25T16:21:10.822+00:00 | 0.47 | 0 | 26/26 PASS |
| Fixed regression | 2026-12-25T16:21:11.293+00:00 | 0.032 | 0 | 8/8 cases, 32/32 checks PASS |

| Suite | Captured stdout SHA-256 | Captured stderr SHA-256 |
|---|---|---|
| Python suite | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `d3cd9f49a641ac6b9283f8d215629a29c502d2ddc9169ff202865ca408bdfadc` |
| JavaScript suite | `469c83f545fe5f7f93c5e48b5cbc0c1e66cf9dca58c6e3252739cb95a890f65b` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| Fixed regression | `aeaa9a61cd292838bc9261eebe8f2f72fd7e5f542e065b2bec7b53224db6312b` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

The status interface was checked using HTTP and simulated DOM tests. Real-browser visual review, hardware, live telemetry and field performance were outside the run.
