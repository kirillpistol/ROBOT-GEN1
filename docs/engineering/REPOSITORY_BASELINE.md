# Repository baseline / evidence snapshot

> GRESS v1.0 · Effective 2026-12-24 · Approved internal standard

## Фактически изучено через GitHub (read-only)
- Репозиторий: https://github.com/kirillpistol/ROBOT-GEN1, публичный, ветка main.
- SHA коммита базовой версии v0.1.0: `f25fd9f1c701f1b261574d4148acdc49328ddfe2`.
- SHA дерева этого коммита: `1c189a4fa11ad413084fb73cb0c19ae22c5298c8`.
- [Дерево](https://api.github.com/repos/kirillpistol/ROBOT-GEN1/git/trees/1c189a4fa11ad413084fb73cb0c19ae22c5298c8).
- Прочитаны README.md, NOTICE.md, docs/ARCHITECTURE.md, docs/GREEN_RESEARCH.md, docs/FIRE_LAB_REGRESSION.md, docs/DEMO_RELEASE.md, docs/TRAINING_HISTORY.md, docs/fire-safety/README.md. Описание ниже основано на этих документах и именах файлов дерева; поведение исходников не подтверждено исполнением.

| Узел | Наблюдение |
|---|---|
| gen1/ | Python-модули startup, diagnostics, rolelab, sample_validation, server, document_library, fire_documentation_lab, fire_lab_regression |
| profiles/ | lab_assistant, inventory_assistant, fire_safety_assistant (JSON) |
| web/ | HTML, JS, локальная история и экспорт |
| tests/ | 10 Python test-файлов и 5 JS test-файлов |
| docs/ | Документы архитектуры, запуска, GREEN, диагностики, экспорта и QA |
| docs/fire-safety/ | FS-000—FS-007, черновые административные сценарии |
| README и NOTICE | v0.1.0, Python 3.11+, заявлено отсутствие сторонних Python-пакетов, лицензия не предоставлена |
| CI и манифесты | В дереве не обнаружены .github/workflows, pyproject.toml, requirements.txt, LICENSE; это наблюдение структуры, не дефект безопасности |

## Граница доказательств
На этапе исходного обзора тест-файлы были обнаружены, но ещё не запускались. Новый фактический прогон зафиксирован отдельно в [QA-BASELINE-001](testing/QA_BASELINE_001.md). Статический анализ, аудит зависимостей, сканирование уязвимостей и испытания оборудования не входят в этот прогон. Реальная совместимость GREEN, GreenSim, GreenVLA не установлена. Нельзя присваивать рейтинг безопасности исходя только из дерева и README.

## План устранения неопределённости
1. Использовать зафиксированный commit SHA базовой версии для привязки новых проверок; при изменении версии обновить snapshot.
2. Выполнить локальные тесты и собрать артефакты согласно TEST_STANDARD.
3. Провести отдельное согласованное защитное ревью своего кода.
4. Уточнить границы, лицензии, внешние компоненты до расширения.

## Внесение документации
Перед импортом пакета сверена ветка main: она совпадала с указанным базовым коммитом. Документальный импорт не изменил исполняемый код. Для QA-BASELINE-001 проверено совпадение 54 локальных файлов с объектами GitHub коммита `1f4ccc4784872443a54b7e4dad3935806d288fa7`.
