import html
import os
import webbrowser

from storage import load_json

current_dir = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(current_dir, "data")
DASHBOARD_PATH = os.path.join(current_dir, "dashboard.html")
TASKS_PATH = os.path.join(DATA_DIR, "tasks.json")


def build_dashboard():
    tasks = load_json(TASKS_PATH)

    parts = []
    parts.append("""<!DOCTYPE html>
    <html>
    <head>
    <meta charset="utf-8">
    <title>Jarvis</title>
    </head>
    <body>
    <h1>Good evening, sir.</h1>
    <h2>Tasks</h2>
    <ul>""")
    pre_change = len(parts)
    for task in tasks:
        if not task["done"]:
            parts.append(f"<li>{html.escape(task['text'])}</li>")
    post_change = len(parts)
    if pre_change == post_change:
        parts.append("<li>No tasks, Sir</li>")
    parts.append("""</ul>
    </body>
    </html>""")

    with open(DASHBOARD_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(parts))


if __name__ == "__main__":
    build_dashboard()
    webbrowser.open("file://" + DASHBOARD_PATH)
