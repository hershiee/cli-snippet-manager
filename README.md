# 🗂️ CLI Code Snippet Manager

A personal offline code snippet manager built in Python.
Save, tag, search, and copy your favorite code snippets —
like GitHub Gist, but in your terminal!

---

## 💡 What it does

Ever copy-paste the same code again and again? This tool lets you:
- **Save** any code snippet with a title, language, and tags
- **Search** across title, tags, language, and code body
- **View** any snippet with full code display
- **Delete** snippets you no longer need
- **Stats** — see your collection breakdown by language

---

## 🏗️ Project Structure
```
snippet_manager/
│
├── models/
│   └── snippet.py         ← Snippet data model (OOP)
├── manager/
│   └── snippet_manager.py ← Business logic (CRUD + JSON)
├── cli.py                 ← CLI commands (argparse)
├── main.py                ← Entry point
└── .gitignore
```

---

## ⚙️ How to Run
```bash
# Clone the project
git clone <your-repo-url>
cd snippet_manager

# Run it!
python main.py --help
```

No external libraries needed — pure Python! 🐍

---

## 🛠️ Commands

| Command | What it does |
|---|---|
| `python main.py add` | Add a new snippet interactively |
| `python main.py list` | List all snippets |
| `python main.py list --lang python` | Filter by language |
| `python main.py search "keyword"` | Search snippets |
| `python main.py view <id>` | View full code |
| `python main.py delete <id>` | Delete a snippet |
| `python main.py stats` | Show collection stats |

---

## 🧠 Concepts I Used

| Concept | Where |
|---|---|
| OOP — Classes | `Snippet`, `SnippetManager` |
| `@classmethod` | `Snippet.from_dict()` |
| JSON File I/O | `_load()`, `_save()` |
| argparse CLI | `cli.py` |
| List comprehensions | `search()`, `list_all()` |
| Error handling | `try/except` in `_load()` |
| Separation of concerns | models / manager / cli / main |

---

## 💾 Data Storage

Snippets are saved automatically here:
```
C:/Users/YourName/.snippet_manager/snippets.json
```

---

## 👩‍💻 Author

**Harshita Gupta**  
Built as a portfolio project to demonstrate real-world Python skills.