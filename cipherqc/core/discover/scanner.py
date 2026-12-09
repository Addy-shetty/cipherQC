"""Scanner orchestrator for CipherQC.

Coordinates all discovery adapters and produces unified scan results.
"""

import uuid
from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path

from cipherqc.core.discover.certs import scan_certs
from cipherqc.core.discover.config import scan_configs
from cipherqc.core.discover.deps import scan_deps
from cipherqc.core.discover.opengrep import run_opengrep
from cipherqc.core.model.findings import Finding
from cipherqc.core.policy.loader import load_policy
from cipherqc.core.risk.scorer import calculate_risk_score


@dataclass
class ScanResult:
    """Result of a full scan."""

    scan_id: str
    target_path: str
    profile: str
    started_at: str
    completed_at: str
    findings: list[Finding] = field(default_factory=list)
    summary: dict = field(default_factory=dict)

    def to_dict(self) -> dict:
        """Convert to dictionary for serialization."""
        return {
            "scan_id": self.scan_id,
            "target_path": self.target_path,
            "profile": self.profile,
            "started_at": self.started_at,
            "completed_at": self.completed_at,
            "findings": [f.model_dump() for f in self.findings],
            "summary": self.summary,
        }


def scan(
    target: Path,
    profile: str = "nist-ir-8547",
    exposure: str = "internal",
    data_lifetime_years: int = 5,
) -> ScanResult:
    """Run a full CipherQC scan.

    Args:
        target: Path to scan (directory or file)
        profile: Policy profile name
        exposure: Exposure level (internet, internal, offline)
        data_lifetime_years: Data protection lifetime in years

    Returns:
        ScanResult with all findings
    """
    scan_id = str(uuid.uuid4())
    started_at = datetime.now(UTC).isoformat()

    all_findings: list[Finding] = []

    # Run opengrep detection (code-level)
    opengrep_findings = run_opengrep(target, scan_id)
    all_findings.extend(opengrep_findings)

    # Run config detection (nginx, sshd, java.security)
    config_findings = scan_configs(target, scan_id)
    all_findings.extend(config_findings)

    # Run cert detection (PEM, DER, PKCS#12)
    cert_findings = scan_certs(target, scan_id)
    all_findings.extend(cert_findings)

    # Run deps detection (package manifests)
    deps_findings = scan_deps(target, scan_id)
    all_findings.extend(deps_findings)

    # Load policy for deadline year
    policy_deadline_year = None
    try:
        policy = load_policy(profile)
        if policy and policy.rules:
            for rule in policy.rules:
                if rule.deadline:
                    rule_year = rule.deadline.year
                    if policy_deadline_year is None or rule_year < policy_deadline_year:
                        policy_deadline_year = rule_year
    except FileNotFoundError:
        pass

    # Score all findings
    scored_findings: list[Finding] = []
    for finding in all_findings:
        score_result = calculate_risk_score(
            finding,
            exposure=exposure,
            data_lifetime_years=data_lifetime_years,
            policy_deadline_year=policy_deadline_year,
        )
        # Rebuild finding with score (frozen model)
        scored = Finding(
            id=finding.id,
            scan_id=finding.scan_id,
            asset=finding.asset,
            location=finding.location,
            evidence=finding.evidence,
            layer=finding.layer,
            usage=finding.usage,
            reachability=finding.reachability,
            rule_id=finding.rule_id,
            risk_score=score_result.score,
            risk_factors=score_result.factors,
            status=finding.status,
            fix_tier=finding.fix_tier,
            policy_violations=finding.policy_violations,
        )
        scored_findings.append(scored)

    # Sort by risk score descending
    scored_findings.sort(key=lambda f: f.risk_score, reverse=True)

    completed_at = datetime.now(UTC).isoformat()

    # Build summary
    severity_counts = {"Critical": 0, "High": 0, "Medium": 0, "Low": 0}
    for f in scored_findings:
        severity_counts[f.severity] += 1

    summary = {
        "total_findings": len(scored_findings),
        "by_severity": severity_counts,
        "by_layer": _count_by_attr(scored_findings, "layer"),
        "by_usage": _count_by_attr(scored_findings, "usage"),
    }

    return ScanResult(
        scan_id=scan_id,
        target_path=str(target.resolve()),
        profile=profile,
        started_at=started_at,
        completed_at=completed_at,
        findings=scored_findings,
        summary=summary,
    )


def _count_by_attr(findings: list[Finding], attr: str) -> dict[str, int]:
    """Count findings by attribute."""
    counts: dict[str, int] = {}
    for f in findings:
        attr_val = getattr(f, attr)
        val = str(attr_val.value if hasattr(attr_val, "value") else attr_val)
        counts[val] = counts.get(val, 0) + 1
    return counts
