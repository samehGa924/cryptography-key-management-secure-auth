import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def encrypt(plaintext: bytes, key: bytes) -> tuple[bytes, bytes]:
    """Encrypt using AES-256-GCM with a fresh 96-bit nonce."""
    if len(key) != 32:
        raise ValueError("AES-256 requires a 32-byte key")

    nonce = os.urandom(12)
    ciphertext = AESGCM(key).encrypt(nonce, plaintext, None)
    return nonce, ciphertext

def decrypt(nonce: bytes, ciphertext: bytes, key: bytes) -> bytes:
    """Decrypt and authenticate AES-GCM ciphertext."""
    return AESGCM(key).decrypt(nonce, ciphertext, None)

if __name__ == "__main__":
    key = AESGCM.generate_key(bit_length=256)
    message = b"Confidential cybersecurity training data"

    nonce, ciphertext = encrypt(message, key)
    recovered = decrypt(nonce, ciphertext, key)

    print("AES-256-GCM demonstration")
    print("Nonce:", nonce.hex())
    print("Ciphertext:", ciphertext.hex())
    print("Decrypted:", recovered.decode())
    assert recovered == message
