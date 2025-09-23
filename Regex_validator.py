import re

# Simple regex patterns f
EMAIL_PATTERN = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
URL_PATTERN = r'https?:\/\/[A-Za-z0-9.-]+(?:\.[A-Za-z]{2,})(?:\/[^\s]*)?'
PHONE_PATTERN = r'(?:\+?\d{1,3}[-.\s]?)?(?:\(\d{3}\)\s?\d{3}-\d{4}|\d{3}-\d{3}-\d{4}|\d{3}\.\d{3}\.\d{4}|\d{10})'
CURRENCY_PATTERN = r'\$\d{1,3}(,\d{3})*(\.\d{2})?'


def find_emails(text):
    """Find all email addresses in text"""
    return re.findall(EMAIL_PATTERN, text, re.I)


def find_urls(text):
    """Find all URLs in text"""
    return re.findall(URL_PATTERN, text, re.I)


def find_phones(text):
    """Find all phone numbers in text (returns full matches)"""
    return [m.group(0) for m in re.finditer(PHONE_PATTERN, text, re.I)]


def find_currency(text):
    """Find all currency amounts in text"""
    return re.findall(CURRENCY_PATTERN, text)


def extract_all_data(text):
    """Extract all 4 types of data from text and print results"""
    print("Searching for data in text...\n")
    emails = find_emails(text)
    urls = find_urls(text)
    phones = find_phones(text)
    money = find_currency(text)

    if emails:
        print(" Emails found:", emails)
    if urls:
        print(" URLs found:", urls)
    if phones:
        print(" Phone numbers found:", phones)
    if money:
        print(" Currency found:", money)

    if not (emails or urls or phones or money):
        print(" No data found")

    return {
        'emails': emails,
        'urls': urls,
        'phones': phones,
        'currency': money
    }

# Validation helpers (require the whole value to match)


def check_if_valid_email(email):
    """Return True if the whole string is a valid email"""
    return bool(re.fullmatch(EMAIL_PATTERN, email, re.I))


def check_if_valid_url(url):
    """Return True if the whole string is a valid URL"""
    return bool(re.fullmatch(URL_PATTERN, url, re.I))


def check_if_valid_phone(phone):
    """Return True if the whole string is a valid phone"""
    return bool(re.fullmatch(PHONE_PATTERN, phone, re.I))


def check_if_valid_currency(money):
    """Return True if the whole string is a valid currency amount"""
    return bool(re.fullmatch(CURRENCY_PATTERN, money))

# Demo and simple CLI


def test_examples():
    sample_text = """
    Hi! Contact me at john.doe@example.com or visit https://www.mysite.com

    You can also call us at (555) 123-4567 or 123-456-7890 or +254796902774

    Our services cost $29.99 for basic and $1,299.00 for premium

    Email support@company.co.uk for help or check https://help.example.org
    """
    print("SAMPLE TEXT:")
    print(sample_text)
    print("-" * 50)
    extract_all_data(sample_text)

    print("\nVALIDATION EXAMPLES:")
    tests = [
        ('user@test.com', check_if_valid_email),
        ('invalid.email', check_if_valid_email),
        ('https://google.com', check_if_valid_url),
        ('not-a-url', check_if_valid_url),
        ('(555) 123-4567', check_if_valid_phone),
        ('0796902774', check_if_valid_phone),
        ('+254796902774', check_if_valid_phone),
        ('$99.99', check_if_valid_currency),
        ('99.99', check_if_valid_currency),
    ]
    for value, fn in tests:
        print(f"{value:<20} -> {'✓' if fn(value) else '✗'}")


def simple_demo():
    print("=== SIMPLE REGEX DATA EXTRACTOR ===")
    print("1) Run built-in tests")
    print("2) Paste text to extract")
    print("3) Validate a single value")
    print("4) Quit")
    while True:
        choice = input("\nChoose (1-4): ").strip()
        if choice == '1':
            test_examples()
        elif choice == '2':
            text = input("Paste text: ").strip()
            if not text:
                print("No text entered.")
            else:
                extract_all_data(text)
        elif choice == '3':
            kind = input(
                "Validate which type? (email/url/phone/currency): ").strip().lower()
            value = input("Enter value: ").strip()
            if kind == 'email':
                ok = check_if_valid_email(value)
            elif kind == 'url':
                ok = check_if_valid_url(value)
            elif kind == 'phone':
                ok = check_if_valid_phone(value)
            elif kind == 'currency':
                ok = check_if_valid_currency(value)
            else:
                print("Unknown type.")
                continue
            print(f"{value} -> {'VALID' if ok else 'INVALID'}")
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    simple_demo()
