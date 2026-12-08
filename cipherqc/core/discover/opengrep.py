"""Opengrep adapter for code-level crypto detection.

Runs opengrep rules as subprocess (GPL via subprocess isolation per ADR).
"""

import json
import subprocess
import uuid
from pathlib import Path

from cipherqc.core.model.assets import AssetType, CryptoAsset, Primitive
from cipherqc.core.model.findings import Evidence, Finding, Layer, Location, Reachability, Usage

RULES_DIR = Path(__file__).parent.parent.parent.parent / "rules" / "opengrep"


def _infer_usage(rule_id: str, algorithm: str) -> Usage:
    """Infer usage type from rule ID and algorithm."""
    rule_lower = rule_id.lower()
    algo_lower = algorithm.lower()

    if any(k in rule_lower for k in ("ecdh", "dh", "kex", "key-exchange", "key_exchange")):
        return Usage.KEY_ESTABLISHMENT
    if any(k in rule_lower for k in ("sign", "ecdsa", "rsa-sign", "dsa", "eddsa")):
        return Usage.SIGNATURE
    if any(k in rule_lower for k in ("encrypt", "cipher", "aes", "rsa-encrypt")):
        return Usage.ENCRYPTION
    if any(k in algo_lower for k in ("md5", "sha1", "sha-1", "hash")):
        return Usage.HASH
    if "jwt" in rule_lower or "jose" in rule_lower:
        if any(a in algo_lower for a in ("es", "ps", "rs")):
            return Usage.SIGNATURE
        return Usage.KEY_ESTABLISHMENT
    return Usage.SIGNATURE


def _infer_primitive(algorithm: str) -> Primitive:
    """Infer primitive from algorithm name."""
    algo_upper = algorithm.upper()

    if any(k in algo_upper for k in ("ECDH", "DH", "X25519", "X448")):
        return Primitive.KEY_AGREE
    if any(k in algo_upper for k in ("RSA", "ECDSA", "DSA", "ED25519", "ED448", "EDDSA")):
        return Primitive.SIGNATURE
    if any(k in algo_upper for k in ("MD5", "SHA1", "SHA-1", "SHA256", "SHA-256")):
        return Primitive.HASH
    if any(k in algo_upper for k in ("AES", "CHACHA")):
        return Primitive.AEAD
    return Primitive.UNKNOWN


def _extract_algorithm(rule_id: str, match_text: str) -> str:
    """Extract algorithm name from rule ID and match text."""
    if "rsa" in rule_id.lower():
        return "RSA"
    if "ecdsa" in rule_id.lower():
        return "ECDSA"
    if "ecdh" in rule_id.lower():
        return "ECDH"
    if "ed25519" in rule_id.lower():
        return "Ed25519"
    if "dsa" in rule_id.lower():
        return "DSA"
    if "md5" in rule_id.lower():
        return "MD5"
    if "sha1" in rule_id.lower() or "sha-1" in rule_id.lower():
        return "SHA-1"

    for algo in ["RS256", "RS384", "RS512", "ES256", "ES384", "ES512",
                 "PS256", "PS384", "PS512", "EdDSA", "RSA-OAEP", "ECDH-ES"]:
        if algo.lower() in match_text.lower():
            return algo

    return "RSA"


def _classify_reachability(file_path: str) -> Reachability:
    """Classify file reachability based on path."""
    path_lower = file_path.lower()

    if any(p in path_lower for p in ("/test", "/tests/", "_test.", ".test.", "spec.")):
        return Reachability.TEST
    if any(p in path_lower for p in ("/example", "/examples/", "/demo/", "/sample")):
        return Reachability.EXAMPLE
    if any(p in path_lower for p in ("/vendor/", "/node_modules/", "/third_party/")):
        return Reachability.VENDORED
    return Reachability.PROD


def run_opengrep(
    target_path: Path,
    scan_id: str,
    rules_path: Path | None = None,
) -> list[Finding]:
    """Run opengrep rules against target path.

    Args:
        target_path: Directory or file to scan
        scan_id: Unique scan identifier
        rules_path: Custom rules directory (defaults to rules/opengrep/)

    Returns:
        List of findings from opengrep matches
    """
    rules_dir = rules_path or RULES_DIR

    if not rules_dir.exists():
        return []

    rule_files = list(rules_dir.glob("*.yaml")) + list(rules_dir.glob("*.yml"))
    if not rule_files:
        return []

    findings: list[Finding] = []

    # Try opengrep first, then semgrep as fallback
    scanner_cmd = _find_scanner()
    if not scanner_cmd:
        return []

    for rule_file in rule_files:
        try:
            cmd = [scanner_cmd, "--config", str(rule_file), "--json", str(target_path)]
            result = subprocess.run(  # noqa: S603 (opengrep/semgrep is trusted CLI per ADR)
                cmd,
                capture_output=True,
                text=True,
                timeout=120,
            )

            if result.returncode == 0 and result.stdout.strip():
                output = json.loads(result.stdout)
                findings.extend(_parse_opengrep_output(output, scan_id))

        except FileNotFoundError:
            break
        except subprocess.TimeoutExpired:
            continue
        except (json.JSONDecodeError, KeyError):
            continue

    return findings


def _find_scanner() -> str | None:
    """Find available scanner command (opengrep or semgrep)."""
    import shutil

    for cmd in ["opengrep", "semgrep"]:
        if shutil.which(cmd):
            return cmd
    return None


def _parse_opengrep_output(output: dict, scan_id: str) -> list[Finding]:
    """Parse opengrep JSON output into findings."""
    findings: list[Finding] = []

    results = output.get("results", [])

    for match in results:
        rule_id = match.get("check_id", "unknown")
        file_path = match.get("path", "")
        start_line = match.get("start", {}).get("line", 1)
        end_line = match.get("end", {}).get("line", start_line)
        snippet = match.get("extra", {}).get("lines", "")
        message = match.get("extra", {}).get("message", "")

        algorithm = _extract_algorithm(rule_id, snippet + message)

        asset = CryptoAsset(
            id=str(uuid.uuid4()),
            asset_type=AssetType.ALGORITHM,
            name=algorithm,
            algorithm_name=algorithm,
            primitive=_infer_primitive(algorithm),
            is_quantum_safe=False,
        )

        location = Location(
            file_path=file_path,
            line=start_line,
            end_line=end_line,
        )

        evidence = Evidence.create(
            snippet=snippet[:500],
            tool="semgrep",
            rule_id=rule_id,
        )

        finding = Finding(
            id=str(uuid.uuid4()),
            scan_id=scan_id,
            asset=asset,
            location=location,
            evidence=evidence,
            layer=Layer.CODE,
            usage=_infer_usage(rule_id, algorithm),
            reachability=_classify_reachability(file_path),
            rule_id=rule_id,
        )

        findings.append(finding)

    return findings
