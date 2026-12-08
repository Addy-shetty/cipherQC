# DET-PY-003: ECDSA secp256k1 signature
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec


def sign_with_ecdsa(private_key, data):
    signature = private_key.sign(
        data,
        ec.ECDSA(hashes.SHA256())
    )
    return signature

def generate_secp256k1_key():
    private_key = ec.generate_private_key(ec.SECP256K1())
    return private_key
