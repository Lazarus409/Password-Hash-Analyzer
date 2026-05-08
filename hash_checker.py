"""
Hash Checker Module
Verifies if a given password matches a hash value
"""

import hashlib


def check_md5(password, hash_value):
    """Verify MD5 hash against password"""
    return hashlib.md5(password.encode()).hexdigest() == hash_value


def check_sha256(password, hash_value):
    """Verify SHA256 hash against password"""
    return hashlib.sha256(password.encode()).hexdigest() == hash_value


def check_sha512(password, hash_value):
    """Verify SHA512 hash against password"""
    return hashlib.sha512(password.encode()).hexdigest() == hash_value


def check_bcrypt(password, hash_value):
    """Verify bcrypt hash against password"""
    try:
        import bcrypt
        return bcrypt.checkpw(password.encode(), hash_value.encode())
    except ImportError:
        print("bcrypt not installed. Install with: pip install bcrypt")
        return False


def check_hash_against_wordlist(hash_value, wordlist_file):
    """Try to crack hash using wordlist"""
    try:
        with open(wordlist_file, 'r') as f:
            for word in f:
                word = word.strip()
                if check_sha256(word, hash_value):
                    return word
        return None
    except FileNotFoundError:
        print(f"Wordlist file '{wordlist_file}' not found")
        return None


if __name__ == "__main__":
    import hash_generator
    
    test_password = "test123"
    test_hash = hash_generator.generate_sha256(test_password)
    
    print(f"Testing hash: {test_hash}")
    print(f"Match found: {check_sha256(test_password, test_hash)}")
