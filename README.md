# dotfiles

Личные настройки для Windows. Сейчас chezmoi управляет одним файлом OpenCode 2.5.1.

| В репозитории | На компьютере |
| --- | --- |
| `dot_config/opencode/opencode.jsonc` | `~/.config/opencode/opencode.jsonc` |

## Восстановление на новом ПК

Установи Git, chezmoi и OpenCode 2. Для клонирования нужен доступ к приватному репозиторию GitHub. В PowerShell на новом ПК выполни команды по очереди.

```powershell
chezmoi init https://github.com/tamasaya/dotfiles.git
chezmoi source-path
chezmoi diff
chezmoi apply --dry-run --verbose
```

Первая команда скачивает сохранённую на GitHub версию. Вторая показывает, где лежит репозиторий. На этом ПК путь `D:\Tamasya\dotfiles` задан локально через `sourceDir` в `~/.config/chezmoi/chezmoi.toml`. На новом ПК можно оставить стандартный путь.

Проверь предлагаемые изменения. Если всё верно, выполни `chezmoi apply`.

## Подключение TokenRouter

В PowerShell запусти `opencode auth login tokenrouter`. Вставь ключ в запрос OpenCode. Программа сохранит его в локальной базе. Повтори вход на каждом новом ПК. Ключ, базу, журналы и файлы авторизации храни вне Git.

Открой `opencode`, введи `/models` и выбери **DeepSeek V4.1 Flash 1214 Free (TokenRouter)**. Привычный бесплатный DeepSeek от OpenCode остаётся доступен отдельно.

- В OpenCode модель называется `tokenrouter/deepseek-flash-free`.
- На [TokenRouter](https://www.tokenrouter.com/models/deepseek/deepseek-v4.1-flash-1214-free/) уходит идентификатор `deepseek/deepseek-v4.1-flash-1214-free`.
- Адрес API — `https://api.tokenrouter.com/v1`. При выборе этой модели содержимое запросов получает TokenRouter.

## Изменение настроек

1. Открой `dot_config/opencode/opencode.jsonc` в репозитории. Измени настройки и сохрани файл без ключей.
2. Выполни `chezmoi diff`. Если изменения ожидаемые, запусти `chezmoi apply` и `opencode reload`.
3. В папке репозитория проверь `git status` и содержимое файлов перед коммитом. Чтобы версия стала доступна на другом ПК, сделай коммит и отправь его на GitHub.

Если редактировал рабочий файл в домашней папке, сначала проверь его на секреты. Команда `chezmoi add --secrets=error "$HOME\.config\opencode\opencode.jsonc"` обновит его копию в репозитории. Просмотр изменений перед коммитом всё равно нужен.
