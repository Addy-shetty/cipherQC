"""CipherQC MCP Server - Post-quantum crypto tools for AI agents.

Developed by CipherQC.

Tools:
- pqc_scan: Scan for quantum-vulnerable cryptography
- pqc_explain: Explain a finding with policy context
- pqc_fix: Generate a fix for a finding
- pqc_verify: Verify a fix passes build/tests/KATs
- pqc_cbom: Generate CycloneDX CBOM
- pqc_policy: Get active policy rules
"""

import json
from pathlib import Path

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import TextContent, Tool

server = Server("cipherqc")

# Cache for scan results (finding_id -> finding)
_findings_cache: dict[str, dict] = {}


@server.list_tools()
async def list_tools() -> list[Tool]:
    """List available PQC tools."""
    return [
        Tool(
            name="pqc_scan",
            description="Scan for quantum-vulnerable cryptography. Developed by CipherQC.",
            inputSchema={
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Path to scan (file or directory)",
                    },
                    "diff": {
                        "type": "string",
                        "description": "Git diff to scan (alternative to path)",
                    },
                    "profile": {
                        "type": "string",
                        "description": "Policy profile (default: nist-ir-8547)",
                        "default": "nist-ir-8547",
                    },
                },
                "oneOf": [{"required": ["path"]}, {"required": ["diff"]}],
            },
        ),
        Tool(
            name="pqc_explain",
            description="Explain a finding with policy context, deadline, and citation.",
            inputSchema={
                "type": "object",
                "properties": {
                    "finding_id": {
                        "type": "string",
                        "description": "Finding ID to explain",
                    },
                },
                "required": ["finding_id"],
            },
        ),
        Tool(
            name="pqc_fix",
            description="Generate a fix for a finding. Returns diff + tests, or Tier 3 plan.",
            inputSchema={
                "type": "object",
                "properties": {
                    "finding_id": {
                        "type": "string",
                        "description": "Finding ID to fix",
                    },
                    "max_tier": {
                        "type": "integer",
                        "description": "Max fix tier (1=deterministic, 2=LLM, 3=plan)",
                        "default": 2,
                        "minimum": 1,
                        "maximum": 3,
                    },
                },
                "required": ["finding_id"],
            },
        ),
        Tool(
            name="pqc_verify",
            description="Verify a fix passes build, tests, and KATs.",
            inputSchema={
                "type": "object",
                "properties": {
                    "diff": {
                        "type": "string",
                        "description": "Unified diff to verify",
                    },
                    "path": {
                        "type": "string",
                        "description": "Repository path",
                    },
                },
                "required": ["diff", "path"],
            },
        ),
        Tool(
            name="pqc_cbom",
            description="Generate CycloneDX 1.6 CBOM for a path.",
            inputSchema={
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Path to scan",
                    },
                },
                "required": ["path"],
            },
        ),
        Tool(
            name="pqc_policy",
            description="Get active rules for a policy profile.",
            inputSchema={
                "type": "object",
                "properties": {
                    "profile": {
                        "type": "string",
                        "description": "Policy profile name",
                        "default": "nist-ir-8547",
                    },
                },
            },
        ),
    ]


@server.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:  # type: ignore[type-arg]
    """Handle tool calls."""
    global _findings_cache

    if name == "pqc_scan":
        return await _handle_pqc_scan(arguments)

    if name == "pqc_explain":
        return await _handle_pqc_explain(arguments)

    if name == "pqc_fix":
        return [
            TextContent(
                type="text",
                text='{"status": "not_implemented", "message": "pqc_fix - M4 milestone"}',
            )
        ]

    if name == "pqc_verify":
        return [
            TextContent(
                type="text",
                text='{"status": "not_implemented", "message": "pqc_verify - M4 milestone"}',
            )
        ]

    if name == "pqc_cbom":
        return await _handle_pqc_cbom(arguments)

    if name == "pqc_policy":
        return await _handle_pqc_policy(arguments)

    return [TextContent(type="text", text=f'{{"error": "Unknown tool: {name}"}}')]


