import math


def check_strength(password):
    length = len(password)

    charset = 0
    if any(c.islower() for c in password):
        charset += 26
    if any(c.isupper() for c in password):
        charset += 26
    if any(c.isdigit() for c in password):
        charset += 10
    if any(c in "@#$" for c in password):
        charset += 10

    entropy = round(length * math.log2(charset if charset else 1), 2)

    if entropy < 28:
        strength = "Weak"
    elif entropy < 50:
        strength = "Medium"
    else:
        strength = "Strong"

    return {
        "length": length,
        "entropy": entropy,
        "strength": strength
    }
