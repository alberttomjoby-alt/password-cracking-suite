import itertools
import hashlib
import string
import time


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


# 📖 Dictionary Attack (with progress bar)
def dictionary_attack(target_hash, wordlist):
    start = time.time()
    total = len(wordlist)

    for i, word in enumerate(wordlist):
        percent = (i / total) * 100

        if i % max(1, total // 100) == 0:
            bar_len = 30
            filled = int(bar_len * percent / 100)
            bar = "█" * filled + "░" * (bar_len - filled)

            print(f"\r[Dictionary] [{bar}] {percent:.2f}%      ", end="", flush=True)

        if hash_password(word) == target_hash:
            print("\r[Dictionary] [████████████████████████] 100.00%      ")
            return word, round(time.time() - start, 2)

    print("\r[Dictionary] [████████████████████████] 100.00%      ")
    return None, None


# 💣 Brute Force (fast + visible)
def brute_force_attack(target_hash, min_len=1, max_len=4):
    # smaller charset for demo speed
    chars = string.ascii_lowercase + string.digits

    start = time.time()

    total = sum(len(chars) ** l for l in range(min_len, max_len + 1))
    checked = 0
    last_print = 0

    for length in range(min_len, max_len + 1):
        for attempt in itertools.product(chars, repeat=length):
            password = ''.join(attempt)
            checked += 1

            percent = (checked / total) * 100

            if percent - last_print >= 0.1:
                bar_len = 30
                filled = int(bar_len * percent / 100)
                bar = "█" * filled + "░" * (bar_len - filled)

                print(f"\r[Brute] [{bar}] {percent:.2f}%      ", end="", flush=True)
                last_print = percent

            if hash_password(password) == target_hash:
                print("\r[Brute] [████████████████████████] 100.00%      ")
                return password, round(time.time() - start, 2)

    print("\r[Brute] [████████████████████████] 100.00%      ")
    return None, None
