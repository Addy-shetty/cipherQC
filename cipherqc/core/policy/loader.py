"""Policy loader and evaluator for CipherQC.

Loads YAML policy packs and evaluates findings against them.
"""

from pathlib import Path

import yaml

from cipherqc.core.model.assets import CryptoAsset
from cipherqc.core.model.policy import PolicyProfile, PolicyRule

# Default policy packs directory
PACKS_DIR = Path(__file__).parent / "packs"


def load_policy(profile_name: str) -> PolicyProfile:
    """Load a policy profile by name.

    Args:
        profile_name: Name of the profile (e.g., "nist-ir-8547")

    Returns:
        PolicyProfile object

    Raises:
        FileNotFoundError: If the profile doesn't exist
        ValueError: If the profile is invalid
    """
    pack_path = PACKS_DIR / f"{profile_name}.yaml"
    if not pack_path.exists():
        raise FileNotFoundError(f"Policy profile not found: {profile_name}")

    with open(pack_path) as f:
        data = yaml.safe_load(f)

    rules = []
    for rule_data in data.get("rules", []):
        rules.append(
            PolicyRule(
                id=rule_data["id"],
                description=rule_data.get("description", ""),
                matches=rule_data.get("matches", {}),
                severity=rule_data["severity"],
                deadline=rule_data.get("deadline"),
                allowed_replacements=rule_data.get("allowed_replacements", []),
                hybrid_allowed=rule_data.get("hybrid_allowed", True),
                citation=rule_data.get("citation", ""),
            )
        )

    return PolicyProfile(
        name=data["name"],
        version=data.get("version", "1.0.0"),
        description=data.get("description", ""),
        source_url=data.get("source_url"),
        rules=rules,
    )


def list_policies() -> list[str]:
    """List available policy profile names."""
    if not PACKS_DIR.exists():
        return []
    return [p.stem for p in PACKS_DIR.glob("*.yaml")]


def evaluate_asset(asset: CryptoAsset, profile: PolicyProfile) -> list[PolicyRule]:
    """Evaluate an asset against a policy profile.

    Args:
        asset: The crypto asset to evaluate
        profile: The policy profile to check against

    Returns:
        List of violated rules
    """
    violations = []

    for rule in profile.rules:
        if _matches_rule(asset, rule):
            violations.append(rule)

    return violations


def _matches_rule(asset: CryptoAsset, rule: PolicyRule) -> bool:
    """Check if an asset matches a rule's criteria."""
    matches = rule.matches

    # Check algorithm match
    if "algorithm" in matches:
        algorithms = matches["algorithm"]
        if isinstance(algorithms, str):
            algorithms = [algorithms]

        asset_algo = (asset.algorithm_name or asset.name or "").upper()
        if not any(algo.upper() in asset_algo or asset_algo in algo.upper() for algo in algorithms):
            return False

    # Check primitive match
    if "primitive" in matches:
        primitives = matches["primitive"]
        if isinstance(primitives, str):
            primitives = [primitives]

        if asset.primitive:
            asset_prim = asset.primitive.value.lower()
            match = any(
                prim.lower() in asset_prim or asset_prim in prim.lower()
                for prim in primitives
            )
            if not match:
                return False
        else:
            return False

    # Check key size (less than)
    if "key_size_lt" in matches:  # noqa: SIM102
        if not asset.key_size or asset.key_size >= matches["key_size_lt"]:
            return False

    # Check key size (greater than)
    if "key_size_gt" in matches:  # noqa: SIM102
        if not asset.key_size or asset.key_size <= matches["key_size_gt"]:
            return False

    return True
