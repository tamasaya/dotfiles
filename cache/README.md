# Кэш навыков

Здесь хранятся навыки, которые временно не нужны в `~/.agents/skills`. Chezmoi не копирует эту папку.

## Как использовать

Вернуть навык в активные:

```powershell
# из корня репозитория
Move-Item cache/skills/<имя-навыка> dot_agents/skills/<имя-навыка>
chezmoi add "$HOME\.agents\skills\<имя-навыка>" --follow
chezmoi apply "$HOME\.agents\skills\<имя-навыка>"
```

Удалить навык из кэша:

```powershell
Remove-Item -Recurse cache/skills/<имя-навыка>
```

## Текущие навыки в кэше

- `anime-animation-production` — рисованная анимация
- `character-design-continuity` — дизайн персонажа и лист ракурсов
- `happydirector-v1` — сцены HappyWan
- `higgsfield-video-prompt` — видеопромпты для Higgsfield
- `performance-direction` — постановка эмоций и мимики
- `shotcaller-v2` — промпты Seedance 2.0/2.5
- `sound-design-foley` — звуковой дизайн
- `tig-acting-task` — актёрская задача (Tigran)

Файл `generative-media-skills.LICENSE.txt` — лицензия MIT для навыков, адаптированных из generative-media-skills.
