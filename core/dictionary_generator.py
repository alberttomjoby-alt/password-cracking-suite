import itertools


def generate_wordlist(name, dob, min_len, max_len, progress_callback=None):
    name = name.lower()
    chars = list(set(name + dob))

    total = sum(len(chars) ** i for i in range(min_len, max_len + 1))
    count = 0

    wordlist = []

    for i in range(min_len, max_len + 1):
        for combo in itertools.product(chars, repeat=i):
            word = ''.join(combo)
            count += 1

            variants = [
                word,
                word.capitalize(),
                word.upper(),
                word + "@",
                word + "123",
                word + dob[-2:],
                word.replace("a", "@").replace("o", "0")
            ]

            wordlist.extend(variants)

            if progress_callback and count % max(1, total // 100) == 0:
                percent = (count / total) * 100
                progress_callback(percent)

    return list(set(wordlist))
