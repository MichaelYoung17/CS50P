import re

def main():
    print(validate(input("IPv4 Address: ").strip()))

def validate(IP):
    """Return True if IP address is a valid IPv4 address."""
    pattern = r"^(25[0-5]|2[0-4][0-9]|1?[0-9]{1,2})\." \
            r"(25[0-5]|2[0-4][0-9]|1?[0-9]{1,2})\." \
            r"(25[0-5]|2[0-4][0-9]|1?[0-9]{1,2})\." \
            r"(25[0-5]|2[0-4][0-9]|1?[0-9]{1,2})$"
    if not re.fullmatch(pattern, IP):
        return False
    return True

if __name__ == "__main__":
    main()
