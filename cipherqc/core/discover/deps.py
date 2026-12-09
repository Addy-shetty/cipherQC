"""Dependency checker for PQC-capable library versions.

Checks package manifests for crypto libraries that need PQC upgrades.
"""

import json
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

# Minimum versions with ML-KEM / ML-DSA support
# Format: library_name -> (min_version, notes)
PQC_VERSIONS = {
    # Java
    "bouncycastle": ("1.78", "ML-KEM, ML-DSA support"),
    "org.bouncycastle:bcprov-jdk18on": ("1.78", "ML-KEM, ML-DSA in jdk18on"),
    "org.bouncycastle:bcprov-jdk15on": ("1.78", "ML-KEM, ML-DSA in jdk15on"),
    # Python
    "cryptography": ("44.0.0", "ML-KEM support (pyca/cryptography)"),
    "liboqs-python": ("0.9.0", "Full PQC via liboqs"),
    "pqcrypto": ("0.1.0", "PQC bindings"),
    # Go - tracked by Go version, not module
    # OpenSSL
    "openssl": ("3.5.0", "ML-KEM, ML-DSA in OpenSSL"),
    # Node.js - tracked by node version
    # .NET - tracked by runtime version
}

# Libraries that handle crypto but lack PQC
CRYPTO_LIBS_NO_PQC = {
    # Python
    "pycryptodome": "No PQC support - consider cryptography >= 44.0.0",
    "pycryptodomex": "No PQC support - consider cryptography >= 44.0.0",
    "pynacl": "No PQC support - only classical (NaCl)",
    "ecdsa": "Classical ECDSA only - no PQC",
    "rsa": "Classical RSA only - no PQC",
    "pyopenssl": "Wrapper for OpenSSL - check OpenSSL version",
    # JavaScript
    "node-forge": "No PQC support",
    "crypto-js": "No PQC support - only classical",
    "jsrsasign": "Classical RSA/ECDSA only",
    "jose": "JWT library - check algorithm config",
    "jsonwebtoken": "JWT library - check algorithm config",
    # Java
    "jasypt": "No PQC support",
}


def scan_deps(target: Path, scan_id: str) -> list[Finding]:
    """Scan directory for dependency manifests."""
    findings: list[Finding] = []

    if target.is_file():
        findings.extend(_parse_manifest(target, scan_id))
        return findings

    manifest_files = [
        "requirements.txt",
        "setup.py",
        "pyproject.toml",
        "Pipfile",
        "package.json",
        "package-lock.json",
        "pom.xml",
        "build.gradle",
        "build.gradle.kts",
        "go.mod",
        "Cargo.toml",
        "*.csproj",
    ]

    for pattern in manifest_files:
        if "*" in pattern:
            for file_path in target.rglob(pattern):
                if _should_skip_path(file_path):
                    continue
                findings.extend(_parse_manifest(file_path, scan_id))
        else:
            for file_path in target.rglob(pattern):
                if _should_skip_path(file_path):
                    continue
                findings.extend(_parse_manifest(file_path, scan_id))

    return findings


def _parse_manifest(path: Path, scan_id: str) -> Iterator[Finding]:
    """Parse a dependency manifest file."""
    name = path.name.lower()

    try:
        content = path.read_text(errors="replace")
    except (OSError, PermissionError):
        return

    if name == "requirements.txt":
        yield from _parse_requirements_txt(path, content, scan_id)
    elif name == "pyproject.toml":
        yield from _parse_pyproject_toml(path, content, scan_id)
    elif name == "package.json":
        yield from _parse_package_json(path, content, scan_id)
    elif name == "pom.xml":
        yield from _parse_pom_xml(path, content, scan_id)
    elif name in ("build.gradle", "build.gradle.kts"):
        yield from _parse_gradle(path, content, scan_id)
    elif name == "go.mod":
        yield from _parse_go_mod(path, content, scan_id)


