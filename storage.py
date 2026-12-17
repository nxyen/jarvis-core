import json
import os
import sys


def save_json(path, lists):
    # os = Python talking to the operating system (files and folders)
    # makedirs makes a folder; exist_ok=True = "don't crash if it's already there"
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)

    # open(...) gives back the open file. "as f" names it f (short for file).
    # "w" = write mode: creates the file, or wipes it and starts fresh
    # "with" closes the file automatically when the indented block ends
    with open(path, "w") as f:
        # dump(what, where): write the tasks list INTO the file called f
        json.dump(lists, f, indent=2)


def load_json(path):
    try:
        if os.path.exists(path):
            with open(path, "r") as f:
                return json.load(f)
        else:
            return []
    except json.JSONDecodeError:
        print(
            f"{path} file is damaged, sir. Saved the damaged file as {path.replace('.json', '_broken.json')}.",
            file=sys.stderr,
        )
        os.rename(path, path.replace(".json", "_broken.json"))
        return []
