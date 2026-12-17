import bcrypt

def hash_password(password: str) -> bytes:
    """Hash a password with bcrypt. bcrypt automatically generates a salt."""
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt(rounds=12))

def verify_password(password: str, stored_hash: bytes) -> bool:
    return bcrypt.checkpw(password.encode(), stored_hash)

if __name__ == "__main__":
    password = "Example-Strong-Password-123!"
    password_hash = hash_password(password)

    print("Stored bcrypt hash:", password_hash.decode())
    print("Correct password:", verify_password(password, password_hash))
    print("Wrong password:", verify_password("wrong-password", password_hash))
