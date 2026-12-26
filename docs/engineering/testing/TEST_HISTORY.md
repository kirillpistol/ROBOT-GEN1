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

## QA-013 — GreenVLA public reference 0.1.3

- Candidate commit: `4a16442cdacd857dc11e32f6e518ff7469aa2bc0`.
- Verified local inputs against GitHub: 84/84 source, test, profile, web and documentation files.
- Environment: Linux x86_64, Python 3.12.16, Node.js v24.24.0.
- Scope: existing GEN1 software tests, read-only public source and license record, and history compatibility.
- No upstream code or models were executed; no compatibility or equipment tests were performed.

| Suite | Start UTC | Duration (s) | Exit | Result |
|---|---|---:|---:|---|
| Python suite | 2026-12-25T16:29:44.145+00:00 | 0.889 | 0 | 101/101 PASS |
| JavaScript suite | 2026-12-25T16:29:45.034+00:00 | 0.416 | 0 | 26/26 PASS |
| Fixed regression | 2026-12-25T16:29:45.450+00:00 | 0.034 | 0 | 8/8 cases, 32/32 checks PASS |

| Suite | Captured stdout SHA-256 | Captured stderr SHA-256 |
|---|---|---|
| Python suite | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `5a87bc7f3a92cd08021fbc28e31ddf0969efd2034f7c0b3bd86a803999ac2df3` |
| JavaScript suite | `4f9827e2393179d6cc2f929c8b6b378ab1a7eb6fb005881247f36fe7900743e5` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| Fixed regression | `2bd9328d38054936fd281dacd694a04fb0acb24c02d2071e6752de9f2c82bca0` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

Software checks PASS for the stated GEN1 scope; independent review and other GRESS gates remain separate.

## QA-014 — Green research materials and local QA container 0.1.4

- Candidate commit: `6788b6d5acabb09e2ebd67fd462f15e165a07f72`.
- Verified local inputs against GitHub: 89/89 source, test, profile, web, documentation and container files.
- Environment: Linux x86_64, Python 3.12.16, Node.js v24.24.0.
- Scope: local software tests, read-only reference registry, and version compatibility.
- Docker build and execution: NOT RUN (Docker engine unavailable). No GreenSim, model, data, or hardware tests.

| Suite | Start UTC | Duration (s) | Exit | Result |
|---|---|---:|---:|---|
| Python suite | 2026-12-25T16:34:47.255+00:00 | 0.37 | 0 | 102/102 PASS |
| JavaScript suite | 2026-12-25T16:34:47.625+00:00 | 0.402 | 0 | 26/26 PASS |
| Fixed regression | 2026-12-25T16:34:48.027+00:00 | 0.028 | 0 | 8/8 cases PASS; 32/32 checks PASS |

| Suite | Captured stdout SHA-256 | Captured stderr SHA-256 |
|---|---|---|
| Python suite | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `c554c829cfb7544d72c56a89db3f7a47c25e0cd737f8c22d7498e60267d3b544` |
| JavaScript suite | `c20a4d529865b89b90e4c8161e303221196f2420d8defa28089f5bb4fbfc5fce` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| Fixed regression | `e47eade3a6d64de6251fc5751e3039413d592001e18482773e98c42a15a1fb20` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

Software checks PASS for the stated scope; container execution and other GRESS gates remain unverified.

## QA-015 — Owner-reported Windows Docker QA run

- Report date: 2026-12-26.
- Evidence: owner-supplied PowerShell transcript, reviewed after upload. The run was not independently executed or witnessed by the reviewer.
- Environment reported in the preceding setup transcript: Windows amd64, Ubuntu under WSL 2, Docker Desktop 4.103.0, Docker Engine 29.10.2 (Linux amd64).
- Build command: `docker build -f Dockerfile.qa -t robot-gen1-qa .`.
- Test command: `docker run --rm --network none robot-gen1-qa`.
- Image manifest list digest shown by the build: `sha256:8436910553172f35e6c099f33e5b3385770e0b8cb06589d3fd47472c32c731ab`.
- Supplied transcript SHA-256: `d44228380efcb32dcbdcc0918491ab70833e745c14c92871c9417731c1a7660b`.

| Check | Observed result | Duration |
|---|---|---:|
| Image build | 12/12 steps finished; cached copy stages | 0.7 s |
| Python unittest | 102/102 PASS; final OK | 0.840 s |

The supplied log contains earlier attempts to enter expected output as PowerShell commands. These unrelated shell errors preceded the successful build and test run. The later result used the network-isolated container without the additional read-only root filesystem or temporary filesystem flags. Exact checkout commit and explicit process exit code were not captured; the transcript is not a reproducible provenance attestation. JavaScript tests and the separate fixed regression CLI were not executed as separate suites in this transcript.

This record supplements QA-014 and documents successful owner-reported container execution for local software QA. It does not establish GreenSim integration, model inference, hardware compatibility, field readiness or regulatory approval.

## QA-016 — Fixed QA recording integrity

- Candidate commit: `4cb38314cc81854e28060daf2256417f950d45f7`.
- Verified local inputs against GitHub: all three changed files matched; unchanged baseline reused from previous QA work.
- Environment: Linux x86_64, Python 3.12.16, Node.js v24.24.0.
- The seven bundled JSON fixtures represent fictional software test-session event logs, not simulation captures. No external files, sensors or simulators were connected.
- Container execution of this change: NOT RUN.

| Suite | Start UTC | Duration (s) | Exit | Result |
|---|---|---:|---:|---|
| Python suite | 2026-12-26T13:16:27.305+00:00 | 1.2 | 0 | 113/113 PASS |
| JavaScript suite | 2026-12-26T13:16:28.506+00:00 | 0.554 | 0 | 26/26 PASS |
| Fixed regression | 2026-12-26T13:16:29.061+00:00 | 0.04 | 0 | 8/8 cases PASS; 32/32 checks PASS |
| Recording fixtures | 2026-12-26T13:16:29.101+00:00 | 0.045 | 0 | 7/7 expected fixture dispositions |

| Suite | Captured stdout SHA-256 | Captured stderr SHA-256 |
|---|---|---|
| Python suite | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `e570f77f7d574e23a2aeb6cd6cb84a1c94b5d34880056ae13f461241b2195595` |
| JavaScript suite | `6095ddfa063d6581da97ad57639d46036e606c1312234c7c2b169aaea978e358` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| Fixed regression | `2310118ce8f5754ab32e3bc0c4c2c6beedaf000a387a0e308909a88ffcf6b06b` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| Recording fixtures | `c62940e0b50cbff50f814ff2e182b795e016ccf4060bfa850dd4122c6e531f59` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

The new checks are software QA evidence only. Independent review, actual simulation data validation, and physical testing remain outside this run.

## QA-017 — Shared-link static page regression

- Candidate commit: `57d340355953f3f6ad41bf8fbcbab8c132f91b4b`.
- Both changed files matched the GitHub candidate. The existing software baseline was reused.
- Environment: Linux x86_64, Python 3.12.16.
- Python suite started 2026-12-26T13:27:34.112+00:00; duration 1.729s; exit 0; 115/115 PASS.
- Captured stdout SHA-256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- Captured stderr SHA-256: `1872d825acf7ff44ce0d66e87c0b4087a8f91a303f525eea31a7fd25060ebff4`.

Regression cases cover the exact shared-link suffix on the nine static pages,
unknown paths, and unchanged API query validation. The server remains
loopback-only. No container, external simulator or hardware was run as part of this check.
