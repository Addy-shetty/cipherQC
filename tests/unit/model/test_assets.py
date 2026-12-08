"""Tests for CryptoAsset model.

Test IDs from docs/TEST-PLAN.md
"""

import pytest

from cipherqc.core.model.assets import AssetType, CryptoAsset, Primitive


class TestCryptoAsset:
    """Test CryptoAsset model."""

    def test_create_algorithm_asset(self) -> None:
        """Test creating an algorithm asset."""
        asset = CryptoAsset(
            id="test-001",
            asset_type=AssetType.ALGORITHM,
            name="RSA-2048",
            algorithm_name="RSA",
            primitive=Primitive.KEY_TRANSPORT,
            key_size=2048,
            is_quantum_safe=False,
        )

        assert asset.asset_type == AssetType.ALGORITHM
        assert asset.name == "RSA-2048"
        assert asset.key_size == 2048
        assert not asset.is_quantum_safe

    def test_create_pqc_asset(self) -> None:
        """Test creating a PQC algorithm asset."""
        asset = CryptoAsset(
            id="test-002",
            asset_type=AssetType.ALGORITHM,
            name="ML-KEM-768",
            algorithm_name="ML-KEM",
            primitive=Primitive.KEY_ENCAPSULATION,
            parameter_set="ML-KEM-768",
            nist_quantum_security_level=3,
            is_quantum_safe=True,
        )

        assert asset.is_quantum_safe
        assert asset.nist_quantum_security_level == 3

    def test_create_certificate_asset(self) -> None:
        """Test creating a certificate asset."""
        asset = CryptoAsset(
            id="test-003",
            asset_type=AssetType.CERTIFICATE,
            name="server.crt",
            algorithm_name="RSA",
            key_size=2048,
            subject="CN=example.com",
            issuer="CN=Example CA",
            not_after="2032-12-31T23:59:59Z",
        )

        assert asset.asset_type == AssetType.CERTIFICATE
        assert asset.subject == "CN=example.com"
        assert asset.not_after == "2032-12-31T23:59:59Z"

    def test_asset_is_frozen(self) -> None:
        """Test that assets are immutable."""
        from pydantic import ValidationError

        asset = CryptoAsset(
            id="test-004",
            asset_type=AssetType.ALGORITHM,
            name="RSA-2048",
        )

        with pytest.raises(ValidationError):
            asset.name = "RSA-4096"  # type: ignore[misc]

    def test_classically_weak_flag(self) -> None:
        """Test classically weak detection."""
        asset = CryptoAsset(
            id="test-005",
            asset_type=AssetType.ALGORITHM,
            name="MD5",
            algorithm_name="MD5",
            primitive=Primitive.HASH,
            is_classically_weak=True,
        )

        assert asset.is_classically_weak
