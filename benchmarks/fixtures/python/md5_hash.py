# DET-PY-004: MD5 hash (classically weak)
import hashlib


def hash_with_md5(data):
    h = hashlib.md5()  # noqa: S324 intentional insecure hash for detection test
    h.update(data)
    return h.hexdigest()
