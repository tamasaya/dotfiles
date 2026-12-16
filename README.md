# dotfiles

Личные настройки для Windows. Chezmoi разворачивает настройки OpenCode, общие правила, пять творческих навыков и плагин RTK. Проверено на OpenCode 2.5.1.

| В репозитории | На компьютере |
| --- | --- |
| `dot_config/opencode/opencode.jsonc` | `~/.config/opencode/opencode.jsonc` |
| `dot_config/opencode/AGENTS.md.tmpl` | `~/.config/opencode/AGENTS.md` |
| `dot_agents/skills/` | `~/.agents/skills/` |
| `dot_config/opencode/plugins/rtk.ts` | `~/.config/opencode/plugins/rtk.ts` |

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

Открой `opencode`, введи `/models` и выбери **DeepSeek V4.1 Flash Free** у провайдера **TokenRouterTest**. Привычный бесплатный DeepSeek от OpenCode остаётся доступен отдельно.

- В OpenCode модель называется `tokenrouter/deepseek/deepseek-v4.1-flash-1214-free`.
- На [TokenRouter](https://www.tokenrouter.com/models/deepseek/deepseek-v4.1-flash-1214-free/) уходит идентификатор `deepseek/deepseek-v4.1-flash-1214-free`.
- Адрес API — `https://api.tokenrouter.com/v1`. При выборе этой модели содержимое запросов получает TokenRouter.

## Правила для агентов

Корневой [AGENTS.md](AGENTS.md) описывает работу с этим репозиторием. Он остаётся в Git. Общие правила для всех проектов OpenCode редактируй в [common-rules.md](.chezmoitemplates/common-rules.md). [Шаблон OpenCode](dot_config/opencode/AGENTS.md.tmpl) подключает их при развёртывании. Команды ниже позволяют проверить и обновить только правила OpenCode в PowerShell.

```powershell
chezmoi --no-pager diff "$HOME\.config\opencode\AGENTS.md"
chezmoi apply "$HOME\.config\opencode\AGENTS.md"
chezmoi status
```

[OpenCode объединяет общие и проектные инструкции](https://opencode.ai/docs/instructions/). В новом проекте его особенности опиши в собственном `AGENTS.md`. Общие правила уже действуют.

[Навыки](https://opencode.ai/docs/skills/) подключаются по задаче. Модель видит описания доступных навыков и может загрузить нужную инструкцию сама. Для явного вызова введи `@имя-навыка` в запросе. В общих правилах агенту поручено один раз сообщать о каждом использованном навыке в рамках задачи.

## Навыки для работы с видео

Храни исходники в `dot_agents/skills/<имя>/SKILL.md`. Chezmoi разворачивает их в `~/.agents/skills/`. Это общий каталог. Его видят OpenCode и другие клиенты с поддержкой этого пути.

| Вызов в OpenCode | Задача |
| --- | --- |
| `@character-design-continuity` | Внешность, ракурсы, постоянство деталей между планами |
| `@performance-direction` | Намерение, взгляд, мимика, дыхание и реакция слушателя |
| `@anime-animation-production` | Рисованная анимация, ключевые позы и ритм |
| `@sound-design-foley` | Шумы, акустика и тишина по времени |
| `@higgsfield-video-prompt` | Готовый видеопромпт для ручной вставки, проверка тайминга |

В обычной беседе опиши задачу своими словами. Если важен конкретный навык, укажи его через `@`. Навыки готовят текст. Они не отправляют запросы в Higgsfield. Для экономии контекста подробные выдержки на английском вынесены в `references/guide.md` у каждого навыка.

Это русские адаптации пяти разделов [generative-media-skills](https://github.com/calesthio/generative-media-skills/tree/8c85352d5d75d4dcbe58480bd138e37b9742bab1/skills/production) с [лицензией MIT](dot_agents/skills/generative-media-skills.LICENSE.txt). Для пятого за основу взят `storyboard-previsualization` и учтено [руководство Higgsfield](https://higgsfield.ai/enterprise-help-center/platform/prompting).

Чтобы добавить ещё один навык, положи его папку с файлом `SKILL.md` рядом с остальными. Проверь, что в начале файла есть поля `name` и `description`. Просмотри скрипты и требования стороннего навыка перед использованием. Если редактируешь исходники в репозитории, команда `chezmoi add` не нужна.

```powershell
chezmoi --no-pager diff "$HOME\.agents\skills"
chezmoi apply "$HOME\.agents\skills"
opencode reload
```

## Экономия контекста

В репозитории сохранён [плагин RTK 1.3.0](https://github.com/rtk-ai/rtk/blob/v1.3.0/hooks/opencode/rtk.ts) с [лицензией Apache 2.0](dot_config/opencode/plugins/rtk.LICENSE.txt). На новом ПК установи RTK командой `winget install rtk-ai.rtk` и открой новый терминал. После применения настроек перезапусти OpenCode. Повторная установка хука через `rtk init` не нужна.

RTK сокращает вывод поддерживаемых команд терминала. Он не меняет размер контекста модели. Для проверки попроси агента выполнить `git status`, затем посмотри оценку через `rtk gain --project` в этом репозитории. Общая статистика `rtk gain` включает и другие клиенты. Чтобы увидеть полный вывод команды, используй `rtk bypass git status`.

Для совместимости с RTK в `opencode.jsonc` используй обычный JSON без завершающих запятых. Чтобы на время отключить перехват, запусти отдельный экземпляр командой `$env:RTK_DISABLED='1'; opencode --standalone` в новом окне PowerShell и закрой это окно после проверки.

## Изменение настроек

1. Открой `dot_config/opencode/opencode.jsonc` в репозитории. Измени настройки и сохрани файл без ключей.
2. Выполни `chezmoi diff`. Если изменения ожидаемые, запусти `chezmoi apply` и `opencode reload`.
3. В папке репозитория проверь `git status` и содержимое файлов перед коммитом. Чтобы версия стала доступна на другом ПК, сделай коммит и отправь его на GitHub.

Если редактировал рабочий файл в домашней папке, сначала проверь его на секреты. Команда `chezmoi add --secrets=error "$HOME\.config\opencode\opencode.jsonc"` обновит его копию в репозитории. Просмотр изменений перед коммитом всё равно нужен.
