# Requirements traceability

> GRESS v1.0 · Effective 2026-12-24 · Approved internal standard

| Требования | Контроль | Evidence | Состояние |
|---|---|---|---|
| ENG-01/05, SEC-04 | GRT-009 | Версия/SHA и отчёт | PLANNED |
| ENG-02, CQ-05 | CR review | Запись изменения | PLANNED |
| ENG-03, SEC-05, SAF-01/02 | GRT-003/011 | Фиксированные тесты и [QA-BASELINE-001](testing/QA_BASELINE_001.md) | GRT-011 PASS; GRT-003 PLANNED |
| ENG-04, SEC-01 | GRT-002/004/010 | Review границ и результаты | PLANNED |
| ENG-06 | Release gate | Решение владельца | PENDING |
| ENG-07/09, SAF-03—08 | GRT-005/006 | Отдельный safety case | BLOCKED |
| ENG-08, CQ-07 | License review | Register + SBOM при необходимости | PENDING |
| CQ-01—04, CQ-06/09 | GRT-001/003 | Code review и [QA-BASELINE-001](testing/QA_BASELINE_001.md) | Unit PASS; review pending |
| CQ-08, SEC-03/06 | GRT-002/012 | Защитное review | PLANNED |
| SEC-02/07/08 | Scope and authorization | Утверждённая область / review | PENDING |
| Performance | GRT-007 | Замеры | PLANNED |

Процедура: при добавлении требования назначить ID, контроль и доказательство; при изменении версии перепроверить зависимости. Отсутствие evidence не позволяет считать требование выполненным.
