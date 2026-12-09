"""Config file parsers for crypto discovery.

Parses nginx, sshd_config, java.security for crypto settings.
"""

import re
import uuid
from pathlib import Path
from typing import Iterator

from cipherqc.core.model.assets import AssetType, CryptoAsset, Primitive
from cipherqc.core.model.findings import (
    Finding,
    Layer,
    Reachability,
    Usage,
)
from cipherqc.core.model.location import Evidence, Location


def parse_nginx(path: Path, scan_id: str) -> Iterator[Finding]:
    """Parse nginx config for crypto settings."""
    if not path.exists():
        return

    content = path.read_text(errors="replace")
    lines = content.splitlines()

    # ssl_protocols - check for old TLS versions
    for i, line in enumerate(lines):
        line_stripped = line.strip()
        if line_stripped.startswith("#"):
            continue

        # ssl_protocols TLSv1 TLSv1.1 TLSv1.2 TLSv1.3
        match = re.match(r"ssl_protocols\s+(.+?);", line_stripped)
        if match:
            protocols = match.group(1).split()
            weak_protocols = [p for p in protocols if p in ("SSLv2", "SSLv3", "TLSv1", "TLSv1.1")]
            if weak_protocols:
                yield _make_config_finding(
                    path=path,
                    line=i + 1,
                    snippet=line_stripped,
                    algorithm=f"TLS ({', '.join(weak_protocols)})",
                    primitive=Primitive.OTHER,
                    usage=Usage.KEY_ESTABLISHMENT,
                    rule_id="NGINX-TLS-WEAK",
                    scan_id=scan_id,
                    message=f"Weak TLS protocols enabled: {', '.join(weak_protocols)}",
                )

        # ssl_ciphers - check for weak ciphers
        match = re.match(r"ssl_ciphers\s+['\"]?(.+?)['\"]?;", line_stripped)
        if match:
            ciphers = match.group(1)
            weak_patterns = ["DES", "RC4", "MD5", "EXPORT", "NULL", "aNULL", "eNULL"]
            for weak in weak_patterns:
                if weak in ciphers.upper():
                    yield _make_config_finding(
                        path=path,
                        line=i + 1,
                        snippet=line_stripped,
                        algorithm=weak,
                        primitive=Primitive.BLOCK_CIPHER,
                        usage=Usage.ENCRYPTION,
                        rule_id="NGINX-CIPHER-WEAK",
                        scan_id=scan_id,
                        message=f"Weak cipher pattern in ssl_ciphers: {weak}",
                    )
                    break

        # ssl_ecdh_curve - check for curves
        match = re.match(r"ssl_ecdh_curve\s+(.+?);", line_stripped)
        if match:
            curves = match.group(1).split(":")
            for curve in curves:
                curve_clean = curve.strip()
                if curve_clean and not curve_clean.startswith("X25519MLKEM"):
                    yield _make_config_finding(
                        path=path,
                        line=i + 1,
                        snippet=line_stripped,
                        algorithm=curve_clean,
                        primitive=Primitive.KEY_AGREE,
                        usage=Usage.KEY_ESTABLISHMENT,
                        rule_id="NGINX-ECDH-CLASSICAL",
                        scan_id=scan_id,
                        message=f"Classical ECDH curve without PQ hybrid: {curve_clean}",
                    )


def parse_sshd_config(path: Path, scan_id: str) -> Iterator[Finding]:
    """Parse sshd_config for crypto settings."""
    if not path.exists():
        return

    content = path.read_text(errors="replace")
    lines = content.splitlines()

    for i, line in enumerate(lines):
        line_stripped = line.strip()
        if line_stripped.startswith("#") or not line_stripped:
            continue

        # KexAlgorithms
        match = re.match(r"KexAlgorithms\s+(.+)", line_stripped, re.IGNORECASE)
        if match:
            kex_list = [k.strip() for k in match.group(1).split(",")]
            has_pq = any("mlkem" in k.lower() or "sntrup" in k.lower() for k in kex_list)
            classical_kex = [k for k in kex_list if "mlkem" not in k.lower() and "sntrup" not in k.lower()]
            if classical_kex and not has_pq:
                yield _make_config_finding(
                    path=path,
                    line=i + 1,
                    snippet=line_stripped,
                    algorithm=classical_kex[0],
                    primitive=Primitive.KEY_AGREE,
                    usage=Usage.KEY_ESTABLISHMENT,
                    rule_id="SSHD-KEX-CLASSICAL",
                    scan_id=scan_id,
                    message=f"SSH KEX without post-quantum: {', '.join(classical_kex[:3])}",
                )

        # HostKeyAlgorithms
        match = re.match(r"HostKeyAlgorithms\s+(.+)", line_stripped, re.IGNORECASE)
        if match:
            algos = [a.strip() for a in match.group(1).split(",")]
            vuln_algos = [a for a in algos if _is_pq_vulnerable_ssh_algo(a)]
            if vuln_algos:
                yield _make_config_finding(
                    path=path,
                    line=i + 1,
                    snippet=line_stripped,
                    algorithm=vuln_algos[0],
                    primitive=Primitive.SIGNATURE,
                    usage=Usage.SIGNATURE,
                    rule_id="SSHD-HOSTKEY-CLASSICAL",
                    scan_id=scan_id,
                    message=f"Classical SSH host key algorithm: {vuln_algos[0]}",
                )

        # Ciphers
        match = re.match(r"Ciphers\s+(.+)", line_stripped, re.IGNORECASE)
        if match:
            ciphers = [c.strip() for c in match.group(1).split(",")]
            weak_ciphers = [c for c in ciphers if _is_weak_ssh_cipher(c)]
            if weak_ciphers:
                yield _make_config_finding(
                    path=path,
                    line=i + 1,
                    snippet=line_stripped,
                    algorithm=weak_ciphers[0],
                    primitive=Primitive.BLOCK_CIPHER,
                    usage=Usage.ENCRYPTION,
                    rule_id="SSHD-CIPHER-WEAK",
                    scan_id=scan_id,
                    message=f"Weak SSH cipher: {weak_ciphers[0]}",
                )


