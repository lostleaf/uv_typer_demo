# py-demo

A simple CLI application built with Typer.

## Installation

This project uses [uv](https://docs.astral.sh/uv/) for dependency management.

```bash
# Install dependencies
uv sync

# Activate virtual environment
source .venv/bin/activate
```

## Usage

After installation, you can use the CLI directly:

```bash
# Show help
py-demo --help

# Say hello
py-demo hello --name "Claude"

# Show version
py-demo version
```

## Development

### Project Structure

```
src/
  py_demo/
    __init__.py
    cli.py          # CLI entry point
pyproject.toml      # Project configuration
```

### Commands

- `uv sync` - Install/update dependencies
- `uv run py-demo` - Run CLI in development
- `uv build` - Build the package