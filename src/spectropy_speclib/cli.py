"""CLI for the spectral library."""

from __future__ import annotations
import click
from .loader import load_ree_subset


@click.group()
def cli() -> None:
    """Spectropy spectral library."""


@cli.command("list-ree")
def list_ree() -> None:
    """Print the REE subset table."""
    rows = load_ree_subset()
    for r in rows:
        click.echo(f"{r['mineral']:<14}  {r['group']:<22}  {r.get('diagnostic_nm', '')}")


if __name__ == "__main__":
    cli()
