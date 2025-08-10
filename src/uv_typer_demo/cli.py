"""CLI entry point for uv_typer_demo using Typer."""

import typer

from . import __version__
from .pkg2.work import Work

app = typer.Typer(name="uv_typer_demo", help="A simple CLI application", add_completion=False)


@app.command()
def hello(name: str = "World"):
    """Say hello to someone."""
    typer.echo(f"Hello {name}!")


@app.command()
def version():
    """Show version information."""
    typer.echo(f"uv_typer_demo version {__version__}")


@app.command()
def add(a: int, b: int):
    """Add two numbers using Work.test_add."""
    work = Work()
    result = work.test_add(a, b)
    typer.echo(f"{a} + {b} = {result}")


def main():
    """Main entry point."""
    app()
