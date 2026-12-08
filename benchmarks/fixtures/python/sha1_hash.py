# DET-PY-005: SHA-1 hash
import hashlib


def hash_with_sha1(data):
    h = hashlib.sha1()
    h.update(data)
    return h.hexdigest()
