# Dotfiles


## Install

1. Step - clone
```sh
git clone https://github.com/tamasaya/dotfiles.git
```

2. Init toml
```sh
notepad "$HOME\.config\chezmoi\chezmoi.toml"
```

3. Insert into file you path - for example 
```sh
sourceDir = "C:/Users/User/repo/dotfiles"
```

| Task                 | Command               |
| ---------------------|-----------------------|
| Check status         | `chezmoi status`      |
| Apply changes        | `chezmoi apply`       |
| Check path           | `chezmoi source-path` |

## Skills

Skills deploy to `~/.agents/skills/`
