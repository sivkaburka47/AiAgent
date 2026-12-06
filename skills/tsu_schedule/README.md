# Расписание ТГУ (InTime)

Инструменты `tsu_schedule` и `tsu_find_group`. Открытое API
`https://intime.tsu.ru/api/web/v1`, только GET-запросы, ответы кэшируются
на 10 минут. Группа владельца задаётся `TSU_GROUP_ID`; `tsu_find_group` ищет
группу по номеру по всем факультетам (запросы идут параллельно, сбойные
повторяются, дубль-группы с одним id схлопываются). Время пар InTime отдаёт
в секундах от полуночи UTC — показывается по Томску (+07), первая пара 08:45.

Переменные: `TSU_GROUP_ID` — группа владельца (id можно найти через `find`).

```sh
python -m skills.tsu_schedule find 862402        # id группы для .env
python -m skills.tsu_schedule schedule           # текущая неделя вашей группы
python -m skills.tsu_schedule schedule 2026-12-08 2026-12-14
```
