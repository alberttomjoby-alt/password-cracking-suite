import os
from dictionary_generator import generate_wordlist
from brute_force import dictionary_attack, brute_force_attack, hash_password
from strength_analyzer import check_strength
from report_generator import generate_report
from hash_extractor import extract_linux_shadow


# 💾 Save wordlist to /reports/
def save_wordlist(wordlist):
    reports_dir = os.path.join(os.getcwd(), "reports")
    os.makedirs(reports_dir, exist_ok=True)

    path = os.path.join(reports_dir, "wordlist.txt")

    with open(path, "w") as f:
        for w in wordlist:
            f.write(w + "\n")

    print(f"[+] Wordlist saved at: {path}")


# 🔥 FULL TEST
def full_test():
    print("\n==== FULL PASSWORD TEST ====\n")

    name = input("Enter Name: ")
    dob = input("Enter DOB (DDMMYYYY): ")
    password = input("Enter Password: ")

    print("\n⚠️ Tip: Use max length 8–10 for better results")

    min_len = int(input("Min Length: "))
    max_len = int(input("Max Length: "))

    # 🔐 Hash
    target_hash = hash_password(password)

    print("\n[+] Hash Generated:")
    print(target_hash)

    # 📘 Dictionary
    print("\n[+] Generating Wordlist...")
    wordlist = generate_wordlist(name, dob, min_len, max_len)

    # 🛑 Fix empty issue
    if len(wordlist) == 0:
        print("[!] No passwords generated with given length!")
        print("[!] Expanding range automatically...\n")

        wordlist = generate_wordlist(name, dob, 2, 10)

    print(f"[+] {len(wordlist)} passwords generated")

    save_wordlist(wordlist)

    # ⚡ Dictionary Attack
    print("\n[+] Running Dictionary Attack...")
    found, time_taken = dictionary_attack(target_hash, wordlist)

    # 💣 Brute Force
    if not found:
        print("[!] Running Brute Force...")
        found, time_taken = brute_force_attack(target_hash, min_len, max_len)

    # 🧠 Strength
    strength = check_strength(password)

    # 📊 Report
    result = [{
        "user": name,
        "password": found if found else "Not Cracked",
        "time": time_taken if time_taken else "N/A",
        "strength": strength["strength"],
        "entropy": strength["entropy"]
    }]

    print(generate_report(result))


# 📘 Dictionary only
def dictionary_mode():
    print("\n==== DICTIONARY GENERATOR ====\n")

    name = input("Enter Name: ")
    dob = input("Enter DOB: ")

    min_len = int(input("Min Length: "))
    max_len = int(input("Max Length: "))

    wordlist = generate_wordlist(name, dob, min_len, max_len)

    if len(wordlist) == 0:
        print("[!] No passwords found in given range, expanding...")
        wordlist = generate_wordlist(name, dob, 2, 10)

    print(f"\n[+] Total passwords: {len(wordlist)}")

    print("\nPreview (first 20):")
    for i, word in enumerate(wordlist[:20], 1):
        print(f"{i}. {word}")

    save_wordlist(wordlist)


# 🧠 Strength
def strength_mode():
    print("\n==== PASSWORD STRENGTH ANALYZER ====\n")

    pwd = input("Enter Password: ")
    result = check_strength(pwd)

    print(f"\nLength   : {result['length']}")
    print(f"Entropy  : {result['entropy']}")
    print(f"Strength : {result['strength']}")


# 🐧 Linux hash
def linux_hash_mode():
    print("\n==== LINUX SHADOW EXTRACTION ====\n")
    print("[!] Requires sudo/root\n")

    hashes = extract_linux_shadow()

    if not hashes:
        return

    for user, h in hashes:
        print(f"{user} : {h}")


# 🧭 MAIN MENU
def main():
    while True:
        print("\n==== PASSWORD TOOLKIT ====")
        print("1. Full Test")
        print("2. Dictionary Generator")
        print("3. Strength Analyzer")
        print("4. Linux Hash Extraction")
        print("5. Exit")

        choice = input("Choose: ")

        if choice == "1":
            full_test()

        elif choice == "2":
            dictionary_mode()

        elif choice == "3":
            strength_mode()

        elif choice == "4":
            linux_hash_mode()

        elif choice == "5":
            print("Exiting...")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