def parse_java_security(path: Path, scan_id: str) -> Iterator[Finding]:
    """Parse java.security or jdk.tls properties for crypto settings."""
    if not path.exists():
        return

    content = path.read_text(errors="replace")
    lines = content.splitlines()

    for i, line in enumerate(lines):
        line_stripped = line.strip()
        if line_stripped.startswith("#") or not line_stripped:
            continue

        # jdk.tls.namedGroups - TLS key exchange groups
        if line_stripped.startswith("jdk.tls.namedGroups"):
            match = re.match(r"jdk\.tls\.namedGroups\s*=\s*(.+)", line_stripped)
            if match:
                groups = [g.strip() for g in match.group(1).split(",")]
                has_pq = any("mlkem" in g.lower() for g in groups)
                if not has_pq:
                    classical = [g for g in groups if g]
                    yield _make_config_finding(
                        path=path,
                        line=i + 1,
                        snippet=line_stripped,
                        algorithm=classical[0] if classical else "default",
                        primitive=Primitive.KEY_AGREE,
                        usage=Usage.KEY_ESTABLISHMENT,
                        rule_id="JAVA-TLS-GROUPS-CLASSICAL",
                        scan_id=scan_id,
                        message="jdk.tls.namedGroups without ML-KEM hybrid",
                    )

        # jdk.tls.disabledAlgorithms - should disable weak algorithms
        if line_stripped.startswith("jdk.tls.disabledAlgorithms"):
            match = re.match(r"jdk\.tls\.disabledAlgorithms\s*=\s*(.+)", line_stripped)
            if match:
                disabled = match.group(1).upper()
                should_disable = ["MD5", "RC4", "DES", "3DES"]
                not_disabled = [alg for alg in should_disable if alg not in disabled]
                if not_disabled:
                    yield _make_config_finding(
                        path=path,
                        line=i + 1,
                        snippet=line_stripped,
                        algorithm=not_disabled[0],
                        primitive=Primitive.BLOCK_CIPHER,
                        usage=Usage.ENCRYPTION,
                        rule_id="JAVA-TLS-WEAK-ENABLED",
                        scan_id=scan_id,
                        message=f"Weak algorithms not disabled: {', '.join(not_disabled)}",
                    )


def scan_configs(target: Path, scan_id: str) -> list[Finding]:
    """Scan directory for config files."""
    findings: list[Finding] = []

    config_patterns = {
        "nginx.conf": parse_nginx,
        "sshd_config": parse_sshd_config,
        "java.security": parse_java_security,
    }

    if target.is_file():
        for name, parser in config_patterns.items():
            if target.name == name or target.name.endswith(f"/{name}"):
                findings.extend(parser(target, scan_id))
        return findings

    for pattern, parser in config_patterns.items():
        for config_file in target.rglob(pattern):
            if _should_skip_path(config_file):
                continue
            findings.extend(parser(config_file, scan_id))

    # Also check common config directories
    common_paths = [
        target / "etc" / "nginx" / "nginx.conf",
        target / "etc" / "ssh" / "sshd_config",
        target / "conf" / "nginx.conf",
        target / ".ssh" / "sshd_config",
    ]
    for config_path in common_paths:
        if config_path.exists():
            for name, parser in config_patterns.items():
                if config_path.name == name:
                    findings.extend(parser(config_path, scan_id))

    return findings


def _make_config_finding(
    path: Path,
    line: int,
    snippet: str,
    algorithm: str,
    primitive: Primitive,
    usage: Usage,
    rule_id: str,
    scan_id: str,
    message: str,
) -> Finding:
    """Create a finding from config detection."""
    return Finding(
        id=str(uuid.uuid4()),
        scan_id=scan_id,
        asset=CryptoAsset(
            id=str(uuid.uuid4()),
            asset_type=AssetType.ALGORITHM,
            name=f"{algorithm} ({message})",
            algorithm_name=algorithm,
            primitive=primitive,
        ),
        location=Location(
            file_path=str(path),
            line=line,
            end_line=line,
        ),
        evidence=Evidence.create(
            snippet=snippet[:500],
            tool="config-parser",
            rule_id=rule_id,
        ),
        layer=Layer.CONFIG,
        usage=usage,
        reachability=Reachability.PROD,
        rule_id=rule_id,
    )


def _is_pq_vulnerable_ssh_algo(algo: str) -> bool:
    """Check if SSH algorithm is PQ-vulnerable."""
    algo_lower = algo.lower()
    pq_vulnerable = ["rsa", "ecdsa", "ed25519", "ed448", "dsa"]
    return any(v in algo_lower for v in pq_vulnerable)


def _is_weak_ssh_cipher(cipher: str) -> bool:
    """Check if SSH cipher is classically weak."""
    cipher_lower = cipher.lower()
    weak = ["des", "3des", "rc4", "arcfour", "blowfish", "cast"]
    return any(w in cipher_lower for w in weak)


def _should_skip_path(path: Path) -> bool:
    """Check if path should be skipped."""
    skip_dirs = {"node_modules", ".git", "__pycache__", "vendor", ".venv", "venv"}
    return any(part in skip_dirs for part in path.parts)
