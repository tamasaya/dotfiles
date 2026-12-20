# dotfiles

Личные настройки OpenCode для Windows. Chezmoi разворачивает конфигурацию, общие инструкции, два навыка и плагин RTK. Claude Code устанавливается отдельно. Его вход и ключи остаются на конкретном компьютере.

[Claude Code](#claude-code) · [OpenCode](#opencode) · [Новый ПК](#восстановление-на-новом-пк) · [Изменение настроек](#изменение-настроек) · [Навыки](#навыки) · [RTK](#rtk)

## Где что лежит

Источник настроек — рабочая папка Git, которую показывает `chezmoi source-path`. На этом ПК это `D:\Tamasya\dotfiles`. Chezmoi читает файлы с диска, включая изменения до коммита. Программы читают развёрнутые копии из домашней папки `$HOME`.

| В репозитории | После `chezmoi apply` |
| --- | --- |
| [dot_config/opencode/opencode.jsonc](dot_config/opencode/opencode.jsonc) | `~/.config/opencode/opencode.jsonc` |
| [dot_config/opencode/AGENTS.md.tmpl](dot_config/opencode/AGENTS.md.tmpl) и [общие правила](.chezmoitemplates/common-rules.md) | `~/.config/opencode/AGENTS.md` |
| [dot_agents/skills/](dot_agents/skills/) | `~/.agents/skills/` |
| [dot_config/opencode/plugins/](dot_config/opencode/plugins/) | `~/.config/opencode/plugins/` |

Корневой [AGENTS.md](AGENTS.md) относится к работе с самим `dotfiles`. Он, этот README и [архив навыков](cache/skills/) исключены из развёртывания через [.chezmoiignore](.chezmoiignore).

## Переменные окружения и ключи

Примеры рассчитаны на Windows PowerShell 5.1 и PowerShell 7. Выбери один способ входа для каждого клиента. Для Claude Code с ключом начни со [скрытого ввода](#прямой-ключ-anthropic-на-один-сеанс) или [файла `.env`](#вариант-с-файлом-env).

| Где работаешь | Что использовать |
| --- | --- |
| Claude Code с подпиской Claude | Вход через `/login` |
| Claude Code с прямым ключом Anthropic Console | `ANTHROPIC_API_KEY` |
| OpenCode с DeepSeek через TokenRouter | `TOKENROUTER_API_KEY` или сохранённый вход в TokenRouter |
| OpenCode с Claude через TokenWave | Для [запуска с ярлыка](#opencode-с-ярлыка-в-windows) сохрани `TOKENWAVE_API_KEY` в окружении сервера OpenCode |

`$env:ИМЯ` — переменная текущего процесса PowerShell. Запущенные из него программы наследуют её. Файл `.env` — обычный текст на диске. Ниже он читается явно. Значение переменной и строка в файле могут отличаться.

**Не вставляй ключ в текст команды, чат или Git.** В примерах со скрытым вводом вставляй его после приглашения `Read-Host`. Пользовательские переменные Windows и `.env` хранят значения открытым текстом. В обычной переписке достаточно сообщить, вернула ли проверка `True` или `False`. Если ключ уже попал в историю Git или был опубликован, [отзови и замени его](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository).

## Claude Code

Для команды `claude` нужен [Claude Code CLI](https://code.claude.com/docs/en/setup). Если он ещё не установлен, выполни `winget install Anthropic.ClaudeCode` и открой новый PowerShell.

### Вход по подписке

Запусти `claude` и введи `/login`. Выбери вход через аккаунт Claude. Для проверки введи `/status` внутри Claude Code.

### Прямой ключ Anthropic на один сеанс

Нужен ключ из [Anthropic Console](https://console.anthropic.com/). Вызовы с ним оплачиваются через API. При интерактивном запуске Claude Code может попросить подтвердить использование ключа вместо подписки. В режиме `claude -p` ключ используется без такого подтверждения.

Открой отдельное окно PowerShell и проверь, задан ли сторонний шлюз. Для прямого подключения оба должны быть `False`.

```powershell
[bool]$env:ANTHROPIC_BASE_URL
[bool]$env:ANTHROPIC_AUTH_TOKEN
```

Если флаг равен `True`, проверь, куда направляются запросы. Для прямого доступа можно убрать эти переопределения **только из текущего окна** командой `Remove-Item Env:ANTHROPIC_BASE_URL, Env:ANTHROPIC_AUTH_TOKEN -ErrorAction SilentlyContinue`. Также проверь раздел `env` в настройках Claude Code, если задавал шлюз там.

Введи ключ и запусти клиент из того же окна.

```powershell
$secret = Read-Host 'Ключ Anthropic' -AsSecureString
try {
    if ($secret.Length -eq 0) { throw 'Пустой ключ' }
    $env:ANTHROPIC_API_KEY = [System.Net.NetworkCredential]::new('', $secret).Password
} finally {
    $secret.Dispose()
}
[bool]$env:ANTHROPIC_API_KEY
claude
```

`True` означает, что переменная заполнена. Проверить способ входа можно через `/status` в Claude Code или `claude auth status --text` в PowerShell. После изменения переменной перезапусти клиент. Для временного доступа закрой окно после работы.

### Вариант с файлом .env

Этот вариант заменяет ручной ввод при каждом запуске. Создай локальный файл вне репозитория.

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\.claude" | Out-Null
$path = Join-Path $HOME '.claude\.env'
if (-not (Test-Path -LiteralPath $path)) {
    New-Item -ItemType File -Path $path | Out-Null
}
notepad.exe $path
```

В Блокноте сохрани файл под именем `.env` в UTF-8. Добавь одну строку по образцу, заменив правую часть своим ключом, без кавычек, пробелов и комментария. Проверь, что имя не стало `.env.txt`.

```dotenv
ANTHROPIC_API_KEY=YOUR_ANTHROPIC_API_KEY
```

В новом окне PowerShell загрузи только эту переменную и запусти Claude Code. Блок рассчитан на указанный выше простой формат. Остальные строки файла как команды не выполняются.

```powershell
& {
    if ($env:ANTHROPIC_BASE_URL -or $env:ANTHROPIC_AUTH_TOKEN) {
        throw 'Сначала проверь настройки шлюза Anthropic'
    }
    $path = Join-Path $HOME '.claude\.env'
    $lines = @(Get-Content -LiteralPath $path -Encoding UTF8 -ErrorAction Stop |
        Where-Object { $_ -cmatch '^ANTHROPIC_API_KEY=' })
    if ($lines.Count -ne 1) { throw 'Нужна одна строка ANTHROPIC_API_KEY=...' }
    $key = $lines[0].Substring('ANTHROPIC_API_KEY='.Length)
    if ($key -notmatch '^[A-Za-z0-9._-]+$' -or $key -eq 'YOUR_ANTHROPIC_API_KEY') {
        throw 'Проверь значение ключа в .env'
    }
    $env:ANTHROPIC_API_KEY = $key
    claude
}
```

### Как сохранить или удалить переменную Windows

Если хочешь запускать `claude` в новых терминалах без `.env`, после скрытого ввода и выхода из Claude Code сохрани значение на уровне текущего пользователя. Тогда оно будет доступно и другим новым процессам этого пользователя.

```powershell
if ($env:ANTHROPIC_API_KEY) {
    [Environment]::SetEnvironmentVariable('ANTHROPIC_API_KEY', $env:ANTHROPIC_API_KEY, 'User')
}
```

Полностью перезапусти терминал. Проверить наличие сохранённой переменной можно без вывода ключа.

```powershell
[bool][Environment]::GetEnvironmentVariable('ANTHROPIC_API_KEY', 'User')
```

Чтобы вернуться к подписке, удали эту переменную из профиля Windows и текущего окна, затем заново запусти `claude`. Файл `.env` останется на диске. Если он больше не нужен, удали его отдельно.

```powershell
[Environment]::SetEnvironmentVariable('ANTHROPIC_API_KEY', $null, 'User')
Remove-Item Env:ANTHROPIC_API_KEY -ErrorAction SilentlyContinue
```

### Если ключ выдал посредник

Для [шлюза Claude Code](https://code.claude.com/docs/en/llm-gateway) бери адрес и схему входа из инструкции посредника. `ANTHROPIC_BASE_URL` задаёт адрес, `ANTHROPIC_AUTH_TOKEN` передаётся как Bearer-токен. Ключ посредника и прямой ключ Anthropic храни отдельно. Не подставляй адрес OpenCode с суффиксом `/v1` в Claude Code без подтверждения провайдера.

Справка по [переменным Claude Code](https://code.claude.com/docs/en/env-vars), [выбору авторизации](https://code.claude.com/docs/en/authentication) и [областям действия переменных PowerShell](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_environment_variables?view=powershell-5.1).

## OpenCode

В [конфигурации](dot_config/opencode/opencode.jsonc) есть два независимых подключения. В OpenCode 2 поддерживаются [параметры обоих форматов](https://opencode.ai/docs/migrate-v1/), поэтому имена разделов различаются.

| Провайдер | Раздел | Модели в конфиге |
| --- | --- | --- |
| TokenRouterTest | `providers.tokenrouter` | `tokenrouter/deepseek/deepseek-v4.1-flash-1214-free` |
| TokenWave | `provider.tokenwave` | Основная `tokenwave/claude-sonnet-5`, вспомогательная `tokenwave/claude-haiku-5-5` |

Это идентификаторы из файла. Доступ зависит от ключа провайдера. Для смены модели в текущем чате открой `/models`. Выбор в текущей сессии может отличаться от значения по умолчанию.

### TokenRouter

Конфиг уже указывает имя `TOKENROUTER_API_KEY` для `https://api.tokenrouter.com/v1`. Если ключ сохранён в переменных пользователя Windows, в новом терминале проверь его наличие.

```powershell
[bool][Environment]::GetEnvironmentVariable('TOKENROUTER_API_KEY', 'User')
[bool]$env:TOKENROUTER_API_KEY
```

Если первая проверка вернула `True`, а вторая `False`, полностью перезапусти терминал. Если ключа в Windows нет, можно выполнить `opencode auth login tokenrouter` и ввести ключ в запрос OpenCode. Сохранённый вход имеет приоритет над переменной.

Если запускаешь OpenCode с ярлыка и используешь переменную TokenRouter, передай её фоновому серверу один раз. Заверши задачи и закрой приложение. Значение сохранится в локальном `service.json`, который должен оставаться вне Git. Если DeepSeek уже работает, пропусти этот шаг.

```powershell
if ($env:TOKENROUTER_API_KEY) {
    opencode service set env TOKENROUTER_API_KEY "$env:TOKENROUTER_API_KEY"
}
```

### TokenWave

В [конфиге OpenCode](dot_config/opencode/opencode.jsonc) проверь блок `provider.tokenwave.options`. В `apiKey` должна быть точная ссылка на переменную, включая фигурные скобки и без пробелов внутри.

```json
{
  "baseURL": "https://tokenwave.ru/v1",
  "apiKey": "{env:TOKENWAVE_API_KEY}"
}
```

Chezmoi переносит только эту ссылку. Если она уже есть в обеих копиях, повторять `chezmoi apply` не нужно. Сам ключ TokenWave укажи на каждом ПК локально. Для запуска с ярлыка и для разового запуска из терминала выбери один из способов ниже.

#### OpenCode с ярлыка в Windows

**Одной команды `$env:TOKENWAVE_API_KEY = ...` недостаточно.** Она действует в текущем PowerShell и его дочерних процессах. Запущенное с ярлыка приложение подключается к фоновому серверу. Серверу нужна своя переменная.

1. Заверши активные задачи и полностью закрой OpenCode. Изменение окружения останавливает фоновый сервер.
2. Выполни блок целиком в PowerShell. Если в этом окне ты уже вводил ключ, блок использует его. Иначе вставь только ключ в скрытом приглашении, без кавычек и слова `Bearer`.

```powershell
& {
    $key = $env:TOKENWAVE_API_KEY
    if ([string]::IsNullOrWhiteSpace($key)) {
        $secret = Read-Host 'Ключ TokenWave' -AsSecureString
        try {
            $key = [System.Net.NetworkCredential]::new('', $secret).Password
        } finally {
            $secret.Dispose()
        }
    }
    $key = ([string]$key).Trim()
    if (!$key -or $key -match '\s|["'']') { throw 'Проверь ключ TokenWave' }
    opencode service set env TOKENWAVE_API_KEY "$key" | Out-Null
    if ($LASTEXITCODE -ne 0) { throw 'OpenCode не сохранил переменную' }
    $path = Join-Path $HOME '.config\opencode\service.json'
    try {
        $settings = Get-Content -LiteralPath $path -Raw -ErrorAction Stop |
            ConvertFrom-Json -ErrorAction Stop
    } catch {
        throw 'Не удалось проверить локальные настройки сервера'
    }
    $settings.env.TOKENWAVE_API_KEY -ceq $key
}
```

3. Последняя строка `True` означает, что в локальных настройках сервера сохранено введённое значение. Открой OpenCode с ярлыка и выбери Claude у **TokenWave** через `/models`. Только ответ на запрос подтверждает, что провайдер принял ключ. Запрос может расходовать баланс.

Команда `opencode service set env` передаёт значение в аргументах локального процесса. Сервер хранит его открытым текстом в `~/.config/opencode/service.json`. Не добавляй этот файл в chezmoi или Git и не публикуй его содержимое. Для удаления переменной из сервиса выполни `opencode service unset env TOKENWAVE_API_KEY`.

#### Если появилась ошибка Invalid API key

В Windows с OpenCode 2.5.1 можно проверить наличие переменной отдельно в PowerShell и в локальных настройках сервера. Проверка не показывает ключ.

```powershell
[bool]$env:TOKENWAVE_API_KEY
& {
    $path = Join-Path $HOME '.config\opencode\service.json'
    if (!(Test-Path -LiteralPath $path)) { return $false }
    try {
        [bool](Get-Content -LiteralPath $path -Raw -ErrorAction Stop |
            ConvertFrom-Json -ErrorAction Stop).env.TOKENWAVE_API_KEY
    } catch {
        throw 'Не удалось прочитать локальные настройки сервера'
    }
}
```

- Если второе значение `False`, выполни [блок для ярлыка](#opencode-с-ярлыка-в-windows). В новом окне PowerShell первое значение может быть `False` даже при рабочем OpenCode.
- Если второе значение `True`, полностью перезапусти приложение. При повторной ошибке проверь, что используешь локальный сервер, выбран именно TokenWave, а ключ активен и адрес `https://tokenwave.ru/v1` совпадает с адресом провайдера. Для замены запусти блок в окне без старого значения `$env:TOKENWAVE_API_KEY`.

#### Разовый запуск из PowerShell

Если не хочешь сохранять ключ в настройках сервера, вместо блока для ярлыка выполни команды ниже. `--standalone` запускает отдельный сервер из текущего окна. После работы закрой это окно.

```powershell
$secret = Read-Host 'Ключ TokenWave' -AsSecureString
try {
    if ($secret.Length -eq 0) { throw 'Пустой ключ' }
    $env:TOKENWAVE_API_KEY = [System.Net.NetworkCredential]::new('', $secret).Password.Trim()
} finally {
    $secret.Dispose()
}
opencode --standalone
```

Подробнее об [окружении сервера OpenCode](https://opencode.ai/docs/cli/providers/#environment) и [переменных PowerShell](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_environment_variables?view=powershell-5.1).

## Восстановление на новом ПК

Установи Git, chezmoi, OpenCode 2 и при необходимости RTK. Для приватного репозитория нужен доступ к GitHub. На этом компьютере `sourceDir` задан в `~/.config/chezmoi/chezmoi.toml`. На новом можно оставить стандартный путь.

Эти команды предназначены для первого запуска на новом ПК. Проверь список целей и изменения перед применением. Показывай полный diff только для файлов без секретов.

```powershell
chezmoi init https://github.com/tamasaya/dotfiles.git
chezmoi source-path
chezmoi managed --include files
chezmoi --no-pager diff
chezmoi --no-pager apply --dry-run --verbose
```

Если всё верно, выполни `chezmoi apply`. Затем настрой нужные ключи на этом компьютере и проверь `/models`. На новый ПК попадёт только версия, отправленная на GitHub.

## Изменение настроек

1. Открой папку, которую показывает `chezmoi source-path`. Измени исходники в ней. Общие правила редактируй в [common-rules.md](.chezmoitemplates/common-rules.md).
2. Проверь `chezmoi status` и `chezmoi --no-pager diff`. Минус показывает удаляемый текст в домашней папке, плюс — новую версию из репозитория с учётом шаблонов.
3. После проверки выполни `chezmoi apply` и `opencode reload`. Чтобы обновить только конфигурацию OpenCode, используй команды ниже.

```powershell
chezmoi --no-pager apply --dry-run --verbose "$HOME\.config\opencode\opencode.jsonc"
chezmoi apply "$HOME\.config\opencode\opencode.jsonc"
opencode reload
chezmoi status
```

Если обычный файл исправлен в домашней папке, сначала проверь его на секреты. `chezmoi add --secrets=error "$HOME\.config\opencode\opencode.jsonc"` скопирует его **в репозиторий**. Для `AGENTS.md` правь шаблон и общие правила. Перед коммитом проверь `git status` и содержимое выбранных файлов. Git commit и push выполняй отдельно.

## Навыки

На новом ПК из этого репозитория устанавливаются два навыка. OpenCode [определяет идентификатор по имени папки](https://opencode.ai/docs/skills/#ids). Можно описать задачу своими словами или указать навык через `@`.

| Вызов в OpenCode | Назначение |
| --- | --- |
| [`@create-character-photo`](dot_agents/skills/create-character-photo/SKILL.md) | Собирает описание героя и готовит текст для листа персонажа в трёх ракурсах. [Примеры](dot_agents/skills/create-character-photo/references/examples/) |
| [`@create-video-kling-4.5`](dot_agents/skills/create-video-kling-4.5/SKILL.md) | Готовит промпт для Kling 4.5. В комплекте [справочники](dot_agents/skills/create-video-kling-4.5/references/), [примеры](dot_agents/skills/create-video-kling-4.5/assets/) и [проверка промпта на Python 3](dot_agents/skills/create-video-kling-4.5/scripts/check_prompt.py) |

В `cache/skills/` хранятся ещё восемь навыков. Их наличие в архиве не подключает их к Kling. Для активации перенеси нужную папку в `dot_agents/skills/`, проверь изменения и примени их. Повторный `chezmoi add` для исходника не нужен. При переносе обратно в архив старая копия в `~/.agents/skills/` может сохраниться, поэтому список на конкретном ПК иногда длиннее.

```powershell
chezmoi --no-pager diff "$HOME\.agents\skills"
chezmoi apply "$HOME\.agents\skills"
opencode reload
```

## RTK

[Плагин RTK 1.3.0](https://github.com/rtk-ai/rtk/blob/v1.3.0/hooks/opencode/README.md) сокращает вывод поддерживаемых команд терминала. Для установки утилиты на новом ПК выполни `winget install rtk-ai.rtk`, открой новый терминал и перезапусти OpenCode. Плагин уже входит в репозиторий.

Попроси OpenCode выполнить `git status` в проекте, затем запусти в той же папке `rtk gain --project`. Общая статистика доступна через `rtk gain`. Переписка, встроенное чтение файлов и загрузка навыков сами по себе статистику RTK не пополняют. Для полного вывода команды используй `rtk bypass git status`.

Для совместимости с RTK сохраняй `opencode.jsonc` в формате JSON без комментариев и завершающих запятых.
