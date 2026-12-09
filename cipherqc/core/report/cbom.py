"""CycloneDX 1.6 CBOM output for CipherQC scan results.

Generates Cryptography Bill of Materials (CBOM) in CycloneDX 1.6 format.
"""

import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from cipherqc.core.discover.scanner import ScanResult
from cipherqc.core.model.assets import AssetType, Primitive
from cipherqc.core.model.findings import Finding

SPEC_VERSION = "1.6"
TOOL_NAME = "CipherQC"
TOOL_VERSION = "0.1.0"
TOOL_VENDOR = "CipherQC"


def _primitive_to_cdx(primitive: Primitive | None) -> str | None:
    """Map CipherQC primitive to CycloneDX primitive."""
    if primitive is None:
        return None

    mapping = {
        Primitive.KEY_AGREE: "key-agree",
        Primitive.KEY_ENCAPSULATION: "kem",
        Primitive.KEY_TRANSPORT: "key-transport",
        Primitive.SIGNATURE: "signature",
        Primitive.BLOCK_CIPHER: "block-cipher",
        Primitive.STREAM_CIPHER: "stream-cipher",
        Primitive.AEAD: "ae",
        Primitive.PKE: "pke",
        Primitive.HASH: "hash",
        Primitive.MAC: "mac",
        Primitive.KDF: "kdf",
        Primitive.XOF: "xof",
        Primitive.DRBG: "drbg",
        Primitive.COMBINER: "combiner",
        Primitive.OTHER: "other",
        Primitive.UNKNOWN: "unknown",
    }
    return mapping.get(primitive, "unknown")


def _asset_type_to_cdx(asset_type: AssetType) -> str:
    """Map CipherQC asset type to CycloneDX asset type."""
    mapping = {
        AssetType.ALGORITHM: "algorithm",
        AssetType.CERTIFICATE: "certificate",
        AssetType.RELATED_CRYPTO_MATERIAL: "related-crypto-material",
        AssetType.PROTOCOL: "protocol",
    }
    return mapping.get(asset_type, "algorithm")


def _build_crypto_properties(finding: Finding) -> dict[str, Any]:
    """Build CycloneDX cryptoProperties from finding."""
    asset = finding.asset
    props: dict[str, Any] = {
        "assetType": _asset_type_to_cdx(asset.asset_type),
    }

    if asset.algorithm_name:
        props["algorithmProperties"] = {
            "primitive": _primitive_to_cdx(asset.primitive),
        }
        if asset.parameter_set:
            props["algorithmProperties"]["parameterSetIdentifier"] = asset.parameter_set
        if asset.curve:
            props["algorithmProperties"]["curve"] = asset.curve
        if asset.key_size:
            props["algorithmProperties"]["executionEnvironment"] = "unknown"

    if asset.oid:
        props["oid"] = asset.oid

    # Security level
    if asset.nist_quantum_security_level is not None:
        props["nistQuantumSecurityLevel"] = asset.nist_quantum_security_level

    if asset.classical_security_level is not None:
        props["classicalSecurityLevel"] = asset.classical_security_level

    # Certificate properties
    if asset.asset_type == AssetType.CERTIFICATE:
        cert_props = {}
        if asset.subject:
            cert_props["subjectName"] = asset.subject
        if asset.issuer:
            cert_props["issuerName"] = asset.issuer
        if asset.not_before:
            cert_props["notValidBefore"] = asset.not_before
        if asset.not_after:
            cert_props["notValidAfter"] = asset.not_after
        if asset.serial_number:
            cert_props["serialNumber"] = asset.serial_number
        if cert_props:
            props["certificateProperties"] = cert_props

    # Protocol properties
    if asset.asset_type == AssetType.PROTOCOL and asset.protocol_version:
        props["protocolProperties"] = {
            "version": asset.protocol_version,
        }

    return props


def _build_component(finding: Finding) -> dict[str, Any]:
    """Build CycloneDX component from finding."""
    algo_name = finding.asset.algorithm_name or finding.asset.name

    component: dict[str, Any] = {
        "type": "cryptographic-asset",
        "bom-ref": finding.id,
        "name": algo_name,
        "cryptoProperties": _build_crypto_properties(finding),
    }

    # Add description with risk context
    component["description"] = (
        f"{algo_name} ({finding.usage.value}) found in {finding.layer.value} layer. "
        f"Risk score: {finding.risk_score}/100 ({finding.severity})."
    )

    # Add version if applicable (for dependencies)
    if finding.layer.value == "dependency":
        # Try to extract version from the name
        name_parts = algo_name.split("@")
        if len(name_parts) > 1:
            component["version"] = name_parts[-1].split()[0]

    # Add properties for CipherQC-specific data
    component["properties"] = [
        {"name": "cipherqc:risk_score", "value": str(finding.risk_score)},
        {"name": "cipherqc:severity", "value": finding.severity},
        {"name": "cipherqc:layer", "value": finding.layer.value},
        {"name": "cipherqc:usage", "value": finding.usage.value},
        {"name": "cipherqc:reachability", "value": finding.reachability.value},
        {"name": "cipherqc:rule_id", "value": finding.rule_id},
        {"name": "cipherqc:fingerprint", "value": finding.fingerprint},
    ]

    if finding.fix_tier:
        component["properties"].append(
            {"name": "cipherqc:fix_tier", "value": finding.fix_tier.value}
        )

    # Add evidence with occurrence location
    component["evidence"] = {
        "occurrences": [
            {
                "location": finding.location.file_path,
                "line": finding.location.line,
            }
        ]
    }

    return component


def to_cbom(scan_result: ScanResult) -> dict[str, Any]:
    """Convert scan result to CycloneDX 1.6 CBOM format.

    Args:
        scan_result: CipherQC scan result

    Returns:
        CycloneDX CBOM document as dict
    """
    # Deduplicate components by fingerprint
    components_map: dict[str, dict] = {}
    for finding in scan_result.findings:
        fp = finding.fingerprint
        if fp not in components_map:
            components_map[fp] = _build_component(finding)
        else:
            # Add additional occurrence to existing component
            existing = components_map[fp]
            existing["evidence"]["occurrences"].append(
                {
                    "location": finding.location.file_path,
                    "line": finding.location.line,
                }
            )

    cbom: dict[str, Any] = {
        "bomFormat": "CycloneDX",
        "specVersion": SPEC_VERSION,
        "version": 1,
        "serialNumber": f"urn:uuid:{scan_result.scan_id}",
        "metadata": {
            "timestamp": datetime.now(UTC).isoformat(),
            "tools": [
                {
                    "vendor": TOOL_VENDOR,
                    "name": TOOL_NAME,
                    "version": TOOL_VERSION,
                }
            ],
            "component": {
                "type": "application",
                "name": Path(scan_result.target_path).name,
                "bom-ref": "root",
            },
            "properties": [
                {"name": "cipherqc:profile", "value": scan_result.profile},
                {"name": "cipherqc:scan_id", "value": scan_result.scan_id},
            ],
        },
        "components": list(components_map.values()),
    }

    # Add compositions to link root to components
    if components_map:
        cbom["compositions"] = [
            {
                "aggregate": "incomplete",
                "assemblies": [scan_result.scan_id],
                "dependencies": list(components_map.keys()),
            }
        ]

    return cbom


def write_cbom(scan_result: ScanResult, output_path: Path) -> None:
    """Write scan result to CycloneDX CBOM file.

    Args:
        scan_result: CipherQC scan result
        output_path: Path to write CBOM file
    """
    cbom = to_cbom(scan_result)

    with open(output_path, "w") as f:
        json.dump(cbom, f, indent=2)
