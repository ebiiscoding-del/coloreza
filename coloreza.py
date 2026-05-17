#!/usr/bin/env python3
"""
coloreza - Colored icons with uniform filenames for eza
https://github.com/ebiiscoding-del/coloreza
License: EUPL-1.2
"""
import sys
import re

WHITE = '\x1b[38;5;255m'
RESET = '\x1b[0m'

def get_icon_color(filename):
    filename = filename.strip().lower()
    ext_colors = {
        # JavaScript / TypeScript
        '.js':        '\x1b[38;5;220m',
        '.ts':        '\x1b[38;5;39m',
        '.jsx':       '\x1b[38;5;220m',
        '.tsx':       '\x1b[38;5;39m',
        '.mjs':       '\x1b[38;5;220m',
        # Web
        '.html':      '\x1b[38;5;208m',
        '.css':       '\x1b[38;5;171m',
        '.scss':      '\x1b[38;5;171m',
        '.sass':      '\x1b[38;5;171m',
        '.less':      '\x1b[38;5;171m',
        # Data / Config
        '.json':      '\x1b[38;5;196m',
        '.yaml':      '\x1b[38;5;226m',
        '.yml':       '\x1b[38;5;226m',
        '.toml':      '\x1b[38;5;226m',
        '.xml':       '\x1b[38;5;208m',
        '.env':       '\x1b[38;5;196m',
        '.lock':      '\x1b[38;5;242m',
        # Docs
        '.md':        '\x1b[38;5;117m',
        '.txt':       '\x1b[38;5;117m',
        '.pdf':       '\x1b[38;5;196m',
        # Images
        '.png':       '\x1b[38;5;213m',
        '.jpg':       '\x1b[38;5;213m',
        '.jpeg':      '\x1b[38;5;213m',
        '.svg':       '\x1b[38;5;213m',
        '.gif':       '\x1b[38;5;213m',
        '.ico':       '\x1b[38;5;213m',
        # Scripts
        '.sh':        '\x1b[38;5;114m',
        '.zsh':       '\x1b[38;5;114m',
        '.bash':      '\x1b[38;5;114m',
        '.fish':      '\x1b[38;5;114m',
        # Python
        '.py':        '\x1b[38;5;226m',
        # Archives
        '.zip':       '\x1b[38;5;227m',
        '.tar':       '\x1b[38;5;227m',
        '.gz':        '\x1b[38;5;227m',
        '.rar':       '\x1b[38;5;227m',
        # Git
        '.gitignore': '\x1b[38;5;242m',
        '.gitconfig': '\x1b[38;5;242m',
    }
    for ext, color in ext_colors.items():
        if filename.endswith(ext):
            return color
    return '\x1b[38;5;141m'  # purple for dirs/unknown

for line in sys.stdin:
    line = line.rstrip('\r\n')

    def recolor(m):
        icon = m.group(1)
        filename = m.group(2)
        icon_color = get_icon_color(filename)
        return icon_color + icon + ' ' + RESET + WHITE + filename + RESET

    result = re.sub(
        r'(\x1b\[[0-9;]*m)(.) ([^\x1b]+)(\x1b\[0m)',
        lambda m: get_icon_color(m.group(3)) + m.group(2) + ' ' + RESET + WHITE + m.group(3) + RESET,
        line
    )
    print(result)
