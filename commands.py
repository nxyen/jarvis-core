from storage import save_json, load_json
import copy
from datetime import date

tasks = load_json("data/tasks.json")
logs = load_json("data/logs.json")
countdowns = load_json("data/countdown.json")
history = []

def hello(rest):
    print("Greetings Sir.")

def echo(rest):
    print(rest)

def show_help(rest):
    for name in commands:
        print(name)
    print('quit')

def show_tasks(rest):
    if not tasks:
        print("No tasks yet, sir.")
        return
    for index, task in enumerate(tasks, start=1):
        if task["done"]:
            print(f"{index}. [x] {task['text']}")
        else:
            print(f"{index}. [ ] {task['text']}")

def add(rest):
    if not rest:
        print("Add what, sir?")
        return
    history.append(copy.deepcopy(tasks))
    task = {
        "text": rest,
        "done": False,
        "created": str(date.today())
    }
    tasks.append(task)
    print(f"Added task {len(tasks)}.")
    save_json("data/tasks.json", tasks)

def done(rest):
    if rest.strip().isdigit():
        num = int(rest)
        if 1 <= num <= len(tasks):
            history.append(copy.deepcopy(tasks))
            tasks[num-1]["done"] = True
            print(f"Marked task {num} as done.")
            save_json("data/tasks.json", tasks)
        else:
            print("That task doesn't exist, sir.")
    else:
        print("Choose a digit for when using done.")

def undo(rest):
    if history:
        previous = history.pop()
        tasks[:] = previous
        save_json("data/tasks.json", tasks)
        print("Undone, sir.")
    else:
        print("Nothing to undo, sir.")

def log(rest):
    if rest:
        create = {
            "date": str(date.today()),
            "text": rest
        }
        logs.append(create)
        save_json("data/logs.json", logs)
        print("Logged, Sir.")
    else:
        print("Give me something to log, Sir.")

def show_logs(rest):
    if not logs:
        print("No logs yet, sir.")
        return
    elif rest.lower() == 'today':
        for log_value in logs:
            if log_value["date"] == str(date.today()):
                print(log_value["date"], log_value["text"])
    else:
        for log_value in logs:
            print(log_value["date"], log_value["text"])

def countdown(rest):
    parts = rest.rsplit(maxsplit=1)
    if len(parts) != 2:
        print('Give me a name and date, sir.')
        return
    try:
        date.fromisoformat(parts[1])
    except ValueError:
        print("That's not a valid date, sir.")
        return

    item ={
        "name": parts[0],
        "date": parts[1]
    }

    countdowns.append(item)
    save_json("data/countdown.json", countdowns)
    print(f"Counting down to {item["name"]}, sir.")

def plan(rest):
    print("Here's your plan, sir.")

    unfinished = []
    for task in tasks:
        if not task["done"]:
            unfinished.append(task["text"])
    if len(unfinished) == 1:
        print(f"1 task left: \n- {unfinished[0]}")
    elif unfinished:
        print(f"{len(unfinished)} tasks left:")
        for task in unfinished:
            print(f"- {task}")
    else:
        print("All tasks done, sir.")

    if countdowns:
        for event in countdowns:
            time_left = (date.fromisoformat(event["date"]) - date.today()).days
            if time_left == 0:
                print(f"{event["name"]} is today!")
            elif time_left == 1:
                print(f"{event['name']} in {time_left} day.")
            elif time_left < 0:
                print(f"{event["name"]} has passed.")
            else:
                print(f"{event['name']} in {time_left} days.")



commands = {
    "hello": hello,
    "echo": echo,
    "help": show_help,
    "add": add,
    "tasks": show_tasks,
    "done": done,
    "undo": undo,
    "log": log,
    "logs": show_logs,
    "countdown": countdown,
    "plan": plan
}
