# TaskMaster - Command Line Task Manager

A Python-based command-line task management tool that allows you to add, list, and manage tasks with a simple CLI interface.

## Features

- ✅ **Add tasks** - Create new tasks with descriptions
- ✅ **List all tasks** - View all tasks with status indicators
- ✅ **List pending tasks** - Filter to show only incomplete tasks
- ✅ **Status tracking** - Visual indicators for task completion (✓/□)
- ✅ **JSON persistence** - Tasks saved to local JSON file
- ✅ **Colored output** - Professional terminal interface

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd practice_projects
```

2. Set up virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install colorama
```

## Usage

### List all tasks
```bash
python Week1/TaskMaster/taskmaster.py --list
```

### List only pending tasks
```bash
python Week1/TaskMaster/taskmaster.py --todo
```

### Add a new task
```bash
python Week1/TaskMaster/taskmaster.py --add "Buy groceries"
```

### Add task with optional parameters
```bash
python Week1/TaskMaster/taskmaster.py --add "Write blog post" --due "2025-08-15" --priority "high" --tags "work,writing"
```

## Project Structure

```
practice_projects/
├── Week1/
│   ├── TaskMaster/
│   │   ├── taskmaster.py      # Main application
│   │   ├── taskmaster.json    # Task data (auto-created)
│   │   └── requirements       # Project requirements
│   └── ExternalIP/            # Previous project
├── venv/                      # Virtual environment
└── README.md                  # This file
```

## Development Status

- **Core Features**: 75% Complete
- **CRUD Operations**: Create ✅, Read ✅, Update ❌, Delete ❌
- **File Persistence**: ✅ Complete
- **CLI Interface**: ✅ Complete

## Next Steps

1. Implement mark task as done functionality
2. Implement delete task functionality
3. Add due date and priority features
4. Add task sorting and filtering

## Author

Rob Kraus - robkraus@att.net

## License

GPL 