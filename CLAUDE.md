# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview
- **Type**: Python CLI application using Typer framework
- **Python**: >=3.13
- **Package Manager**: uv
- **Layout**: src layout with hatchling build backend
- **Entry Point**: `py_demo.cli:main` (CLI script: `py_demo`)

## Core Architecture
The project follows a layered architecture with clear separation between CLI interface and business logic:

- **CLI Layer** (`src/py_demo/cli.py`): Typer-based command interface
- **Service Layer** (`src/py_demo/pkg2/work.py`): Work class that orchestrates operations
- **Core Logic** (`src/py_demo/pkg/tester.py`): Tester class with basic arithmetic operations

## Commands
- **Install**: `uv sync`
- **Run CLI**: `uv run py_demo [command]` or `.venv/bin/py_demo [command]`
- **Build**: `uv build`
- **CLI Commands**: `hello`, `version`, `add`

## Library Usage
Can be used as both CLI tool and Python library:
```python
from py_demo.pkg2.work import Work
work = Work()
result = work.test_add(3, 5)
```

## Key Files
- `src/py_demo/cli.py`: CLI entry point with Typer commands
- `src/py_demo/pkg2/work.py`: Service layer for business logic
- `examples/library_usage.py`: Demonstrates library usage
- `pyproject.toml`: Project configuration and dependencies