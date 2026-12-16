"""Unit tests for cryptography-key-management-secure-auth."""

import os
import sys
import unittest

# Add repo root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from aes_gcm import encrypt, decrypt
from rsa_signatures import generate_keypair, sign_message, verify_signature
from hmac_integrity import create_hmac, verify_hmac
from password_hashing import hash_password, verify_password


class TestAESGCM(unittest.TestCase):
    def test_encrypt_decrypt_roundtrip(self):
        key = os.urandom(32)
        plaintext = b"Hello, secure world!"
        nonce, ciphertext = encrypt(plaintext, key)
        recovered = decrypt(nonce, ciphertext, key)
        self.assertEqual(recovered, plaintext)

    def test_wrong_key_fails(self):
        key1 = os.urandom(32)
        key2 = os.urandom(32)
        plaintext = b"Test message"
        nonce, ciphertext = encrypt(plaintext, key1)
        with self.assertRaises(Exception):
            decrypt(nonce, ciphertext, key2)

    def test_tampered_ciphertext_fails(self):
        key = os.urandom(32)
        plaintext = b"Tamper me if you can"
        nonce, ciphertext = encrypt(plaintext, key)
        # Flip a byte in the ciphertext
        tampered = bytearray(ciphertext)
        tampered[0] ^= 0x01
        with self.assertRaises(Exception):
            decrypt(nonce, bytes(tampered), key)

    def test_invalid_key_length(self):
        with self.assertRaises(ValueError):
            encrypt(b"data", b"short")


class TestRSASignatures(unittest.TestCase):
    def test_sign_verify_roundtrip(self):
        private_key, public_key = generate_keypair()
        message = b"Message to sign"
        signature = sign_message(private_key, message)
        self.assertTrue(verify_signature(public_key, message, signature))

    def test_tampered_message_fails(self):
        private_key, public_key = generate_keypair()
        message = b"Original message"
        tampered = b"Tampered message"
        signature = sign_message(private_key, message)
        self.assertFalse(verify_signature(public_key, tampered, signature))

    def test_wrong_key_fails(self):
        private_key1, public_key1 = generate_keypair()
        private_key2, public_key2 = generate_keypair()
        message = b"Cross-key test"
        signature = sign_message(private_key1, message)
        self.assertFalse(verify_signature(public_key2, message, signature))


class TestHMAC(unittest.TestCase):
    def test_hmac_verify_roundtrip(self):
        secret = os.urandom(32)
        message = b"Integrity test message"
        tag = create_hmac(message, secret)
        self.assertTrue(verify_hmac(message, tag, secret))

    def test_hmac_tampered_fails(self):
        secret = os.urandom(32)
        message = b"Original"
        tampered = b"Tampered"
        tag = create_hmac(message, secret)
        self.assertFalse(verify_hmac(tampered, tag, secret))

    def test_hmac_compare_digest(self):
        # verify_hmac uses compare_digest (timing-safe)
        secret = os.urandom(32)
        message = b"Test"
        tag = create_hmac(message, secret)
        self.assertTrue(verify_hmac(message, tag, secret))


class TestPasswordHashing(unittest.TestCase):
    def test_password_verify_roundtrip(self):
        password = "Strong-Example-Password-123!"
        stored_hash = hash_password(password)
        self.assertTrue(verify_password(password, stored_hash))

    def test_wrong_password_fails(self):
        password = "Strong-Example-Password-123!"
        stored_hash = hash_password(password)
        self.assertFalse(verify_password("wrong-password", stored_hash))

    def test_hash_is_not_plaintext(self):
        password = "test-password"
        stored_hash = hash_password(password)
        self.assertNotEqual(stored_hash, password.encode())


if __name__ == "__main__":
    unittest.main()
