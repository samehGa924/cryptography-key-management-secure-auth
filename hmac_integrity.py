import hmac
import hashlib
import os

def create_hmac(message: bytes, secret: bytes) -> bytes:
    return hmac.new(secret, message, hashlib.sha256).digest()

def verify_hmac(message: bytes, tag: bytes, secret: bytes) -> bool:
    expected = create_hmac(message, secret)
    return hmac.compare_digest(expected, tag)

if __name__ == "__main__":
    secret = os.urandom(32)
    message = b"Message requiring integrity protection"

    tag = create_hmac(message, secret)
    print("HMAC:", tag.hex())
    print("Valid:", verify_hmac(message, tag, secret))
