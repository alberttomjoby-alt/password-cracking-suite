import itertools
import string
import hashlib
import time


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def dictionary_attack(target_hash, wordlist):
    start = time.time()

    for word in wordlist:
        if hash_password(word) == target_hash:
            return word, round(time.time() - start, 4)

    return None, None


def brute_force_attack(target_hash, min_len, max_len):
    chars = string.ascii_letters + string.digits + "@#!_"

    if max_len > 6:
        print("[!] Limiting brute-force to max length 6")
        max_len = 6

    start = time.time()

    for length in range(min_len, max_len + 1):
        for combo in itertools.product(chars, repeat=length):
            pwd = ''.join(combo)

            if hash_password(pwd) == target_hash:
                return pwd, round(time.time() - start, 4)

    return None, None
