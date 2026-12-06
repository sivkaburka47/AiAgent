# Личный календарь Google

Инструменты: `calendar_list_events` (диапазон), `calendar_search_events` (поиск
по словам), `calendar_create_event`, `calendar_update_event`,
`calendar_delete_event`.

OAuth «Desktop app» на стандартной библиотеке: браузер открывается сам, код
подтверждения приходит на локальный `http://127.0.0.1:<порт>`, токены сохраняются
в `docker-data/google-token.json` (каталог игнорируется Git). Права — только на
события календаря (`calendar.events`). Access-токен обновляется по refresh-токену
автоматически. Время — местное; дата без времени — событие на весь день; без
`end` событие длится час.

Переменные: `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET` — без них инструменты
календаря не регистрируются.

## Как получить GOOGLE_CLIENT_ID и GOOGLE_CLIENT_SECRET

1. Откройте <https://console.cloud.google.com/> и создайте проект (например,
   `personal-assistant`) — либо выберите существующий.
2. Меню → **APIs & Services → Library** → найдите **Google Calendar API** → **Enable**.
3. **APIs & Services → OAuth consent screen** (в новом интерфейсе — **Clients →
   Configure consent screen**): тип **External**; имя приложения, вашу почту;
   при желании добавьте себя в **Test users**. Scope добавлять не нужно — его
   запрашивает сам клиент.
4. **APIs & Services → Credentials → Create credentials → OAuth client ID**:
   тип **Desktop app**. Скопируйте **Client ID** и **Client secret**.
5. Впишите их в `.env`:
   ```
   GOOGLE_CLIENT_ID=1234-abc.apps.googleusercontent.com
   GOOGLE_CLIENT_SECRET=GOCSPX-...
   ```
6. Выполните `python -m skills.calendar auth`, войдите своим Google-аккаунтом
   и разрешите доступ к событиям. Готово — инструменты календаря появятся
   у агента при следующем запуске.

Пока приложение в статусе **Testing**, refresh-токен живёт 7 дней: раз в неделю
повторяйте шаг 6, либо переведите приложение в **In production** (Google покажет
предупреждение «не проверено» — для личного использования это нормально).

```sh
python -m skills.calendar auth
python -m skills.calendar list 2026-12-08 2026-12-14
python -m skills.calendar search "дедлайн"
python -m skills.calendar create "Обед с Аней" --start 2026-12-09T13:00
```
