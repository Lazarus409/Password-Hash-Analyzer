# Password-Hash-Analyzer

A comprehensive Python tool for analyzing, generating, and checking password hashes with weak password detection capabilities.

## Features

- **Hash Generation**: Generate MD5, SHA256, SHA512, and bcrypt hashes
- **Hash Verification**: Verify passwords against hash values
- **Weak Password Detection**: Identify weak or commonly used passwords
- **Wordlist Support**: Crack hashes using a wordlist
- **Strength Scoring**: Calculate password strength scores

## File Structure

```
Password-Hash-Analyzer/
│
├── hash_generator.py           # Hash generation functions
├── hash_checker.py             # Hash verification functions
├── weak_password_detector.py   # Weak password detection
├── wordlist.txt                # Common passwords list
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## Installation

1. Clone or download this repository
2. Install required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Generate Hashes

```python
from hash_generator import generate_sha256, generate_bcrypt

password = "MySecurePassword!"
sha256_hash = generate_sha256(password)
bcrypt_hash = generate_bcrypt(password)
```

### Check Hashes

```python
from hash_checker import check_sha256

password = "MySecurePassword!"
hash_value = "abc123..."

is_valid = check_sha256(password, hash_value)
```

### Detect Weak Passwords

```python
from weak_password_detector import WeakPasswordDetector

detector = WeakPasswordDetector(wordlist_file='wordlist.txt')
is_weak, reasons = detector.is_weak('password123')
strength_score = detector.strength_score('password123')
```

## Requirements

- Python 3.6+
- bcrypt library (for bcrypt hashing)

## Security Notes

- Never store passwords in plain text
- Always use strong hashing algorithms (SHA256 or bcrypt)
- Use salt when hashing passwords
- Keep the wordlist updated with common passwords
- Never use MD5 for password hashing in production

## License

MIT License
