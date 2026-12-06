from __future__ import annotations

import argparse
import io
from contextlib import redirect_stdout
from importlib.metadata import version

from rich.console import Console
from rich.markup import escape
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from psolver.labs.http_smuggling.basic_cl_te import BasicCLTESolver

SOLVERS = {
    "basic-cl-te": BasicCLTESolver,
}

console = Console()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="psolver",
        description="Cybersecurity lab solver toolkit",
    )

    parser.add_argument(
        "--version", action="version", version=f"%(prog)s {version('psolver')}"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True,
    )

    # psolver list
    subparsers.add_parser(
        "list",
        help="List available lab solvers",
    )

    # psolver run
    run_parser = subparsers.add_parser(
        "run",
        help="Run a lab solver",
    )

    run_parser.add_argument(
        "solver",
        choices=SOLVERS.keys(),
        help="Solver to run",
    )

    run_parser.add_argument(
        "--target",
        required=True,
        help="Target URL",
    )

    run_parser.add_argument(
        "--verbose",
        action="store_true",
        help="Show raw solver output",
    )

    return parser


def print_banner() -> None:
    title = Text()
    title.append("PSOLVER", style="bold cyan")
    title.append("\nCybersecurity Lab Solver Toolkit", style="dim")

    console.print(
        Panel(
            title,
            border_style="cyan",
            padding=(1, 4),
        )
    )


def list_solvers() -> None:
    print_banner()

    table = Table(
        title="Available Solvers",
        border_style="cyan",
        header_style="bold cyan",
        show_lines=False,
    )

    table.add_column("Solver", style="bold green")
    table.add_column("Description")

    descriptions = {
        "basic-cl-te": "HTTP request smuggling — basic CL.TE vulnerability",
    }

    for name in SOLVERS:
        table.add_row(
            name,
            descriptions.get(name, "Cybersecurity lab solver"),
        )

    console.print(table)


def run_solver(name: str, target: str, verbose: bool = False) -> int:
    solver_class = SOLVERS[name]
    solver = solver_class(target)

    print_banner()

    console.print(
        Panel(
            f"[bold]Solver[/bold]   [green]{name}[/green]\n"
            f"[bold]Target[/bold]   [cyan]{escape(target)}[/cyan]",
            title="Configuration",
            border_style="blue",
        )
    )

    console.print()

    # Keep the existing solver implementation untouched.
    # Its stdout is captured so the CLI can control presentation.
    output = io.StringIO()

    with console.status(
        "[bold cyan]Running solver...[/bold cyan]",
        spinner="dots",
    ):
        with redirect_stdout(output):
            success = solver.run()

    raw_output = output.getvalue()

    if verbose and raw_output:
        console.print(
            Panel(
                Text(raw_output.rstrip()),
                title="Verbose Output",
                border_style="dim",
                padding=(1, 2),
            )
        )

    console.print()

    if success:
        console.print(
            Panel(
                "[bold green]✓ LAB SOLVED[/bold green]\n\n"
                f"[bold]{name}[/bold] completed successfully.",
                title="Success",
                border_style="green",
                padding=(1, 3),
            )
        )
        return 0

    console.print(
        Panel(
            "[bold red]✗ LAB NOT SOLVED[/bold red]\n\n"
            f"[bold]{name}[/bold] did not meet its success condition.",
            title="Failed",
            border_style="red",
            padding=(1, 3),
        )
    )

    if not verbose and raw_output:
        console.print("[dim]Use --verbose to inspect the solver output.[/dim]")

    return 1


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "list":
        list_solvers()
        return 0

    if args.command == "run":
        try:
            return run_solver(args.solver, args.target, args.verbose)
        except (ValueError, OSError) as exc:
            console.print(f"[bold red]Error:[/bold red] {escape(str(exc))}")
            return 2
        except KeyboardInterrupt:
            console.print("\n[yellow]Interrupted.[/yellow]")
            return 130

    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
