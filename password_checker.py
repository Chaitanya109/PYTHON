import re

def check_password_strength(password):
    if len(password) < 8:
        return "Weak: Too short"
    if not re.search(r"[A-Z]", password):
        return "Weak: No uppercase letter"
    if not re.search(r"[a-z]", password):
        return "Weak: No lowercase letter"
    if not re.search(r"[0-9]", password):
        return "Weak: No digit"
    if not re.search(r"[@$!%*?&]", password):
        return "Weak: No special character"
    return "Strong password"

pw = input("Enter password: ")
print(check_password_strength(pw))
