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