async def _handle_pqc_scan(arguments: dict) -> list[TextContent]:
    """Handle pqc_scan tool call."""
    global _findings_cache

    from cipherqc.core.discover.scanner import scan

    path_str = arguments.get("path")
    profile = arguments.get("profile", "nist-ir-8547")

    if not path_str:
        return [TextContent(type="text", text='{"error": "path is required"}')]

    target = Path(path_str)
    if not target.exists():
        return [TextContent(type="text", text=f'{{"error": "Path not found: {path_str}"}}')]

    try:
        result = scan(target, profile=profile)

        # Cache findings for explain tool
        for finding in result.findings:
            _findings_cache[finding.id] = finding.model_dump()

        # Format output
        findings_summary = []
        for f in result.findings[:20]:  # Limit to 20 for readability
            findings_summary.append({
                "id": f.id,
                "severity": f.severity,
                "risk_score": f.risk_score,
                "algorithm": f.asset.algorithm_name or f.asset.name,
                "location": f"{f.location.file_path}:{f.location.line}",
                "usage": f.usage.value,
                "layer": f.layer.value,
                "fix_tier": f.fix_tier.value if f.fix_tier else None,
            })

        output = {
            "scan_id": result.scan_id,
            "profile": result.profile,
            "total_findings": len(result.findings),
            "summary": result.summary,
            "findings": findings_summary,
        }

        return [TextContent(type="text", text=json.dumps(output, indent=2))]

    except Exception as e:
        return [TextContent(type="text", text=f'{{"error": "{str(e)}"}}')]


async def _handle_pqc_explain(arguments: dict) -> list[TextContent]:
    """Handle pqc_explain tool call."""
    finding_id = arguments.get("finding_id")

    if not finding_id:
        return [TextContent(type="text", text='{"error": "finding_id is required"}')]

    if finding_id not in _findings_cache:
        return [TextContent(type="text", text=f'{{"error": "Finding not found: {finding_id}. Run pqc_scan first."}}')]

    finding = _findings_cache[finding_id]

    # Build explanation
    algo = finding.get("asset", {}).get("algorithm_name") or finding.get("asset", {}).get("name", "Unknown")
    usage = finding.get("usage", "unknown")
    layer = finding.get("layer", "unknown")
    risk_score = finding.get("risk_score", 0)
    risk_factors = finding.get("risk_factors", [])

    explanation = {
        "finding_id": finding_id,
        "algorithm": algo,
        "usage": usage,
        "layer": layer,
        "risk_score": risk_score,
        "risk_factors": risk_factors,
        "explanation": _generate_explanation(algo, usage, layer),
        "recommendations": _generate_recommendations(algo, usage),
        "citations": _get_citations(algo),
    }

    return [TextContent(type="text", text=json.dumps(explanation, indent=2))]


async def _handle_pqc_cbom(arguments: dict) -> list[TextContent]:
    """Handle pqc_cbom tool call."""
    from cipherqc.core.discover.scanner import scan
    from cipherqc.core.report.cbom import to_cbom

    path_str = arguments.get("path")

    if not path_str:
        return [TextContent(type="text", text='{"error": "path is required"}')]

    target = Path(path_str)
    if not target.exists():
        return [TextContent(type="text", text=f'{{"error": "Path not found: {path_str}"}}')]

    try:
        result = scan(target)
        cbom = to_cbom(result)
        return [TextContent(type="text", text=json.dumps(cbom, indent=2))]
    except Exception as e:
        return [TextContent(type="text", text=f'{{"error": "{str(e)}"}}')]


async def _handle_pqc_policy(arguments: dict) -> list[TextContent]:
    """Handle pqc_policy tool call."""
    from cipherqc.core.policy.loader import load_policy

    profile = arguments.get("profile", "nist-ir-8547")

    try:
        policy = load_policy(profile)
        if policy is None:
            return [TextContent(type="text", text=f'{{"error": "Policy not found: {profile}"}}')]

        rules_summary = []
        for rule in policy.rules:
            rules_summary.append({
                "id": rule.id,
                "severity": rule.severity,
                "deadline": rule.deadline.isoformat() if rule.deadline else None,
                "description": rule.description,
            })

        output = {
            "profile": profile,
            "name": policy.name,
            "version": policy.version,
            "rules_count": len(policy.rules),
            "rules": rules_summary,
        }

        return [TextContent(type="text", text=json.dumps(output, indent=2))]
    except FileNotFoundError:
        return [TextContent(type="text", text=f'{{"error": "Policy not found: {profile}"}}')]
    except Exception as e:
        return [TextContent(type="text", text=f'{{"error": "{str(e)}"}}')]


