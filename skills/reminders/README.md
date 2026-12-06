# Напоминания

Инструменты `create_reminder`, `list_reminders`, `cancel_reminder`. Хранятся в
общей SQLite-базе (таблица `skill_reminders`, время в UTC) рядом с сессиями
и фактами. Разовые («завтра в 18:00») и повторяющиеся («каждый будний день
в 9:00» — `--every day --weekdays 1,2,3,4,5 --until 2027-01-31`).

Доставкой занимается `ReminderScheduler` — фоновая задача, которая раз в
5 секунд забирает наступившие напоминания. Он запускается внутри CLI и
Telegram-бота; атомарный «забор» из базы не даёт отправить одно напоминание
дважды, даже если запущены оба интерфейса. Куда доставлять — во все доступные
каналы сразу: текстом в чат (консоль CLI), в Telegram, если заданы
`TELEGRAM_BOT_TOKEN` и числовой `ASSISTANT_OWNER_ID`, и на Windows
всплывающим уведомлением (toast) через PowerShell (WinRT), без pip.
Напоминание считается доставленным, когда сработал хотя бы один канал;
если не сработал ни один, оно остаётся в базе и повторится при следующей
проверке. Пропущенные приходят при ближайшей проверке с пометкой.

Переменные: `TELEGRAM_BOT_TOKEN?` — для доставки в Telegram.

## Служба планировщика Windows

`python -m skills.reminders service --install` создаёт задачу `AiAgentReminders`,
которая раз в минуту запускает `pythonw -m skills.reminders check` — без
cmd-обёртки (cmd-файл в интерактивном сеансе открывает видимое окно, а опции
«скрытое окно» у задачи планировщика нет), поэтому проверка проходит незаметно,
а напоминания приходят даже при закрытом CLI. `service --uninstall` удаляет
задачу.

```sh
python -m skills.reminders add "позвонить в деканат" --at "2026-12-08T10:00"
python -m skills.reminders add "выключить чайник" --in-seconds 90
python -m skills.reminders add "таблетки" --at 09:00 --every day --until 2027-01-31
python -m skills.reminders list --all
python -m skills.reminders cancel 3
```
