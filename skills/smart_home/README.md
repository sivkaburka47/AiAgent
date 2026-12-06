# Умный дом Яндекса

Инструменты: `smart_home_devices` (устройства с комнатами, датчиками и
состояниями), `smart_home_control` (вкл/выкл, яркость, температура и другие
возможности), `smart_home_control_room` (комната целиком — «включи свет
на кухне», фильтр по виду: свет, розетки и т.д.), `smart_home_scenarios`
и `smart_home_run_scenario`.

Пользовательский IoT API `https://api.iot.yandex.net/v1.0` (`/user/info`,
`/devices/actions`, `/scenarios/{id}/actions`). Нужен OAuth-токен с правами
`iot:view` и `iot:control`: устройство меняется по-настоящему, поэтому модели
инструмент предписывает называть устройство и состояние до вызова.

Переменные: `YANDEX_IOT_TOKEN?` — без него инструменты не регистрируются.

## Как получить YANDEX_IOT_TOKEN

1. Создайте приложение на <https://oauth.yandex.ru/client/new>: платформа
   **«Веб-сервисы»**, Redirect URI `https://oauth.yandex.ru/verification_code`.
2. В доступах отметьте **«Умный дом»** (`iot:view`, `iot:control`) — доступны
   после включения в [Дом с Алисой](https://dialogs.yandex.ru/developer/)
   хотя бы тестового устройства.
3. Впишите `YANDEX_CLIENT_ID=<client_id>` в `.env` и выполните
   `python -m skills.smart_home auth --client-id <client_id>` — откроется
   страница входа. Скопируйте `access_token` из адресной строки после
   подтверждения.
4. Добавьте в `.env` строку `YANDEX_IOT_TOKEN=<токен>`. Готово — инструменты
   появятся у агента при следующем запуске.

```sh
python -m skills.smart_home devices
python -m skills.smart_home set "лампа" true
python -m skills.smart_home room "кухня" true --kind light
python -m skills.smart_home set "лампа" 70 --capability brightness
python -m skills.smart_home run "Вечерний свет"
```
