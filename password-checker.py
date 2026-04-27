

pwd = input("Enter a password to check: ")
import re

def check_strength(password):
    score = 0
    if len(password) >= 8:
        score += 1
    if re.search(r"[a-z]", password):
        score += 1
    if re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"[0-9]", password):
        score += 1
    if re.search(r"[!@#$%^&*()_+]", password):
        score += 1

    return score

s = check_strength(pwd)

if s <= 2:
    print("Weak password")
elif s == 3:
    print("Medium strength")
else:
    print("Strong password")
