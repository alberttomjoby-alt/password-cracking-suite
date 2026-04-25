
def generate_wordlist(name, dob, min_len, max_len):
    wordlist = set()

    name_lower = name.lower()
    name_cap = name.capitalize()
    name_upper = name.upper()

    day = dob[:2]
    month = dob[2:4]
    year = dob[-2:]

    base = [name_lower, name_cap, name_upper]

    numbers = ["1", "12", "123", day, month, year]
    symbols = ["@", "#", "!", "_"]

    for b in base:
        for n in numbers:
            wordlist.add(b + n)
            wordlist.add(n + b)

        for s in symbols:
            wordlist.add(b + s)
            wordlist.add(s + b)

        for n in numbers:
            for s in symbols:
                wordlist.add(b + s + n)
                wordlist.add(n + s + b)

    # special patterns
    wordlist.add("1" + name_cap + "123")
    wordlist.add(name_cap + "@123")

    # filter length
    return [w for w in wordlist if min_len <= len(w) <= max_len]
