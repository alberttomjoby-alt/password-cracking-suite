def extract_linux_shadow():
    hashes = []

    try:
        with open("/etc/shadow", "r") as f:
            for line in f:
                parts = line.split(":")
                user = parts[0]
                hash_val = parts[1]
                hashes.append((user, hash_val))
    except PermissionError:
        print("[!] Permission denied. Run with sudo.")

    return hashes
