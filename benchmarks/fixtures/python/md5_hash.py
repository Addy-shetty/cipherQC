# DET-PY-004: MD5 hash (classically weak)
import hashlib


def hash_with_md5(data):
    h = hashlib.md5()
    h.update(data)
    return h.hexdigest()
