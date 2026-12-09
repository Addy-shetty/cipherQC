"""Tier 1: Deterministic rewrites for config files and simple code patterns.

Tier 1 fixes are safe, predictable transformations that don't require LLM assistance.
They use pattern matching and direct replacement.
"""

import re
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path

from cipherqc.core.model.findings import Finding


@dataclass
class FixResult:
    """Result of a fix attempt."""

    success: bool
    file_path: str
    original: str
    fixed: str
    description: str
    error: str | None = None


# Config fix rules: pattern -> replacement
CONFIG_FIXES = {
    # nginx: upgrade TLS ciphers
    "nginx": [
        {
            "pattern": r"ssl_ciphers\s+[^;]+;",
            "replacement": (
                "ssl_ciphers ECDHE-ECDSA-AES256-GCM-SHA384:"
                "ECDHE-RSA-AES256-GCM-SHA384:"
                "ECDHE-ECDSA-CHACHA20-POLY1305:"
                "ECDHE-RSA-CHACHA20-POLY1305;"
            ),
            "description": "Upgrade to TLS 1.3 compatible cipher suite",
        },
        {
            "pattern": r"ssl_protocols\s+[^;]+;",
            "replacement": "ssl_protocols TLSv1.2 TLSv1.3;",
            "description": "Enable TLS 1.3 and disable older protocols",
        },
    ],
    # sshd_config: upgrade KEX algorithms
    "sshd": [
        {
            "pattern": r"^KexAlgorithms\s+.*$",
            "replacement": (
                "KexAlgorithms sntrup761x25519-sha512@openssh.com,"
                "curve25519-sha256,curve25519-sha256@libssh.org"
            ),
            "description": "Enable hybrid PQC key exchange (sntrup761+x25519)",
            "flags": re.MULTILINE,
        },
        {
            "pattern": r"^Ciphers\s+.*$",
            "replacement": (
                "Ciphers chacha20-poly1305@openssh.com,"
                "aes256-gcm@openssh.com,aes128-gcm@openssh.com"
            ),
            "description": "Use AEAD ciphers only",
            "flags": re.MULTILINE,
        },
        {
            "pattern": r"^MACs\s+.*$",
            "replacement": "MACs hmac-sha2-512-etm@openssh.com,hmac-sha2-256-etm@openssh.com",
            "description": "Use encrypt-then-MAC modes",
            "flags": re.MULTILINE,
        },
    ],
    # java.security: add PQC providers
    "java_security": [
        {
            "pattern": r"(jdk\.tls\.namedGroups=)[^\n]+",
            "replacement": r"\1x25519_mlkem768,secp256r1,secp384r1,secp521r1,x25519,x448",
            "description": "Add ML-KEM-768 hybrid to TLS named groups",
        },
    ],
}


def detect_config_type(file_path: Path) -> str | None:
    """Detect the type of config file."""
    name = file_path.name.lower()

    if "nginx" in name or name.endswith(".conf"):
        content = file_path.read_text()
        if "ssl_" in content or "server {" in content:
            return "nginx"

    if name == "sshd_config" or "sshd" in name:
        return "sshd"

    if name == "java.security" or "java.security" in str(file_path):
        return "java_security"

    return None


def apply_config_fix(file_path: Path, finding: Finding) -> FixResult | None:  # noqa: ARG001
    """Apply a Tier 1 fix to a config file."""
    config_type = detect_config_type(file_path)
    if not config_type or config_type not in CONFIG_FIXES:
        return None

    original = file_path.read_text()
    fixed = original
    descriptions = []

    for rule in CONFIG_FIXES[config_type]:
        flags = rule.get("flags", 0)
        if re.search(rule["pattern"], fixed, flags):
            fixed = re.sub(rule["pattern"], rule["replacement"], fixed, flags=flags)
            descriptions.append(rule["description"])

    if fixed == original:
        return None

    return FixResult(
        success=True,
        file_path=str(file_path),
        original=original,
        fixed=fixed,
        description="; ".join(descriptions),
    )


def apply_astgrep_fix(file_path: Path, rule_file: Path) -> FixResult | None:
    """Apply an ast-grep rewrite rule to a code file."""
    if not shutil.which("ast-grep"):
        return FixResult(
            success=False,
            file_path=str(file_path),
            original="",
            fixed="",
            description="",
            error="ast-grep not installed",
        )

    original = file_path.read_text()

    try:
        subprocess.run(
            ["ast-grep", "scan", "--rule", str(rule_file), "--rewrite", str(file_path)],
            capture_output=True,
            text=True,
            timeout=30,
        )

        fixed = file_path.read_text()

        if fixed != original:
            return FixResult(
                success=True,
                file_path=str(file_path),
                original=original,
                fixed=fixed,
                description=f"Applied ast-grep rule: {rule_file.name}",
            )
    except subprocess.TimeoutExpired:
        return FixResult(
            success=False,
            file_path=str(file_path),
            original=original,
            fixed=original,
            description="",
            error="ast-grep timed out",
        )
    except Exception as e:
        return FixResult(
            success=False,
            file_path=str(file_path),
            original=original,
            fixed=original,
            description="",
            error=str(e),
        )

    return None


def generate_fix(finding: Finding, repo_root: Path) -> FixResult | None:
    """Generate a Tier 1 fix for a finding if possible."""
    file_path = repo_root / finding.location.file

    if not file_path.exists():
        return None

    # Try config fix first
    config_result = apply_config_fix(file_path, finding)
    if config_result:
        return config_result

    # Check for matching ast-grep rule
    rules_dir = Path(__file__).parent.parent.parent.parent / "rules" / "astgrep"
    if rules_dir.exists():
        for rule_file in rules_dir.glob("*.yaml"):
            if finding.rule_id and finding.rule_id in rule_file.stem:
                result = apply_astgrep_fix(file_path, rule_file)
                if result and result.success:
                    return result

    return None


def can_tier1_fix(finding: Finding) -> bool:
    """Check if a finding can be fixed with Tier 1 (deterministic rewrite)."""
    # Config files are Tier 1 candidates
    config_patterns = [
        "nginx",
        "sshd_config",
        "java.security",
        ".conf",
        "terraform",
        ".tf",
        "docker-compose",
        "kubernetes",
    ]
    file_lower = finding.location.file.lower()
    if any(p in file_lower for p in config_patterns):
        return True

    # Simple algorithm replacements with ast-grep rules
    tier1_algorithms = [
        "MD5",
        "SHA1",
        "DES",
        "3DES",
        "RC4",  # Classically weak
    ]
    return finding.algorithm in tier1_algorithms
