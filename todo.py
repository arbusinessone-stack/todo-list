#!/usr/bin/env python3
"""A simple command-line to-do list. Tasks are saved in todos.json."""

import json
import sys
from pathlib import Path

DB = Path("todos.json")


def load():
    if DB.exists():
        return json.loads(DB.read_text())
    return []


def save(tasks):
    DB.write_text(json.dumps(tasks, indent=2))


def add(tasks, text):
    tasks.append({"text": text, "done": False})
    save(tasks)
    print(f"Added: {text}")


def show(tasks):
    if not tasks:
        print("No tasks yet. Add one with: python todo.py add \"buy milk\"")
        return
    for i, t in enumerate(tasks, 1):
        mark = "x" if t["done"] else " "
        print(f"{i}. [{mark}] {t['text']}")


def pick(tasks, number):
    if not number.isdigit() or not 1 <= int(number) <= len(tasks):
        print(f"No task numbered {number}.")
        sys.exit(1)
    return int(number) - 1


def done(tasks, number):
    i = pick(tasks, number)
    tasks[i]["done"] = True
    save(tasks)
    print(f"Done: {tasks[i]['text']}")


def remove(tasks, number):
    i = pick(tasks, number)
    removed = tasks.pop(i)
    save(tasks)
    print(f"Removed: {removed['text']}")


USAGE = """Usage:
  python todo.py add "task text"
  python todo.py list
  python todo.py done <number>
  python todo.py remove <number>"""


def main():
    args = sys.argv[1:]
    tasks = load()
    if args[:1] == ["add"] and len(args) > 1:
        add(tasks, " ".join(args[1:]))
    elif args[:1] == ["list"]:
        show(tasks)
    elif args[:1] == ["done"] and len(args) == 2:
        done(tasks, args[1])
    elif args[:1] == ["remove"] and len(args) == 2:
        remove(tasks, args[1])
    else:
        print(USAGE)


if __name__ == "__main__":
    main()
