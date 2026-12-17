# Jarvis Core

A terminal assistant written from scratch in Python: tasks, undo, a learning log, countdowns and a daily plan, all saved between runs. Phase 1 of my own Jarvis (no AI yet).

## Example

```
jarvis> add finish binary search
Added task 1.
jarvis> countdown AIO 2027-08-20
Counting down to AIO, sir.
jarvis> plan
Here's your plan, sir.
1 task left:
- finish binary search
AIO in 246 days.
```

## Commands

| Command | What it does |
|---|---|
| `add <text>` | Add a task |
| `tasks` | List tasks with [x] / [ ] |
| `done <number>` | Mark a task done |
| `undo` | Undo the last change to tasks |
| `log <text>` | Save a dated learning note |
| `logs` / `logs today` | Show all notes, or just today's |
| `countdown <name> <YYYY-MM-DD>` | Count down to a date |
| `plan` | Unfinished tasks plus countdowns |
| `help` | List commands |
| `quit` | Exit |

## How to run

```
python3 main.py
```

Run the tests:

```
python3 -m unittest
```

## Project structure

- `main.py`: the input loop
- `commands.py`: every command and the data lists
- `storage.py`: saving and loading JSON files
- `test_jarvis.py`: 9 unit tests (they run in a temporary folder, so real data is never touched)
- `data/`: your tasks, logs and countdowns. Not uploaded: it's in `.gitignore`

## What I learned

- **Splitting commands:** `split(maxsplit=1)` splits only at the first space, so `"add finish binary search"` becomes `["add", "finish binary search"]`. A one-word command gives a 1-item list, so I check `len(parts)` first. `rsplit` does the same from the right, which is how countdown names can have spaces.
- **Functions in a dictionary:** functions can be stored as dictionary values (no quotes, no brackets), so `commands[command](rest)` looks up the right function and runs it, instead of a long if/elif chain.
- **enumerate:** `enumerate(list, start=1)` gives each item's number and the item together.
- **Saving to files:** variables vanish when a program stops, but files stay. `os.makedirs(folder, exist_ok=True)` makes a folder without crashing if it already exists, and `os.path.exists(path)` checks a file exists. `open(path, "w")` writes (and replaces), `"r"` reads, and `with open(...) as f` closes the file automatically. `json.dump` writes Python data as JSON text and `json.load` reads it back.
- **The copy module:** `copy.deepcopy(tasks)` makes a real copy of the list and every dictionary inside it. `history.append(tasks)` would just store the same list, so the "snapshot" would change too.
- **Stacks:** undo pushes a snapshot onto a history stack before every change and pops the latest one back (last in, first out). Inside a function, `tasks[:] = ...` replaces the real list's contents, while `tasks = ...` would only make a local variable.

## What's next

Phase 2: plugging in an AI, then an MCP server so the AI can read Jarvis Core's tasks and logs.
- `mcp_server.py`: an MCP server with 3 tools (get_tasks, get_countdowns, get_log), so an AI assistant can read Jarvis Core's data
