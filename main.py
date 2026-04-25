print("STARTING PROGRAM...")

from core.dictionary_generator import generate_wordlist
from core.brute_force import dictionary_attack, brute_force_attack, hash_password
from core.hash_extractor import extract_linux_shadow, extract_windows_sam
from utils.strength_analyzer import check_strength
from utils.report_generator import generate_report


def full_test():
    print("\n==== FULL PASSWORD TEST ====\n")

    name = input("Enter Name: ")
    dob = input("Enter DOB (DDMMYYYY): ")
    password = input("Enter Password: ")

    min_len = int(input("Min Length: "))
    max_len = int(input("Max Length: "))

    target_hash = hash_password(password)

    print("\n[+] Hash Generated:")
    print(target_hash)

    print("\n[+] Generating Wordlist...")
    wordlist = generate_wordlist(name, dob, min_len, max_len)
    print(f"[+] {len(wordlist)} passwords generated")

    # Save wordlist
    import os
    os.makedirs("reports", exist_ok=True)
    with open("reports/wordlist.txt", "w") as f:
        for w in wordlist:
            f.write(w + "\n")

    print("[+] Wordlist saved in reports/wordlist.txt")

    print("\n[+] Running Dictionary Attack...")
    found, time_taken = dictionary_attack(target_hash, wordlist)

    if not found:
        print("[!] Running Brute Force...")
        found, time_taken = brute_force_attack(target_hash, min_len, max_len)

    strength = check_strength(password)

    result = [{
        "user": name,
        "password": found if found else "Not Cracked",
        "time": time_taken if time_taken else "N/A",
        "strength": strength["strength"],
        "entropy": strength["entropy"]
    }]

    print(generate_report(result))


def main():
    while True:
        print("\n==== PASSWORD TOOLKIT ====")
        print("1. Full Test")
        print("2. Linux Hash Extraction")
        print("3. Exit")

        choice = input("Choose: ")

        if choice == "1":
            full_test()
        elif choice == "2":
            print(extract_linux_shadow())
        elif choice == "3":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
