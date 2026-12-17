import os
from datetime import date

from mcp.server.mcpserver import MCPServer
from storage import load_json

current_dir = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(current_dir, "data")

mcp = MCPServer("jarvis-core")


@mcp.tool()
def get_tasks() -> list:
    """Return all of my tasks from Jarvis Core.

    Each task has its text, whether it's done (true or false),
    and the date it was created (YYYY-MM-DD).
    """
    new_path = os.path.join(DATA_DIR, "tasks.json")
    return load_json(new_path)


@mcp.tool()
def get_countdowns() -> list:
    """Return all of my countdowns from Jarvis Core.

    Each countdown has a name and the date it's counting down to
    (YYYY-MM-DD). Use these to work out how many days are left.
    """
    new_path = os.path.join(DATA_DIR, "countdown.json")
    return load_json(new_path)


@mcp.tool()
def get_log(today_only: bool = False) -> list:
    """Return my learning logs from Jarvis Core.

    Each log has a date (YYYY-MM-DD) and the text I wrote.
    Set today_only to True to get only today's logs.
    Leave it False to get every log.
    """
    new_path = os.path.join(DATA_DIR, "logs.json")
    log = load_json(new_path)
    if today_only:
        today = []
        for item in log:
            if item["date"] == str(date.today()):
                today.append(item)
        return today
    else:
        return log


if __name__ == "__main__":
    mcp.run(transport="stdio")
