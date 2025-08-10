# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview
- **Name**: py-demo
- **Type**: Python CLI application with Typer
- **Python**: >=3.13
- **Package Manager**: uv
- **Layout**: src layout

## Commands
- **Install dependencies**: `uv sync`
- **Run CLI**: `uv run py-demo` or `.venv/bin/py-demo`
- **Build**: `uv build`
- **Available CLI commands**: `hello`, `version`

## Code Structure
- `src/py_demo/`: Package source code
  - `__init__.py`: Package initialization
  - `cli.py`: Typer-based CLI entry point
- `pyproject.toml`: Project configuration with CLI script
- `README.md`: Usage documentation

## CLI Usage
```bash
py-demo --help
py-demo hello --name "Claude"
py-demo version
```

## Development Notes
- Uses uv for dependency management
- CLI script defined as `py-demo = "py_demo.cli:main"`
- Typer dependency: >=0.12.0