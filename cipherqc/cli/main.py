"""CipherQC CLI - Find quantum-vulnerable cryptography and ship tested fixes.

Developed by CipherQC.
"""

from pathlib import Path
from typing import Annotated

import typer
from rich.console import Console

from cipherqc import __version__

app = typer.Typer(
    name="cipherqc",
    help="Find quantum-vulnerable cryptography and ship tested fixes.",
    no_args_is_help=True,
    rich_markup_mode="rich",
)
console = Console()


def version_callback(value: bool) -> None:
    if value:
        console.print(f"[bold]CipherQC[/bold] v{__version__}")
        console.print("[dim]Developed by CipherQC[/dim]")
        raise typer.Exit()


@app.callback()
def main(
    version: Annotated[
        bool,
        typer.Option(
            "--version",
            "-V",
            callback=version_callback,
            is_eager=True,
            help="Show version and exit.",
        ),
    ] = False,
) -> None:
    """CipherQC: Post-quantum cryptography migration tool."""
    pass


@app.command()
def scan(
    path: Annotated[Path, typer.Argument(help="Path to scan")] = Path("."),
    profile: Annotated[str, typer.Option(help="Policy profile")] = "nist-ir-8547",
    sarif: Annotated[Path | None, typer.Option(help="Output SARIF file")] = None,
    cbom: Annotated[Path | None, typer.Option(help="Output CBOM file")] = None,
    json_output: Annotated[bool, typer.Option("--json", help="JSON output")] = False,  # noqa: ARG001
) -> None:
    """Scan for quantum-vulnerable cryptography."""
    console.print(f"[bold]Scanning[/bold] {path.resolve()}")
    console.print(f"Profile: [cyan]{profile}[/cyan]")

    # ponytail: implement full scan pipeline (M1)
    console.print("[yellow]Scan not yet implemented - M1 milestone[/yellow]")

    if sarif:
        console.print(f"SARIF output: {sarif}")
    if cbom:
        console.print(f"CBOM output: {cbom}")


@app.command()
def fix(
    path: Annotated[Path, typer.Argument(help="Path to fix")] = Path("."),
    tier: Annotated[int, typer.Option(help="Max fix tier (1-3)")] = 1,
    dry_run: Annotated[bool, typer.Option(help="Show changes without applying")] = False,  # noqa: ARG001
) -> None:
    """Generate fixes for quantum-vulnerable cryptography."""
    console.print(f"[bold]Generating fixes[/bold] for {path.resolve()}")
    console.print(f"Max tier: [cyan]T{tier}[/cyan]")

    # ponytail: implement fix pipeline (M2/M4)
    console.print("[yellow]Fix not yet implemented - M2/M4 milestone[/yellow]")


@app.command()
def report(
    path: Annotated[Path, typer.Argument(help="Path to report on")] = Path("."),
    profile: Annotated[str, typer.Option(help="Policy profile")] = "nist-ir-8547",
    format: Annotated[str, typer.Option(help="Output format: pdf, json")] = "pdf",
    output: Annotated[Path | None, typer.Option(help="Output file")] = None,  # noqa: ARG001
) -> None:
    """Generate compliance report."""
    console.print(f"[bold]Generating report[/bold] for {path.resolve()}")
    console.print(f"Profile: [cyan]{profile}[/cyan], Format: [cyan]{format}[/cyan]")

    # ponytail: implement report generation (M3)
    console.print("[yellow]Report not yet implemented - M3 milestone[/yellow]")


@app.command()
def bench(
    path: Annotated[Path, typer.Argument(help="Benchmark fixtures path")] = Path("benchmarks"),
    compare: Annotated[bool, typer.Option(help="Compare with baseline")] = True,
    json_out: Annotated[Path | None, typer.Option("--json", help="Output JSON file")] = None,
    verbose: Annotated[bool, typer.Option("-v", help="Verbose output")] = False,
) -> None:
    """Run detection benchmark and report precision/recall."""
    import json
    import sys

    sys.path.insert(0, str(Path(__file__).parent.parent.parent))
    from benchmarks.scorer import format_results, run_benchmark, to_json

    fixtures_path = path / "fixtures" if (path / "fixtures").exists() else path

    if not fixtures_path.exists():
        console.print(f"[red]Fixtures path not found:[/red] {fixtures_path}")
        raise typer.Exit(1)

    console.print(f"[bold]Running benchmark[/bold] from {fixtures_path.resolve()}")

    summary = run_benchmark(fixtures_path)
    console.print(format_results(summary, verbose=verbose))

    if json_out:
        with open(json_out, "w") as f:
            json.dump(to_json(summary), f, indent=2)
        console.print(f"[green]Results written to {json_out}[/green]")

    if compare:
        baseline_path = path / "baseline.json"
        if baseline_path.exists():
            with open(baseline_path) as f:
                baseline = json.load(f)
            baseline_precision = baseline.get("overall", {}).get("precision", 0)
            baseline_recall = baseline.get("overall", {}).get("recall", 0)

            precision_drop = baseline_precision - summary.precision
            recall_drop = baseline_recall - summary.recall

            if precision_drop > 0.02:
                console.print(
                    f"[red]FAIL: Precision dropped {precision_drop*100:.1f}% (threshold: 2%)[/red]"
                )
                raise typer.Exit(1)
            if recall_drop > 0.02:
                console.print(
                    f"[red]FAIL: Recall dropped {recall_drop*100:.1f}% (threshold: 2%)[/red]"
                )
                raise typer.Exit(1)

            console.print("[green]Benchmark passed: within baseline threshold[/green]")
        else:
            console.print("[dim]No baseline.json found, skipping comparison[/dim]")


@app.command()
def policy(
    list_profiles: Annotated[bool, typer.Option("--list", help="List profiles")] = False,
    show: Annotated[str | None, typer.Option(help="Show profile details")] = None,
) -> None:
    """Manage policy profiles."""
    if list_profiles:
        console.print("[bold]Available policy profiles:[/bold]")
        console.print("  • nist-ir-8547")
        console.print("  • cnsa-2.0 [dim](coming soon)[/dim]")
        console.print("  • eu-roadmap [dim](coming soon)[/dim]")
        console.print("  • india-dst")
    elif show:
        console.print(f"[bold]Profile:[/bold] {show}")
        # ponytail: load and display profile details
        console.print("[yellow]Profile details not yet implemented[/yellow]")
    else:
        console.print("Use --list to see profiles or --show <name> for details")


if __name__ == "__main__":
    app()