def _generate_explanation(algo: str, usage: str, layer: str) -> str:
    """Generate human-readable explanation for a finding."""
    algo_upper = algo.upper()

    if "RSA" in algo_upper:
        return (
            f"RSA ({usage}) is vulnerable to quantum attacks via Shor's algorithm. "
            "A sufficiently powerful quantum computer could factor the RSA modulus, "
            "breaking both encryption and signatures. Migration to ML-KEM (for key exchange) "
            "or ML-DSA (for signatures) is recommended."
        )
    elif "ECDH" in algo_upper or "ECDSA" in algo_upper or "EC" in algo_upper:
        return (
            f"Elliptic curve cryptography ({algo}) is vulnerable to quantum attacks via Shor's algorithm. "
            "Quantum computers can solve the discrete logarithm problem on elliptic curves. "
            "Migration to post-quantum alternatives (ML-KEM, ML-DSA) is recommended."
        )
    elif "DSA" in algo_upper:
        return (
            "DSA signatures are vulnerable to quantum attacks via Shor's algorithm. "
            "Migration to ML-DSA (FIPS 204) is recommended."
        )
    elif "ED25519" in algo_upper or "EDDSA" in algo_upper:
        return (
            "EdDSA signatures (Ed25519/Ed448) are vulnerable to quantum attacks. "
            "While classically secure, they will need replacement with ML-DSA for quantum resistance."
        )
    elif "MD5" in algo_upper:
        return "MD5 is cryptographically broken and should not be used for security purposes."
    elif "SHA-1" in algo_upper or "SHA1" in algo_upper:
        return "SHA-1 is deprecated due to collision vulnerabilities. Migrate to SHA-256 or SHA-384."
    else:
        return (
            f"{algo} found in {layer} layer, used for {usage}. "
            "Review for quantum vulnerability and consider migration to post-quantum alternatives."
        )


def _generate_recommendations(algo: str, usage: str) -> list[str]:
    """Generate recommendations for fixing a finding."""
    algo_upper = algo.upper()
    recs = []

    if usage == "key_establishment":
        recs.append("Replace with ML-KEM-768 (FIPS 203) for key encapsulation")
        recs.append("Consider hybrid approach (X25519 + ML-KEM) during transition")
    elif usage == "signature":
        recs.append("Replace with ML-DSA-65 (FIPS 204) for signatures")
        recs.append("Update certificate chains to support PQ algorithms")
    elif usage == "encryption":
        if "AES-128" in algo_upper:
            recs.append("Upgrade to AES-256 for quantum-resistant symmetric encryption")
        else:
            recs.append("Ensure symmetric key is established via PQ key exchange")
    elif usage == "hash":
        if "MD5" in algo_upper or "SHA-1" in algo_upper:
            recs.append("Upgrade to SHA-256 or SHA-384")

    recs.append("Implement crypto-agility layer for future algorithm updates")
    return recs


def _get_citations(algo: str) -> list[dict]:
    """Get relevant citations for the finding."""
    citations = [
        {
            "document": "NIST IR 8547",
            "section": "Transition Timeline",
            "url": "https://csrc.nist.gov/pubs/ir/8547/final",
            "note": "Deprecated after 2030, disallowed after 2035",
        }
    ]

    if "RSA" in algo.upper() or "EC" in algo.upper():
        citations.append({
            "document": "FIPS 203 (ML-KEM)",
            "url": "https://csrc.nist.gov/pubs/fips/203/final",
            "note": "Post-quantum key encapsulation mechanism",
        })
        citations.append({
            "document": "FIPS 204 (ML-DSA)",
            "url": "https://csrc.nist.gov/pubs/fips/204/final",
            "note": "Post-quantum digital signature algorithm",
        })

    return citations


async def main() -> None:
    """Run the MCP server."""
    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, server.create_initialization_options())


if __name__ == "__main__":
    import asyncio

    asyncio.run(main())