def _parse_requirements_txt(path: Path, content: str, scan_id: str) -> Iterator[Finding]:
    """Parse Python requirements.txt."""
    for i, line in enumerate(content.splitlines()):
        line = line.strip()
        if not line or line.startswith("#") or line.startswith("-"):
            continue

        # Parse package==version or package>=version etc.
        match = re.match(r"([a-zA-Z0-9_-]+)\s*([<>=!~]+)?\s*([\d.]+)?", line)
        if not match:
            continue

        pkg_name = match.group(1).lower()
        version = match.group(3)

        finding = _check_python_dep(path, i + 1, line, pkg_name, version, scan_id)
        if finding:
            yield finding


def _parse_pyproject_toml(path: Path, content: str, scan_id: str) -> Iterator[Finding]:
    """Parse pyproject.toml dependencies."""
    # Simple regex parsing - not full TOML
    in_deps = False
    for i, line in enumerate(content.splitlines()):
        if "[project.dependencies]" in line or "[tool.poetry.dependencies]" in line:
            in_deps = True
            continue
        if in_deps and line.startswith("["):
            in_deps = False
            continue

        if in_deps:
            # Match "package = "^1.2.3"" or "package = {version = "1.2.3"}"
            match = re.match(r'([a-zA-Z0-9_-]+)\s*=\s*["\'^~>=<]*([0-9.]+)?', line)
            if match:
                pkg_name = match.group(1).lower()
                version = match.group(2)
                finding = _check_python_dep(path, i + 1, line.strip(), pkg_name, version, scan_id)
                if finding:
                    yield finding


def _parse_package_json(path: Path, content: str, scan_id: str) -> Iterator[Finding]:
    """Parse package.json dependencies."""
    try:
        data = json.loads(content)
    except json.JSONDecodeError:
        return

    all_deps = {}
    for key in ("dependencies", "devDependencies", "peerDependencies"):
        all_deps.update(data.get(key, {}))

    for pkg_name, version_spec in all_deps.items():
        pkg_lower = pkg_name.lower()
        if pkg_lower in CRYPTO_LIBS_NO_PQC:
            version = _extract_version(version_spec)
            yield _make_dep_finding(
                path=path,
                line=1,
                snippet=f'"{pkg_name}": "{version_spec}"',
                library=pkg_name,
                version=version,
                rule_id="DEP-JS-NO-PQC",
                scan_id=scan_id,
                message=CRYPTO_LIBS_NO_PQC[pkg_lower],
            )


def _parse_pom_xml(path: Path, content: str, scan_id: str) -> Iterator[Finding]:
    """Parse Maven pom.xml for BouncyCastle and other crypto deps."""
    # Simple regex for groupId:artifactId:version
    bc_pattern = r"<groupId>org\.bouncycastle</groupId>\s*<artifactId>([^<]+)</artifactId>\s*<version>([^<]+)</version>"
    for match in re.finditer(bc_pattern, content, re.DOTALL):
        artifact = match.group(1)
        version = match.group(2)
        min_version = "1.78"

        if _version_less_than(version, min_version):
            yield _make_dep_finding(
                path=path,
                line=1,
                snippet=f"org.bouncycastle:{artifact}:{version}",
                library=f"org.bouncycastle:{artifact}",
                version=version,
                rule_id="DEP-JAVA-BC-OLD",
                scan_id=scan_id,
                message=f"BouncyCastle {version} < {min_version} (needs upgrade for ML-KEM/ML-DSA)",
            )


def _parse_gradle(path: Path, content: str, scan_id: str) -> Iterator[Finding]:
    """Parse Gradle build file for crypto dependencies."""
    # Match implementation 'org.bouncycastle:bcprov-jdk18on:1.77'
    bc_pattern = r"['\"]org\.bouncycastle:([^:]+):([^'\"]+)['\"]"
    for match in re.finditer(bc_pattern, content):
        artifact = match.group(1)
        version = match.group(2)
        min_version = "1.78"

        if _version_less_than(version, min_version):
            yield _make_dep_finding(
                path=path,
                line=1,
                snippet=f"org.bouncycastle:{artifact}:{version}",
                library=f"org.bouncycastle:{artifact}",
                version=version,
                rule_id="DEP-JAVA-BC-OLD",
                scan_id=scan_id,
                message=f"BouncyCastle {version} < {min_version} (needs upgrade for ML-KEM/ML-DSA)",
            )


