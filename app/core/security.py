from passlib.context import CryptContext

# Use Argon2 instead of Bcrypt (bcrypt)
pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

# Note: We remove the MAX_PASSWORD_LENGTH constant since Argon2 doesn't have the 72-byte limit


def hash_password(password: str) -> str:
    """Hashes the full, original password using Argon2."""

    # 1. We pass the original, full password string.
    # Argon2 handles passwords much longer than 72 bytes without error.
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verifies a plain password against a stored hash."""

    return pwd_context.verify(plain_password, hashed_password)
