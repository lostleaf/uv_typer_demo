# uv_typer_demo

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
uv_typer_demo --help

# Say hello
uv_typer_demo hello --name "Claude"

# Show version
uv_typer_demo version
```

## Library Usage

You can also use uv_typer_demo as a library in your Python projects:

```python
from uv_typer_demo.pkg2.work import Work

# Create a Work instance
work = Work()

# Use the test_add method
result = work.test_add(3, 5)
print(f"3 + 5 = {result}")  # Output: 3 + 5 = 8
```

See the complete example in `examples/library_usage.py`.

## Development

### Project Structure

```
src/
  uv_typer_demo/
    __init__.py
    cli.py          # CLI entry point
    pkg/
      tester.py     # Tester class
    pkg2/
      work.py       # Work class
examples/
  library_usage.py  # Library usage example
pyproject.toml      # Project configuration
```

### Commands

- `uv sync` - Install/update dependencies
- `uv run uv_typer_demo` - Run CLI in development
- `uv build` - Build the package