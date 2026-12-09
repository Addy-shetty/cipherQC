"""Certificate parser for crypto discovery.

Parses PEM, DER, PKCS#12 certificates and keys for crypto properties.
"""

import uuid
from datetime import UTC, datetime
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

try:
    from cryptography import x509
    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric import dsa, ec, ed25519, ed448, rsa

    CRYPTO_AVAILABLE = True
except ImportError:
    CRYPTO_AVAILABLE = False


def scan_certs(target: Path, scan_id: str) -> list[Finding]:
    """Scan directory for certificates and keys."""
    if not CRYPTO_AVAILABLE:
        return []

    findings: list[Finding] = []

    cert_extensions = {".pem", ".crt", ".cer", ".der", ".p12", ".pfx", ".key"}

    if target.is_file():
        if target.suffix.lower() in cert_extensions:
            findings.extend(_parse_cert_file(target, scan_id))
        return findings

    for file_path in target.rglob("*"):
        if file_path.suffix.lower() not in cert_extensions:
            continue
        if _should_skip_path(file_path):
            continue
        findings.extend(_parse_cert_file(file_path, scan_id))

    return findings


def _parse_cert_file(path: Path, scan_id: str) -> Iterator[Finding]:
    """Parse a certificate or key file."""
    try:
        content = path.read_bytes()
    except (OSError, PermissionError):
        return

    # Try to parse as X.509 certificate
    yield from _try_parse_x509(path, content, scan_id)

    # Try to parse as private key
    yield from _try_parse_private_key(path, content, scan_id)


def _try_parse_x509(path: Path, content: bytes, scan_id: str) -> Iterator[Finding]:
    """Try to parse content as X.509 certificate."""
    cert = None

    # Try PEM format
    try:
        cert = x509.load_pem_x509_certificate(content)
    except Exception:
        pass

    # Try DER format
    if cert is None:
        try:
            cert = x509.load_der_x509_certificate(content)
        except Exception:
            pass

    if cert is None:
        return

    # Extract key info
    public_key = cert.public_key()
    algo_name, key_size, curve_name = _get_key_info(public_key)

    if algo_name is None:
        return

    # Check expiry
    expiry_warning = ""
    try:
        not_after = cert.not_valid_after_utc
        if not_after > datetime(2030, 1, 1, tzinfo=UTC):
            expiry_warning = f" (expires {not_after.date()}, after 2030 PQC deadline)"
    except Exception:
        pass

    # Build message
    message = f"Certificate uses {algo_name}"
    if key_size:
        message += f" ({key_size} bits)"
    if curve_name:
        message += f" ({curve_name})"
    message += expiry_warning

    # Determine usage and rule_id
    usage, rule_id, primitive = _classify_cert_algo(algo_name)

    yield _make_cert_finding(
        path=path,
        algorithm=algo_name,
        key_size=key_size,
        curve=curve_name,
        primitive=primitive,
        usage=usage,
        rule_id=rule_id,
        scan_id=scan_id,
        message=message,
    )


def _try_parse_private_key(path: Path, content: bytes, scan_id: str) -> Iterator[Finding]:
    """Try to parse content as private key."""
    if b"PRIVATE KEY" not in content:
        return

    key = None
    is_encrypted = b"ENCRYPTED" in content

    # Only parse unencrypted keys (we don't want to handle passwords)
    if is_encrypted:
        # Report that there's an encrypted key but don't try to decrypt
        yield _make_cert_finding(
            path=path,
            algorithm="Unknown (encrypted)",
            key_size=None,
            curve=None,
            primitive=Primitive.OTHER,
            usage=Usage.KEY_ESTABLISHMENT,
            rule_id="CERT-PRIVATE-KEY-FOUND",
            scan_id=scan_id,
            message="Encrypted private key file found (algorithm unknown)",
        )
        return

    # Try PEM private key
    try:
        key = serialization.load_pem_private_key(content, password=None)
    except Exception:
        pass

    if key is None:
        return

    algo_name, key_size, curve_name = _get_key_info(key)

    if algo_name is None:
        return

    # Private key in repo is a security issue
    message = f"Private key ({algo_name}"
    if key_size:
        message += f" {key_size}-bit"
    if curve_name:
        message += f" {curve_name}"
    message += ") committed to repository - REDACTED"

    usage, rule_id, primitive = _classify_cert_algo(algo_name)

    yield _make_cert_finding(
        path=path,
        algorithm=algo_name,
        key_size=key_size,
        curve=curve_name,
        primitive=primitive,
        usage=usage,
        rule_id=f"CERT-PRIVATE-KEY-{algo_name.upper()}",
        scan_id=scan_id,
        message=message,
    )


