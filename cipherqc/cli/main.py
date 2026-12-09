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
    json_output: Annotated[bool, typer.Option("--json", help="JSON output")] = False,
    exposure: Annotated[str, typer.Option(help="Exposure level")] = "internal",
) -> None:
    """Scan for quantum-vulnerable cryptography."""
    import json as json_module

    from cipherqc.core.discover.scanner import scan as run_scan
    from cipherqc.core.report.cbom import write_cbom
    from cipherqc.core.report.sarif import write_sarif

    if not path.exists():
        console.print(f"[red]Path not found:[/red] {path}")
        raise typer.Exit(1)

    if not json_output:
        console.print(f"[bold]Scanning[/bold] {path.resolve()}")
        console.print(f"Profile: [cyan]{profile}[/cyan]")

    result = run_scan(path, profile=profile, exposure=exposure)

    if json_output:
        print(json_module.dumps(result.to_dict(), indent=2))
        return
    else:
        summary = result.summary
        total = summary.get("total_findings", 0)
        by_sev = summary.get("by_severity", {})

        console.print()
        console.print(f"[bold]Findings:[/bold] {total}")
        if total > 0:
            console.print(
                f"  [red]Critical: {by_sev.get('Critical', 0)}[/red] | "
                f"[yellow]High: {by_sev.get('High', 0)}[/yellow] | "
                f"[blue]Medium: {by_sev.get('Medium', 0)}[/blue] | "
                f"[dim]Low: {by_sev.get('Low', 0)}[/dim]"
            )
            console.print()
            console.print("[bold]Top findings:[/bold]")
            for finding in result.findings[:5]:
                sev = finding.severity.lower()
                console.print(
                    f"  [{sev}]{finding.severity}[/{sev}] ({finding.risk_score}) "
                    f"{finding.asset.name} @ {finding.location.file_path}:"
                    f"{finding.location.line}"
                )
        else:
            console.print("[green]No quantum-vulnerable cryptography found.[/green]")

    if sarif:
        write_sarif(result, sarif)
        console.print(f"[green]SARIF written to {sarif}[/green]")

    if cbom:
        write_cbom(result, cbom)
        console.print(f"[green]CBOM written to {cbom}[/green]")


@app.command()
def fix(
    path: Annotated[Path, typer.Argument(help="Path to fix")] = Path("."),
    tier: Annotated[int, typer.Option(help="Max fix tier (1-3)")] = 1,
    dry_run: Annotated[
        bool, typer.Option("--dry-run", help="Show changes without applying")
    ] = False,
    create_pr: Annotated[bool, typer.Option("--pr", help="Create PR for fixes")] = False,
    profile: Annotated[str, typer.Option(help="Policy profile")] = "nist-ir-8547",
) -> None:
    """Generate fixes for quantum-vulnerable cryptography."""
    from cipherqc.core.discover.scanner import scan as run_scan
    from cipherqc.core.fix.tier1 import can_tier1_fix, generate_fix
    from cipherqc.core.verify.sandbox import verify_in_sandbox

    if not path.exists():
        console.print(f"[red]Path not found:[/red] {path}")
        raise typer.Exit(1)

    console.print(f"[bold]Generating fixes[/bold] for {path.resolve()}")
    console.print(f"Max tier: [cyan]T{tier}[/cyan]")

    # Scan first
    console.print("[dim]Scanning for findings...[/dim]")
    result = run_scan(path, profile=profile)

    if not result.findings:
        console.print("[green]No findings to fix.[/green]")
        return

    # Filter to Tier 1 fixable findings
    tier1_findings = [f for f in result.findings if can_tier1_fix(f)]
    console.print(
        f"Found {len(tier1_findings)} Tier 1 fixable findings out of {len(result.findings)} total"
    )

    if not tier1_findings:
        if tier >= 2:
            console.print(
                "[yellow]No Tier 1 fixes available. Tier 2 (LLM) not yet implemented.[/yellow]"
            )
        return

    fixes_applied = 0
    for finding in tier1_findings:
        fix_result = generate_fix(finding, path)
        if fix_result and fix_result.success:
            console.print(f"\n[bold]Fix available:[/bold] {finding.asset.name}")
            console.print(f"  File: [cyan]{fix_result.file_path}[/cyan]")
            console.print(f"  Change: {fix_result.description}")

            if dry_run:
                console.print("[dim]  (dry run - not applying)[/dim]")
            else:
                # Verify in sandbox first
                console.print("  [dim]Verifying fix...[/dim]")
                verify_result = verify_in_sandbox(
                    path, fix_result.file_path, fix_result.fixed, finding.algorithm
                )

                if verify_result.build_passed and verify_result.tests_passed:
                    # Apply the fix
                    fix_path = path / fix_result.file_path
                    fix_path.write_text(fix_result.fixed)
                    console.print("  [green]✓ Fix applied[/green]")
                    fixes_applied += 1
                else:
                    console.print("  [red]✗ Verification failed, skipping[/red]")
                    if verify_result.error:
                        console.print(f"    {verify_result.error}")

    console.print(f"\n[bold]Applied {fixes_applied} fixes[/bold]")

    if create_pr and fixes_applied > 0:
        console.print(
            "[yellow]PR creation requires GitHub App setup. Use `gh pr create` manually.[/yellow]"
        )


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
                pct = precision_drop * 100
                console.print(f"[red]FAIL: Precision dropped {pct:.1f}% (threshold: 2%)[/red]")
                raise typer.Exit(1)
            if recall_drop > 0.02:
                console.print(
                    f"[red]FAIL: Recall dropped {recall_drop * 100:.1f}% (threshold: 2%)[/red]"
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
