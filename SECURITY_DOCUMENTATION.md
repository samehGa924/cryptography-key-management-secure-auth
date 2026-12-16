# Security Documentation

## 1. AES-256-GCM

AES-GCM provides confidentiality and authentication. This project:

- Uses a 256-bit random key.
- Generates a fresh random 96-bit nonce for every encryption operation.
- Uses authenticated decryption so modified ciphertext fails verification.

**Rule:** Never reuse the same nonce with the same AES-GCM key.

## 2. RSA Key Management

RSA private keys should:

- Never be committed to Git.
- Be encrypted at rest where appropriate.
- Have restrictive filesystem permissions.
- Be stored in a dedicated secret manager in production.
- Be rotated according to organizational policy or after suspected compromise.

Public keys can be distributed more broadly but should have integrity protection and clear ownership.

## 3. Digital Signatures

The implementation uses:

- RSA 2048-bit keys
- RSA-PSS padding
- SHA-256

Verification ensures the signed message has not been modified and was signed by the corresponding private key.

## 4. Password Hashing

Passwords must not be encrypted reversibly or stored using fast general-purpose hashes.

bcrypt provides:

- Automatic random salts
- Configurable computational work factor
- Resistance against large-scale offline guessing relative to fast hashes

The work factor should be periodically reviewed as hardware capabilities change.

## 5. HMAC

HMAC-SHA-256 provides message integrity and authenticity when both parties share a secret key.

Use `hmac.compare_digest()` for verification to avoid timing-sensitive equality comparisons.

## 6. Secret Storage

Recommended hierarchy:

1. Managed secret manager / vault
2. Protected environment variables
3. OS-protected configuration files

Never:

- Hard-code API keys or passwords.
- Commit secrets to GitHub.
- Place production private keys in public repositories.

## 7. Key Rotation

A safe rotation process:

1. Generate a new key.
2. Assign a key identifier/version.
3. Begin encrypting/signing with the new key.
4. Retain the old key temporarily for controlled legacy verification/decryption.
5. Re-encrypt or migrate required data.
6. Revoke and securely destroy the old key according to retention policy.

## Disclaimer

These scripts are educational demonstrations. Production deployments require threat modeling, secure infrastructure, access controls, auditing, backup/recovery planning, and organization-specific key management procedures.