def _get_key_info(key) -> tuple[str | None, int | None, str | None]:
    """Extract algorithm info from a key object."""
    algo_name = None
    key_size = None
    curve_name = None

    if isinstance(key, (rsa.RSAPublicKey, rsa.RSAPrivateKey)):
        algo_name = "RSA"
        key_size = key.key_size
    elif isinstance(key, (ec.EllipticCurvePublicKey, ec.EllipticCurvePrivateKey)):
        algo_name = "ECDSA"
        key_size = key.key_size
        curve_name = key.curve.name
    elif isinstance(key, (dsa.DSAPublicKey, dsa.DSAPrivateKey)):
        algo_name = "DSA"
        key_size = key.key_size
    elif isinstance(key, (ed25519.Ed25519PublicKey, ed25519.Ed25519PrivateKey)):
        algo_name = "Ed25519"
    elif isinstance(key, (ed448.Ed448PublicKey, ed448.Ed448PrivateKey)):
        algo_name = "Ed448"

    return algo_name, key_size, curve_name


def _classify_cert_algo(algo_name: str) -> tuple[Usage, str, Primitive]:
    """Classify certificate algorithm for usage, rule_id, primitive."""
    if algo_name in ("RSA",):
        return Usage.KEY_ESTABLISHMENT, "CERT-RSA", Primitive.KEY_AGREE
    elif algo_name in ("ECDSA", "Ed25519", "Ed448"):
        return Usage.SIGNATURE, f"CERT-{algo_name.upper()}", Primitive.SIGNATURE
    elif algo_name == "DSA":
        return Usage.SIGNATURE, "CERT-DSA-WEAK", Primitive.SIGNATURE
    else:
        return Usage.KEY_ESTABLISHMENT, f"CERT-{algo_name.upper()}", Primitive.KEY_AGREE


def _make_cert_finding(
    path: Path,
    algorithm: str,
    key_size: int | None,
    curve: str | None,
    primitive: Primitive,
    usage: Usage,
    rule_id: str,
    scan_id: str,
    message: str,
) -> Finding:
    """Create a finding from certificate analysis."""
    # Create a snippet that doesn't expose key material
    snippet = f"[Certificate: {algorithm}"
    if key_size:
        snippet += f" {key_size}-bit"
    if curve:
        snippet += f" {curve}"
    snippet += f"] {path.name}"

    is_private_key = "PRIVATE" in rule_id
    asset_type = AssetType.RELATED_CRYPTO_MATERIAL if is_private_key else AssetType.CERTIFICATE
    name = f"{algorithm}"
    if key_size:
        name += f"-{key_size}"
    name += f" ({message})"

    return Finding(
        id=str(uuid.uuid4()),
        scan_id=scan_id,
        asset=CryptoAsset(
            id=str(uuid.uuid4()),
            asset_type=asset_type,
            name=name,
            algorithm_name=algorithm,
            primitive=primitive,
            key_size=key_size,
            curve=curve,
        ),
        location=Location(
            file_path=str(path),
            line=1,
            end_line=1,
        ),
        evidence=Evidence.create(
            snippet=snippet[:500],
            tool="cert-parser",
            rule_id=rule_id,
            redact=is_private_key,
        ),
        layer=Layer.CERT,
        usage=usage,
        reachability=Reachability.PROD,
        rule_id=rule_id,
    )


def _should_skip_path(path: Path) -> bool:
    """Check if path should be skipped."""
    skip_dirs = {"node_modules", ".git", "__pycache__", "vendor", ".venv", "venv"}
    return any(part in skip_dirs for part in path.parts)
