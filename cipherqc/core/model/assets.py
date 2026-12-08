"""Crypto asset models mapping to CycloneDX 1.6 cryptoProperties."""

from enum import StrEnum
from typing import Annotated

from pydantic import BaseModel, Field


class AssetType(StrEnum):
    """CycloneDX crypto asset types."""

    ALGORITHM = "algorithm"
    CERTIFICATE = "certificate"
    RELATED_CRYPTO_MATERIAL = "related-crypto-material"
    PROTOCOL = "protocol"


class Primitive(StrEnum):
    """Cryptographic primitive categories."""

    # Key establishment
    KEY_AGREE = "key-agree"
    KEY_ENCAPSULATION = "key-encapsulation"
    KEY_TRANSPORT = "key-transport"

    # Signatures
    SIGNATURE = "signature"

    # Encryption
    BLOCK_CIPHER = "block-cipher"
    STREAM_CIPHER = "stream-cipher"
    AEAD = "aead"
    PKE = "pke"

    # Hash
    HASH = "hash"
    MAC = "mac"

    # Other
    KDF = "kdf"
    XOF = "xof"
    DRBG = "drbg"
    COMBINER = "combiner"
    OTHER = "other"
    UNKNOWN = "unknown"


class CryptoAsset(BaseModel):
    """A cryptographic asset found during scanning.

    Maps to CycloneDX 1.6 cryptoProperties schema.
    """

    id: Annotated[str, Field(description="Unique identifier (UUID)")]
    asset_type: AssetType
    name: Annotated[str, Field(description="Human-readable name, e.g., 'RSA-2048'")]

    # Algorithm details
    algorithm_name: str | None = None
    primitive: Primitive | None = None
    parameter_set: str | None = None
    key_size: Annotated[int | None, Field(ge=0)] = None
    curve: str | None = None
    oid: str | None = None

    # Security level
    nist_quantum_security_level: Annotated[int | None, Field(ge=0, le=5)] = None
    classical_security_level: Annotated[int | None, Field(ge=0)] = None

    # Certificate-specific
    subject: str | None = None
    issuer: str | None = None
    not_before: str | None = None  # ISO 8601
    not_after: str | None = None  # ISO 8601
    serial_number: str | None = None

    # Protocol-specific
    protocol_version: str | None = None

    # Flags
    is_quantum_safe: bool = False
    is_classically_weak: bool = False

    model_config = {"frozen": True}
