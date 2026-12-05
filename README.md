# 🗂️ Bulk File Renamer

Rename **hundreds of files at once** from the command line — safely. It shows a dry-run preview by default and only touches your files when you add `--apply`. It never overwrites existing files.

![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)
![License](https://img.shields.io/badge/license-MIT-green)

## 🚀 Examples

```bash
# Preview: number all photos and add a prefix
python rename.py ./photos --prefix "holiday-" --number

# Actually do it
python rename.py ./photos --prefix "holiday-" --number --apply

# Rename drafts to finals
python rename.py ./docs --replace "draft" "final" --apply

# Clean up messy names: lowercase + dashes, JPG only
python rename.py ./images --lower --spaces-dashes --ext .jpg --apply
```

## ✨ Options

| Flag | What it does |
|---|---|
| `--prefix TEXT` | Add text before every name |
| `--suffix TEXT` | Add text after every name (before the extension) |
| `--replace OLD NEW` | Find & replace text in names |
| `--number` | Add sequential numbers (`001-`, `002-`, …) |
| `--digits N` | Number padding (default 3) |
| `--lower` | Lowercase names and extensions |
| `--spaces-dashes` | Spaces and underscores become dashes |
| `--ext .jpg` | Only process one extension |
| `--apply` | Actually rename — **without it, nothing changes (dry run)** |

## 🛡️ Safety first

- **Dry-run by default** — you always see the full plan before anything happens
- **No overwrites** — if the target name already exists, that file is skipped and reported
- Standard library only, works on Windows / macOS / Linux

## 📄 License

MIT — free to use anywhere. A star ⭐ is appreciated if it saved you a boring afternoon!
