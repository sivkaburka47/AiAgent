# GitHub

REST API GitHub (`api.github.com`) с версионированными заголовками. Без
`GITHUB_TOKEN` — чтение публичных репозиториев, лимит 60 запросов в час;
при его исчерпании инструмент скажет, когда лимит обновится.

Инструменты: поиск репозиториев, чтение файла или каталога, список коммитов,
список issues, issue с комментариями, создание issue, списки и создание pull
request'ов, мерж PR, создание ветки и коммит одного текстового файла
(всё записывающее — только с токеном; бинарные файлы и многофайловые атомарные
коммиты не поддерживаются). Когда `repo` не указан, используется
`GITHUB_DEFAULT_REPO`.

Переменные: `GITHUB_TOKEN?` (запись и лимиты), `GITHUB_DEFAULT_REPO?`
(репозиторий по умолчанию).

```sh
python -m skills.github search "litellm gateway"
python -m skills.github file README.md
python -m skills.github commits --repo python/cpython --limit 5
python -m skills.github issue 3
```
