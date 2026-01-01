
import sys
import re

COMMON_PATTERNS = [
    r"password",
    r"123456",
    r"qwerty",
    r"admin",
    r"letmein"
]

def analyze(pw: str):
    issues = []
    if len(pw) < 12:
        issues.append("Password length should be at least 12 characters.")
    if not re.search(r"[A-Z]", pw):
        issues.append("Add at least one uppercase letter.")
    if not re.search(r"[a-z]", pw):
        issues.append("Add at least one lowercase letter.")
    if not re.search(r"[0-9]", pw):
        issues.append("Add at least one number.")
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", pw):
        issues.append("Add at least one special character.")

    for p in COMMON_PATTERNS:
        if re.search(p, pw.lower()):
            issues.append("Password contains common or weak patterns.")
            break

    return issues

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python main.py <password>")
        sys.exit(1)

    result = analyze(sys.argv[1])
    if result:
        print("Password Weaknesses Found:")
        for r in result:
            print("-", r)
    else:
        print("Strong password. No common weaknesses detected.")
