# coloreza 🎨

> Colored icons by file type with clean white filenames for [eza](https://github.com/eza-community/eza)

By default, eza colors both the icon and filename the same color. **coloreza** wraps eza to give each icon its own file-type color while keeping filenames a clean, uniform white.

## ✨ Features

- 🎨 Icons colored by file type (`.js` yellow, `.ts` blue, `.json` red, `.css` violet...)
- 🤍 Filenames always clean white
- 🌳 Tree view with depth control
- 📁 Directories grouped first
- ⚡ Lightweight Python wrapper — no dependencies

## 📦 Requirements

- [eza](https://github.com/eza-community/eza) (`brew install eza`) — the modern `ls` replacement that powers coloreza
- Python 3
- A [Nerd Font](https://www.nerdfonts.com/) for icons

## 🚀 Quick Install

```bash
curl -fsSL https://raw.githubusercontent.com/ebiiscoding-del/coloreza/main/install.sh | bash
source ~/.zshrc
```

## 🔧 Manual Install

```bash
# 1. Copy the script
cp coloreza.py ~/.coloreza.py
chmod +x ~/.coloreza.py

# 2. Add to your ~/.zshrc
function ls() {
  script -q /dev/null eza -TL 5 --icons --color=always --group-directories-first "$@" | python3 ~/.coloreza.py
}

# 3. Apply
source ~/.zshrc
```

## 🎨 Icon Color Map

| Extension | Color |
|-----------|-------|
| `.js` `.jsx` | Yellow |
| `.ts` `.tsx` | Blue |
| `.html` | Orange |
| `.css` `.scss` | Violet |
| `.json` | Red |
| `.yaml` `.yml` | Yellow |
| `.md` `.txt` | Light blue |
| `.py` | Yellow |
| `.sh` `.zsh` | Green |
| `.png` `.jpg` `.svg` | Pink |
| `.zip` `.tar` | Gold |
| `.env` | Red |
| `.gitignore` | Grey |
| Directories | Purple |

## 🙏 Credits

coloreza is built on top of [eza](https://github.com/eza-community/eza) — a modern, maintained replacement for `ls` by the [eza community](https://github.com/eza-community). Without eza's incredible work on file listing, icons, and color support, coloreza wouldn't exist.

- **eza** → [github.com/eza-community/eza](https://github.com/eza-community/eza) — Licensed under EUPL-1.2
- **Nerd Fonts** → [nerdfonts.com](https://www.nerdfonts.com/) — Required for icons to render

> coloreza is an independent wrapper and is not affiliated with or endorsed by the eza project.

## 🤝 Contributing

PRs welcome! Feel free to add more file type colors or improve the icon detection.

## 📄 License

MIT © [Ebinezar Dhanaraj](https://github.com/ebiiscoding-del)
