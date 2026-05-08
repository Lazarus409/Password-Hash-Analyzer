"""
Weak Password Detector Module
Identifies passwords that are weak or commonly used
"""

import re


class WeakPasswordDetector:
    def __init__(self, wordlist_file=None):
        self.wordlist = self._load_wordlist(wordlist_file)
    
    def _load_wordlist(self, wordlist_file):
        """Load common passwords from wordlist"""
        if wordlist_file is None:
            return set()
        
        try:
            with open(wordlist_file, 'r') as f:
                return set(word.strip().lower() for word in f)
        except FileNotFoundError:
            print(f"Wordlist file '{wordlist_file}' not found")
            return set()
    
    def is_weak(self, password):
        """Check if password is weak"""
        reasons = []
        
        # Check length
        if len(password) < 8:
            reasons.append("Too short (minimum 8 characters)")
        
        # Check for uppercase
        if not re.search(r'[A-Z]', password):
            reasons.append("No uppercase letters")
        
        # Check for lowercase
        if not re.search(r'[a-z]', password):
            reasons.append("No lowercase letters")
        
        # Check for numbers
        if not re.search(r'\d', password):
            reasons.append("No numbers")
        
        # Check for special characters
        if not re.search(r'[!@#$%^&*()_+\-=\[\]{};:\'",.<>?/\\|`~]', password):
            reasons.append("No special characters")
        
        # Check against common passwords
        if password.lower() in self.wordlist:
            reasons.append("Common password")
        
        return len(reasons) > 0, reasons
    
    def strength_score(self, password):
        """Calculate password strength score (0-100)"""
        score = 0
        
        # Length scoring
        score += min(len(password) * 5, 25)
        
        # Character variety
        if re.search(r'[a-z]', password):
            score += 15
        if re.search(r'[A-Z]', password):
            score += 15
        if re.search(r'\d', password):
            score += 15
        if re.search(r'[!@#$%^&*()_+\-=\[\]{};:\'",.<>?/\\|`~]', password):
            score += 20
        
        # Common password penalty
        if password.lower() in self.wordlist:
            score = max(0, score - 50)
        
        return min(score, 100)


if __name__ == "__main__":
    detector = WeakPasswordDetector()
    
    test_passwords = [
        "password",
        "Pass123!",
        "abc",
        "SuperSecure@2024"
    ]
    
    for pwd in test_passwords:
        is_weak, reasons = detector.is_weak(pwd)
        strength = detector.strength_score(pwd)
        print(f"\nPassword: {pwd}")
        print(f"Strength Score: {strength}/100")
        print(f"Weak: {is_weak}")
        if reasons:
            print(f"Issues: {', '.join(reasons)}")
