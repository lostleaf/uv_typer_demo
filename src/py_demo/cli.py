"""CLI entry point for py-demo using Typer."""

import typer

app = typer.Typer(name="py-demo", help="A simple CLI application")


@app.command()
def hello(name: str = "World"):
    """Say hello to someone."""
    typer.echo(f"Hello {name}!")


@app.command()
def version():
    """Show version information."""
    from . import __version__
    typer.echo(f"py-demo version {__version__}")


def main():
    """Main entry point."""
    app()