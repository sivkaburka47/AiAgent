# Скиллы ассистента

Пакет `skills/` — дополнительные инструменты агента: поиск в интернете, GitHub,
напоминания, личный календарь Google, расписание ТГУ и умный дом Яндекса.
Все инструменты наследуются от `core.tools.base.Tool` и регистрируются в агенте
через `create_skill_tools()` (вызывается из `interfaces/agent.py::build_agent`).

Каждый скилл — одна папка:

    skills/
      <skill>/
        __init__.py    # код с инструментами
        __main__.py    # терминальный запуск: python -m skills.<skill>
        SKILL.md       # инструкция для модели (модель читает через read_skill)
        README.md      # документация для человека: настройка, переменные, CLI
        tests/         # юнит-тесты скилла

Общие помощники — `http.py` (HTTP с лимитом тела и запретом приватных адресов)
и `cli.py` (запуск из терминала без traceback). Заглушки транспорта для тестов —
в `skills/tests/support.py`, тесты общего http — в `skills/tests/`.

Два ограничения по дизайну:

- **Только стандартная библиотека Python.** Ядро и скиллы не требуют `pip install`.
- **Скиллы выполняются на хосте**, не в песочнице: контейнер песочницы без сети,
  а скиллам нужен интернет. Файлы им, наоборот, не нужны — у них свои хранилища.

Настройки берутся из переменных окружения с откатом на корневой `.env`
(`shared/config.py::setting`). Секреты — только в `.env` (он в `.gitignore`).
Каждый скилл можно запустить из терминала — проверка без вызова модели и без
траты платных запросов.

## Сводка

| Скилл | Инструменты агента | Переменные | Документация |
|---|---|---|---|
| Поиск | `web_search`, `fetch_url` | — | [web_search/README.md](web_search/README.md) |
| GitHub | `github_*` (11 шт.) | `GITHUB_TOKEN?`, `GITHUB_DEFAULT_REPO?` | [github/README.md](github/README.md) |
| Напоминания | `create/list/cancel_reminder` | `TELEGRAM_BOT_TOKEN?` | [reminders/README.md](reminders/README.md) |
| Календарь | `calendar_*` (5 шт.) | `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET` | [calendar/README.md](calendar/README.md) |
| Расписание ТГУ | `tsu_schedule`, `tsu_find_group` | `TSU_GROUP_ID` | [tsu_schedule/README.md](tsu_schedule/README.md) |
| Умный дом | `smart_home_*` (5 шт.) | `YANDEX_IOT_TOKEN?` | [smart_home/README.md](smart_home/README.md) |
| Ревью кода | — (только SKILL.md) | — | [code_review/README.md](code_review/README.md) |

`?` — необязательная переменная. Инструменты календаря и умного дома не
регистрируются, пока не заданы `GOOGLE_CLIENT_ID` и `YANDEX_IOT_TOKEN`;
остальные скиллы работают сразу.

## Тесты

```sh
python -m unittest discover -s skills -t .
python -m unittest skills.reminders.tests.test_reminders -v   # один модуль
```

Тесты не ходят в сеть: ответы сервисов подменяются заглушками из
`skills/tests/support.py`.
