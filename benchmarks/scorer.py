"""Benchmark scorer for CipherQC.

Loads labelled fixtures, compares detection results with expected findings,
and reports precision/recall/F1 per layer.
"""

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class BenchmarkResult:
    """Results for a single fixture."""

    fixture: str
    true_positives: int = 0
    false_positives: int = 0
    false_negatives: int = 0
    findings: list[dict[str, Any]] = field(default_factory=list)

    @property
    def precision(self) -> float:
        if self.true_positives + self.false_positives == 0:
            return 0.0
        return self.true_positives / (self.true_positives + self.false_positives)

    @property
    def recall(self) -> float:
        if self.true_positives + self.false_negatives == 0:
            return 0.0
        return self.true_positives / (self.true_positives + self.false_negatives)

    @property
    def f1(self) -> float:
        if self.precision + self.recall == 0:
            return 0.0
        return 2 * (self.precision * self.recall) / (self.precision + self.recall)


@dataclass
class BenchmarkSummary:
    """Aggregate benchmark results."""

    results_by_fixture: dict[str, BenchmarkResult] = field(default_factory=dict)
    results_by_layer: dict[str, BenchmarkResult] = field(default_factory=dict)

    @property
    def total_true_positives(self) -> int:
        return sum(r.true_positives for r in self.results_by_fixture.values())

    @property
    def total_false_positives(self) -> int:
        return sum(r.false_positives for r in self.results_by_fixture.values())

    @property
    def total_false_negatives(self) -> int:
        return sum(r.false_negatives for r in self.results_by_fixture.values())

    @property
    def precision(self) -> float:
        total = self.total_true_positives + self.total_false_positives
        return self.total_true_positives / total if total > 0 else 0.0

    @property
    def recall(self) -> float:
        total = self.total_true_positives + self.total_false_negatives
        return self.total_true_positives / total if total > 0 else 0.0

    @property
    def f1(self) -> float:
        if self.precision + self.recall == 0:
            return 0.0
        return 2 * (self.precision * self.recall) / (self.precision + self.recall)


def load_fixtures(fixtures_path: Path) -> dict[str, dict[str, Any]]:
    """Load all fixture expected.json files."""
    fixtures = {}
    for fixture_dir in fixtures_path.iterdir():
        if fixture_dir.is_dir():
            expected_file = fixture_dir / "expected.json"
            if expected_file.exists():
                with open(expected_file) as f:
                    fixtures[fixture_dir.name] = json.load(f)
    return fixtures


def run_detection_stub(fixture_path: Path) -> list[dict[str, Any]]:  # noqa: ARG001
    """Stub for running detection on a fixture.

    In M1, this will call the actual detection pipeline.
    For now, returns empty list (all findings are false negatives).
    """
    return []


def compare_results(
    expected: list[dict[str, Any]], detected: list[dict[str, Any]]
) -> tuple[int, int, int, list[dict[str, Any]]]:
    """Compare expected vs detected findings.

    Returns: (true_positives, false_positives, false_negatives, details)
    """
    true_positives = 0
    false_positives = 0
    false_negatives = 0
    details: list[dict[str, Any]] = []

    expected_should_find = [e for e in expected if e.get("should_find", True)]
    expected_should_not_find = [e for e in expected if not e.get("should_find", True)]

    detected_set = {(d.get("file"), d.get("line", 0)) for d in detected}
    expected_set = {(e.get("file"), e.get("line", 0)) for e in expected_should_find}

    for exp in expected_should_find:
        key = (exp.get("file"), exp.get("line", 0))
        if key in detected_set:
            true_positives += 1
            details.append({"id": exp.get("id"), "status": "TP", "expected": exp})
        else:
            false_negatives += 1
            details.append({"id": exp.get("id"), "status": "FN", "expected": exp})

    for det in detected:
        key = (det.get("file"), det.get("line", 0))
        if key not in expected_set:
            # Check if it's a true negative that was incorrectly detected
            is_true_negative = any(
                e.get("file") == det.get("file") for e in expected_should_not_find
            )
            if is_true_negative:
                false_positives += 1
                details.append({"status": "FP", "detected": det, "note": "Should not find"})
            else:
                false_positives += 1
                details.append({"status": "FP", "detected": det})

    return true_positives, false_positives, false_negatives, details


