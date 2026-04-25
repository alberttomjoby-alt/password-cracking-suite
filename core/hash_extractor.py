def extract_linux_shadow():
    try:
        with open("/etc/shadow", "r") as f:
            lines = f.readlines()

        result = []
        for line in lines:
            parts = line.split(":")
            result.append((parts[0], parts[1]))

        return result

    except PermissionError:
        return "[!] Run with sudo to access /etc/shadow"


def extract_windows_sam():
    return "[!] Windows SAM extraction (Demo only)"
