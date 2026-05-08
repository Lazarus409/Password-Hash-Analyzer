"""
Hash Generator Module
Generates various hash values for passwords
"""

import hashlib
import hmac


def generate_md5(password):
    """Generate MD5 hash of password"""
    return hashlib.md5(password.encode()).hexdigest()


def generate_sha256(password):
    """Generate SHA256 hash of password"""
    return hashlib.sha256(password.encode()).hexdigest()


def generate_sha512(password):
    """Generate SHA512 hash of password"""
    return hashlib.sha512(password.encode()).hexdigest()


def generate_bcrypt(password):
    """Generate bcrypt hash of password"""
    try:
        import bcrypt
        return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
    except ImportError:
        print("bcrypt not installed. Install with: pip install bcrypt")
        return None


if __name__ == "__main__":
    test_password = "test123"
    print(f"Password: {test_password}")
    print(f"MD5: {generate_md5(test_password)}")
    print(f"SHA256: {generate_sha256(test_password)}")
    print(f"SHA512: {generate_sha512(test_password)}")
