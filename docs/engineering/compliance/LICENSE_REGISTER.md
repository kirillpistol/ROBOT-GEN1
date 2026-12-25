# Licenses and third-party material

> GRESS v1.0 · Effective 2026-12-24 · Approved internal standard

Текущий NOTICE.md проекта прямо указывает: общей open-source или коммерческой лицензии нет. Публичность репозитория не рассматриваем как свободное разрешение на коммерческое распространение. Этот пакет не меняет NOTICE и не предоставляет дополнительных прав.

| Материал | Источник | Интеграция | Статус прав |
|---|---|---|---|
| ROBOT-GEN1 | NOTICE.md | Собственный проект | Interim notice; решение владельца |
| Python | README: 3.11+ | Среда исполнения | Уточнить конкретную версию и условия распространения |
| GreenVLA | [R1] | Документационная ссылка | LICENSE репозитория: MIT, проверено на commit `2a2439cc1fb8c5e7bb03b0e61aa91f1b32152d00`; права на веса, данные и активы требуют отдельного review |
| GreenSim | [R2] | Documentation reference | Repository LICENSE: MIT at commit `2b56daef02d71b7a97ad14fab6e1df1210a2be43`; external assets and data rights unverified |
| GreenVLA collection | [R12] | Documentation reference | Model and data artifact rights unverified; no artifacts imported |
| Spot SDK | [R3] | Нет | Проверить условия производителя |
| ROS 2 / Nav2 | [R4], [R5] | Нет | Проверить пакеты и notices |
| Isaac Lab / Gazebo | [R6], [R7] | Нет | Проверить условия каждого компонента и активов |
| Unitree SDK2 | [R8] | Нет | Проверить SDK и применимые ограничения |

Запись нового компонента: название, версия или SHA, источник, лицензия SPDX при подтверждении, copyright/notice, условия использования и распространения, веса/данные, владелец, дата review. Отдельно вести SBOM при добавлении сторонних пакетов. Никакие файлы внешних репозиториев и модели в архив не включены.

Обзор GreenVLA от 2026-12-25: [публичная карта совместимости](../../GREENVLA_COMPATIBILITY.md). Код, модели и данные не добавлялись; условия лицензирования внешних материалов не изменяют лицензию GEN1.
