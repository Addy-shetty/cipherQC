# DET-PY-007: HMAC-SHA1 (safe - no finding expected)
import hmac
import hashlib

def compute_hmac(key, message):
    h = hmac.new(key, message, 'sha1')
    return h.hexdigest()
