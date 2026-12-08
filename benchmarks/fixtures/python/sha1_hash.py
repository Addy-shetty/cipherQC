# DET-PY-005: SHA-1 hash
import hashlib


def hash_with_sha1(data):
    h = hashlib.sha1()  # noqa: S324 intentional insecure hash for detection test
    h.update(data)
    return h.hexdigest()
