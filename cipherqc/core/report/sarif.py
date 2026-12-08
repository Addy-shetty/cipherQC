"""SARIF 2.1.0 output for CipherQC scan results.

Generates Static Analysis Results Interchange Format output compatible with
GitHub Advanced Security, VS Code SARIF Viewer, and other SARIF consumers.
"""

import json
from pathlib import Path

from cipherqc.core.discover.scanner import ScanResult
from cipherqc.core.model.findings import Finding

SARIF_VERSION = "2.1.0"
SARIF_SCHEMA = "https://raw.githubusercontent.com/oasis-tcs/sarif-spec/master/Schemata/sarif-schema-2.1.0.json"

TOOL_NAME = "CipherQC"
TOOL_ORGANIZATION = "CipherQC"
TOOL_VERSION = "0.1.0"


def _severity_to_sarif_level(severity: str) -> str:
    """Map CipherQC severity to SARIF level."""
    return {
        "Critical": "error",
        "High": "error",
        "Medium": "warning",
        "Low": "note",
    }.get(severity, "warning")


def _build_rule(finding: Finding) -> dict:
    """Build SARIF rule definition from finding."""
    algo = finding.asset.algorithm_name or finding.asset.name
    return {
        "id": finding.rule_id,
        "name": finding.rule_id.replace("-", " ").title(),
        "shortDescription": {
            "text": f"Quantum-vulnerable cryptography: {algo}"
        },
        "fullDescription": {
            "text": (
                f"Detected {finding.asset.algorithm_name or finding.asset.name} usage "
                f"which is vulnerable to quantum computing attacks. "
                f"Usage type: {finding.usage.value}. Layer: {finding.layer.value}."
            )
        },
        "helpUri": f"https://cipherqc.io/rules/{finding.rule_id}",
        "properties": {
            "tags": ["security", "pqc", "cryptography", finding.usage.value],
            "precision": "high" if finding.reachability.value == "prod" else "medium",
            "security-severity": str(min(finding.risk_score / 10, 10)),
        },
    }


def _build_result(finding: Finding) -> dict:
    """Build SARIF result from finding."""
    result = {
        "ruleId": finding.rule_id,
        "level": _severity_to_sarif_level(finding.severity),
        "message": {
            "text": (
                f"Found {finding.asset.algorithm_name or finding.asset.name} "
                f"({finding.usage.value}) which requires migration to post-quantum algorithms. "
                f"Risk score: {finding.risk_score}/100."
            )
        },
        "locations": [
            {
                "physicalLocation": {
                    "artifactLocation": {
                        "uri": finding.location.file_path,
                        "uriBaseId": "%SRCROOT%",
                    },
                    "region": {
                        "startLine": finding.location.line,
                        "endLine": finding.location.end_line or finding.location.line,
                    },
                }
            }
        ],
        "fingerprints": {
            "cipherqc/v1": finding.fingerprint,
        },
        "partialFingerprints": {
            "primaryLocationLineHash": finding.evidence.snippet_hash,
        },
        "properties": {
            "risk_score": finding.risk_score,
            "risk_factors": finding.risk_factors,
            "severity": finding.severity,
            "layer": finding.layer.value,
            "usage": finding.usage.value,
            "reachability": finding.reachability.value,
            "is_quantum_safe": finding.asset.is_quantum_safe,
        },
    }

    if finding.fix_tier:
        result["properties"]["fix_tier"] = finding.fix_tier.value

    return result


def to_sarif(scan_result: ScanResult) -> dict:
    """Convert scan result to SARIF 2.1.0 format.

    Args:
        scan_result: CipherQC scan result

    Returns:
        SARIF document as dict
    """
    # Deduplicate rules by rule_id
    rules_map: dict[str, dict] = {}
    for finding in scan_result.findings:
        if finding.rule_id not in rules_map:
            rules_map[finding.rule_id] = _build_rule(finding)

    sarif = {
        "$schema": SARIF_SCHEMA,
        "version": SARIF_VERSION,
        "runs": [
            {
                "tool": {
                    "driver": {
                        "name": TOOL_NAME,
                        "organization": TOOL_ORGANIZATION,
                        "version": TOOL_VERSION,
                        "informationUri": "https://cipherqc.io",
                        "rules": list(rules_map.values()),
                    }
                },
                "results": [_build_result(f) for f in scan_result.findings],
                "invocations": [
                    {
                        "executionSuccessful": True,
                        "startTimeUtc": scan_result.started_at,
                        "endTimeUtc": scan_result.completed_at,
                    }
                ],
                "properties": {
                    "scan_id": scan_result.scan_id,
                    "profile": scan_result.profile,
                    "summary": scan_result.summary,
                },
            }
        ],
    }

    return sarif


def write_sarif(scan_result: ScanResult, output_path: Path) -> None:
    """Write scan result to SARIF file.

    Args:
        scan_result: CipherQC scan result
        output_path: Path to write SARIF file
    """
    sarif = to_sarif(scan_result)

    with open(output_path, "w") as f:
        json.dump(sarif, f, indent=2)
