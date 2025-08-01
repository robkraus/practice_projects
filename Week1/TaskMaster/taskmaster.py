#!/usr/bin/env python

"""taskmaster.py: Add, remove and review tasks."""
__author__ = "Rob Kraus"
__copyright__ = "Copyright 2025, Vulnerex, LLC"
__credits__ = ["Rob Kraus"]
__license__ = "GPL"
__version__ = "1.0.0"
__maintainer__ = "Rob Kraus"
__email__ = "rob@vulnerex.com"
__status__ = "Production"

### Imports
from datetime import datetime
from colorama import init, Fore, Style
import os
import argparse
import json

# initialize colorama
init()

# set up argparse
parser = argparse.ArgumentParser(description="TaskMaster, a command-line to-do list manager.")

## add subparsers for add, list, mark done, and delete
parser.add_argument("--add", help="Add a new task")
parser.add_argument("--due", help="Add your anticipated due date")
parser.add_argument("--priority", help="Add priority low/medium/high")
parser.add_argument("--tags", help="add tags(comma seperated: tag1, tag2, tag3)")
parser.add_argument("--list", action="store_true", help="List all tasks (all statuses)")
parser.add_argument("--todo", action="store_true", help="List all todo tasks")

# parse the arguments
args = parser.parse_args()

# load tasks from taskmaster.json  - used before all I/O operations
def load_tasks(mode):
    try:
        with open("taskmaster.json", mode, encoding="utf-8") as file:
            tasks = json.load(file)
            print(Fore.GREEN + f"Loaded {len(tasks)} tasks from taskmaster.json" + Style.RESET_ALL)
            return tasks
    except Exception as e:
        print(Fore.RED + f"Error: {e}" + Style.RESET_ALL)
        return None

# writes entire task list to taskmaster.json (file I/O layer)
def save_tasks(tasks):
    print(Fore.BLUE + "Saving tasks to taskmaster.json..." + Style.RESET_ALL)
    try:
        with open("taskmaster.json", "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4)
            print(Fore.GREEN + "Tasks saved successfully" + Style.RESET_ALL)
    except Exception as e:
        print(Fore.RED + f"Error: {e}" + Style.RESET_ALL)
        return None

def get_next_id(tasks):
    print(Fore.BLUE + "Getting next available task ID..." + Style.RESET_ALL)
    try:
        if not tasks:
            return 1
        #find next id by checking the highest id in the list
        max_id = max(task["id"] for task in tasks)
        return max_id + 1
    except Exception as e:
        print(Fore.RED + f"Error: {e}" + Style.RESET_ALL)
        return None

# adds a new task to the task list (user input layer)
def add_task(description, due_date, priority, tags):
    print(Fore.BLUE + "Adding task..." + Style.RESET_ALL)
    try:
        #load the tasks from the file into memory
        tasks = load_tasks("r")
        id = get_next_id(tasks)
        new_task = {
            "id": id,
            "task": description,
            "done": False,
            "deleted": False,
            "created_at": datetime.now().isoformat(),
            "due_date": due_date,
            "priority": priority,
            "tags": []
        }
        #add the new task to the list
        tasks.append(new_task)
        #save the tasks back to the file
        save_tasks(tasks)
        print(Fore.GREEN + f"Task added successfully with ID: {id}" + Style.RESET_ALL)
    except Exception as e:
        print(Fore.RED + f"Error: {e}" + Style.RESET_ALL)
        return None

# list all tasks regardless of status
def list_tasks():
    try:
        tasks =load_tasks("r")
        if tasks is not None:
            formatted_tasks = format_task(tasks)
            print_tasks(formatted_tasks)

    except Exception as e:
        print(Fore.RED + f"list_tasks Error: {e}" + Style.RESET_ALL)
        return None

def list_todo_tasks():
    try:
        tasks = load_tasks("r")
        if tasks is not None:
            todo_tasks = [task for task in tasks if not task['done']]
            formatted_tasks = format_task(todo_tasks)
            print_tasks(formatted_tasks)
    except Exception as e:
        print(Fore.RED + f"list_todo_tasks Error: {e}" + Style.RESET_ALL)
        return None

def mark_task_done(task_id):
    print(Fore.BLUE + "Marking task as done..." + Style.RESET_ALL)
    try:
        print("DEBUG: Marking task as done...")
    except Exception as e:
        print(Fore.RED + f"Error: {e}" + Style.RESET_ALL)
        return None

def delete_task(task_id):
    print(Fore.BLUE + "Deleting task..." + Style.RESET_ALL)
    try:
        print("DEBUG: Deleting task...")
    except Exception as e:
        print(Fore.RED + f"Error: {e}" + Style.RESET_ALL)
        return None

# formats a tasks for printing
def format_task(tasks):
    formatted_data = []
    try:
        for task in tasks:
            status = "✓" if task['done'] else "□"
            formatted_item = f"{task['id']}: [{status}] {task['task']}"
            formatted_data.append(formatted_item)
        return formatted_data
    except Exception as e:
        print(Fore.RED + f"format_task Error: {e}" + Style.RESET_ALL)
        return None

# handles the actual printing of the tasks
def print_tasks(tasks):
    print(Fore.BLUE + "\n<<=== Current Task List ===>>" + Style.RESET_ALL)
    try:
        for task in tasks:
            print(Fore.GREEN + task + Style.RESET_ALL)
    except Exception as e:
        print(Fore.RED + f"print_tasks Error: {e}" + Style.RESET_ALL)
        return None

if __name__ == "__main__":
    print(Fore.YELLOW + "\n\n<<=== TaskMaster - Version 1.0.0 ===>>\n" + Style.RESET_ALL)
    #for arg_name, arg_value in vars(args).items():
    #if arg_value is not None:
    if args.list:
        list_tasks()
            #break
    elif args.todo:
        list_todo_tasks()
            #break
    elif args.add:
        add_task(args.add, args.due, args.priority, args.tags)
            #break
    else:
        print(Fore.RED + f"Error: Invalid argument: {arg_name}" + Style.RESET_ALL)
        exit(1)
        #else:
            #print(Fore.RED + "Error: No arguments provided" + Style.RESET_ALL)