def _parse_go_mod(path: Path, content: str, scan_id: str) -> Iterator[Finding]:
    """Parse go.mod for Go version."""
    # Check Go version - ML-KEM support in Go 1.24+
    match = re.search(r"^go\s+(\d+\.\d+)", content, re.MULTILINE)
    if match:
        go_version = match.group(1)
        if _version_less_than(go_version, "1.24"):
            yield _make_dep_finding(
                path=path,
                line=1,
                snippet=f"go {go_version}",
                library="go",
                version=go_version,
                rule_id="DEP-GO-OLD",
                scan_id=scan_id,
                message=f"Go {go_version} < 1.24 (needs upgrade for crypto/mlkem)",
            )


def _check_python_dep(
    path: Path, line: int, snippet: str, pkg_name: str, version: str | None, scan_id: str
) -> Finding | None:
    """Check a Python dependency."""
    # Check if it's a crypto lib with no PQC
    if pkg_name in CRYPTO_LIBS_NO_PQC:
        return _make_dep_finding(
            path=path,
            line=line,
            snippet=snippet,
            library=pkg_name,
            version=version,
            rule_id="DEP-PY-NO-PQC",
            scan_id=scan_id,
            message=CRYPTO_LIBS_NO_PQC[pkg_name],
        )

    # Check if it's a crypto lib that needs version bump
    if pkg_name == "cryptography" and version:
        min_version = "44.0.0"
        if _version_less_than(version, min_version):
            return _make_dep_finding(
                path=path,
                line=line,
                snippet=snippet,
                library=pkg_name,
                version=version,
                rule_id="DEP-PY-CRYPTO-OLD",
                scan_id=scan_id,
                message=f"cryptography {version} < {min_version} (needs upgrade for ML-KEM)",
            )

    return None


def _make_dep_finding(
    path: Path,
    line: int,
    snippet: str,
    library: str,
    version: str | None,
    rule_id: str,
    scan_id: str,
    message: str,
) -> Finding:
    """Create a finding from dependency analysis."""
    name = f"{library}"
    if version:
        name += f"@{version}"
    name += f" ({message})"

    return Finding(
        id=str(uuid.uuid4()),
        scan_id=scan_id,
        asset=CryptoAsset(
            id=str(uuid.uuid4()),
            asset_type=AssetType.RELATED_CRYPTO_MATERIAL,
            name=name,
            algorithm_name=library,
            primitive=Primitive.UNKNOWN,
        ),
        location=Location(
            file_path=str(path),
            line=line,
            end_line=line,
        ),
        evidence=Evidence.create(
            snippet=snippet[:500],
            tool="deps-checker",
            rule_id=rule_id,
        ),
        layer=Layer.DEPENDENCY,
        usage=Usage.AGILITY_BLOCKER,
        reachability=Reachability.PROD,
        rule_id=rule_id,
    )


def _extract_version(version_spec: str) -> str | None:
    """Extract version number from npm version spec."""
    match = re.search(r"(\d+\.\d+\.\d+)", version_spec)
    return match.group(1) if match else None


def _version_less_than(v1: str | None, v2: str) -> bool:
    """Compare semantic versions."""
    if not v1:
        return True

    try:
        parts1 = [int(x) for x in re.split(r"[.-]", v1)[:3]]
        parts2 = [int(x) for x in re.split(r"[.-]", v2)[:3]]
        while len(parts1) < 3:
            parts1.append(0)
        while len(parts2) < 3:
            parts2.append(0)
        return parts1 < parts2
    except ValueError:
        return False


def _should_skip_path(path: Path) -> bool:
    """Check if path should be skipped."""
    skip_dirs = {"node_modules", ".git", "__pycache__", "vendor", ".venv", "venv"}
    return any(part in skip_dirs for part in path.parts)
