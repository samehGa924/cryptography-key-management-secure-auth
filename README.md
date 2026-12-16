# Cryptography, Key Management & Secure Authentication

Educational cryptographic utility project demonstrating:

- AES-256-GCM authenticated encryption/decryption
- RSA 2048-bit key pair generation
- RSA digital signatures and verification
- Secure password hashing with bcrypt
- Key storage, secret handling, and rotation guidance

## Security Notes

This project uses well-established libraries rather than implementing cryptographic algorithms manually.

### Installation

```bash
pip install cryptography bcrypt
```

### Run

```bash
python aes_gcm.py
python rsa_signatures.py
python password_hashing.py
```

## Important Practices

- Never hard-code production secrets.
- Store keys in a secret manager or protected environment variables.
- Use authenticated encryption such as AES-GCM.
- Generate a fresh random nonce/IV where required.
- Protect private keys with restrictive file permissions.
- Rotate secrets periodically and immediately after suspected compromise.
- Keep old keys temporarily during controlled rotation to decrypt legacy data.
- Use bcrypt/Argon2/scrypt for passwords, never plain SHA-256.