def run_benchmark(fixtures_path: Path) -> BenchmarkSummary:
    """Run the full benchmark suite."""
    fixtures = load_fixtures(fixtures_path)
    summary = BenchmarkSummary()

    for fixture_name, fixture_data in fixtures.items():
        fixture_path = fixtures_path / fixture_name
        expected = fixture_data.get("findings", [])

        # Run detection (stub for now)
        detected = run_detection_stub(fixture_path)

        # Compare results
        tp, fp, fn, details = compare_results(expected, detected)

        result = BenchmarkResult(
            fixture=fixture_name,
            true_positives=tp,
            false_positives=fp,
            false_negatives=fn,
            findings=details,
        )
        summary.results_by_fixture[fixture_name] = result

        # Aggregate by layer
        for exp in expected:
            if exp.get("should_find", True):
                layer = exp.get("layer", "unknown")
                if layer not in summary.results_by_layer:
                    summary.results_by_layer[layer] = BenchmarkResult(fixture=layer)

                key = (exp.get("file"), exp.get("line", 0))
                detected_set = {(d.get("file"), d.get("line", 0)) for d in detected}
                if key in detected_set:
                    summary.results_by_layer[layer].true_positives += 1
                else:
                    summary.results_by_layer[layer].false_negatives += 1

    return summary


def format_results(summary: BenchmarkSummary, verbose: bool = False) -> str:
    """Format benchmark results for display."""
    lines = []
    lines.append("=" * 60)
    lines.append("CipherQC Benchmark Results")
    lines.append("=" * 60)
    lines.append("")

    # Overall metrics
    lines.append("OVERALL METRICS")
    lines.append("-" * 40)
    lines.append(f"  Precision: {summary.precision * 100:.1f}%")
    lines.append(f"  Recall:    {summary.recall * 100:.1f}%")
    lines.append(f"  F1 Score:  {summary.f1 * 100:.1f}%")
    tp = summary.total_true_positives
    fp = summary.total_false_positives
    fn = summary.total_false_negatives
    lines.append(f"  TP: {tp}  FP: {fp}  FN: {fn}")
    lines.append("")

    # Per-layer metrics
    lines.append("BY LAYER")
    lines.append("-" * 40)
    for layer, result in sorted(summary.results_by_layer.items()):
        p, r, f1 = result.precision * 100, result.recall * 100, result.f1 * 100
        lines.append(f"  {layer:12} P: {p:5.1f}%  R: {r:5.1f}%  F1: {f1:5.1f}%")
    lines.append("")

    # Per-fixture metrics
    lines.append("BY FIXTURE")
    lines.append("-" * 40)
    for fixture, result in sorted(summary.results_by_fixture.items()):
        p, r, f1 = result.precision * 100, result.recall * 100, result.f1 * 100
        tp, fp, fn = result.true_positives, result.false_positives, result.false_negatives
        stats = f"(TP:{tp} FP:{fp} FN:{fn})"
        lines.append(f"  {fixture:12} P: {p:5.1f}%  R: {r:5.1f}%  F1: {f1:5.1f}%  {stats}")

    if verbose:
        lines.append("")
        lines.append("DETAILS")
        lines.append("-" * 40)
        for fixture, result in sorted(summary.results_by_fixture.items()):
            for finding in result.findings:
                status = finding.get("status", "?")
                fid = finding.get("id", finding.get("detected", {}).get("file", "unknown"))
                lines.append(f"  [{status}] {fixture}/{fid}")

    lines.append("")
    lines.append("=" * 60)
    return "\n".join(lines)


def to_json(summary: BenchmarkSummary) -> dict[str, Any]:
    """Convert benchmark results to JSON-serializable dict."""
    return {
        "overall": {
            "precision": summary.precision,
            "recall": summary.recall,
            "f1": summary.f1,
            "true_positives": summary.total_true_positives,
            "false_positives": summary.total_false_positives,
            "false_negatives": summary.total_false_negatives,
        },
        "by_layer": {
            layer: {
                "precision": result.precision,
                "recall": result.recall,
                "f1": result.f1,
                "true_positives": result.true_positives,
                "false_positives": result.false_positives,
                "false_negatives": result.false_negatives,
            }
            for layer, result in summary.results_by_layer.items()
        },
        "by_fixture": {
            fixture: {
                "precision": result.precision,
                "recall": result.recall,
                "f1": result.f1,
                "true_positives": result.true_positives,
                "false_positives": result.false_positives,
                "false_negatives": result.false_negatives,
            }
            for fixture, result in summary.results_by_fixture.items()
        },
    }


if __name__ == "__main__":
    import sys

    fixtures_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("benchmarks/fixtures")
    summary = run_benchmark(fixtures_path)
    print(format_results(summary, verbose=True))

    # Output JSON for CI
    output_path = Path("benchmark-results.json")
    with open(output_path, "w") as f:
        json.dump(to_json(summary), f, indent=2)
    print(f"\nResults written to {output_path}")
