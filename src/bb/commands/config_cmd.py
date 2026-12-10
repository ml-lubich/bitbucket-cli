"""
config_cmd.py — Manage bb user configuration.
Inputs: key, value pairs via bb.core.config.
Outputs: printed values on get; updated config.toml on set.
Failure: ConfigError on unknown keys (exit 1).
"""
from __future__ import annotations

import typer

from bb.core.config import get_value, set_value, valid_keys
from bb.core.errors import ConfigError

app = typer.Typer(help="Manage bb configuration", no_args_is_help=True)


@app.command("get")
def get_cmd(key: str = typer.Argument(..., help="Config key to read")) -> None:
    """Print a configuration value."""
    try:
        typer.echo(get_value(key))
    except ConfigError as exc:
        typer.echo(f"error: {exc}", err=True)
        raise typer.Exit(1)


@app.command("list")
def list_cmd() -> None:
    """List supported configuration keys (keys only; values are not shown)."""
    for key in valid_keys():
        typer.echo(key)


@app.command("set")
def set_cmd(
    key: str | None = typer.Argument(None, help="Config key"),
    value: str | None = typer.Argument(None, help="Config value"),
) -> None:
    """Write a configuration value."""
    if key is None or value is None:
        typer.echo("Usage: bb config set <KEY> <VALUE>", err=True)
        typer.echo("Supported keys:", err=True)
        for valid_key in valid_keys():
            typer.echo(f"  {valid_key}", err=True)
        typer.echo("Inspect or list supported keys with `bb config list`.", err=True)
        raise typer.Exit(2)
    try:
        set_value(key, value)
        typer.echo(f"{key} = {value}")
    except ConfigError as exc:
        typer.echo(f"error: {exc}", err=True)
        raise typer.Exit(1)
