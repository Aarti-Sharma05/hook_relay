import secrets
import hashlib
import hmac

def generate_secret_key():
    return secrets.token_urlsafe(32)

def hash_auth_key(key):
    return hashlib.sha256(key.encode()).hexdigest()

def verify_auth_key(received_key, stored_hash):
    auth_key = hash_auth_key(received_key)
    return hmac.compare_digest(auth_key,stored_hash)