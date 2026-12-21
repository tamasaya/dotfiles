# Dotfiles

Initialize and apply from GitHub (or use `chezmoi init --source-path . --apply` from a local checkout):

```sh
chezmoi init --apply https://github.com/tamasaya/dotfiles.git
```

| Task                 | Command           | Notes                                           |
| -------------------- | ----------------- | ----------------------------------------------- |
| Preview changes      | `chezmoi diff`    | Shows pending changes without modifying `$HOME` |
| List managed files   | `chezmoi managed` | Verifies deployed target paths                  |
| Update from upstream | `chezmoi update`  | Pulls and applies the latest repository state   |
| Remove managed files | `chezmoi destroy` | Rolls back chezmoi-managed targets              |

## Skills

Skills deploy to `~/.agents/skills/`
