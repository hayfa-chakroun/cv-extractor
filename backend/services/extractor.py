import re
from unidecode import unidecode

def clean_text(text: str) -> str:
    text = unidecode(text.lower())
    text = re.sub(r"\s+", " ", text)
    return text

def extract_email(text):
    match = re.search(r"[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}", text)
    return match.group() if match else None

def extract_phone(text):
    candidates = re.findall(
        r"(\+?\d[\d\s().-]{7,}\d)",
        text
    )

    for phone in candidates:
        digits_only = re.sub(r"\D", "", phone)
        if 9 <= len(digits_only) <= 15:
            return phone.strip()

    return None

def extract_degree(text):
    degrees = [
        "master", "licence", "bachelor",
        "ingenieur", "doctorat", "phd", "mba"
    ]
    for d in degrees:
        if d in text:
            return d.capitalize()
    return None
def extract_name(text):
    lines = text.split("\n")

    ignore_words = [
        "cv", "resume", "ingenieur", "email",
        "telephone", "tel", "contact"
    ]

    for line in lines[:5]:  # on regarde les 5 premières lignes
        words = line.strip().split()

        if len(words) == 2:
            if not any(word in ignore_words for word in words):
                if all(word.isalpha() for word in words):
                    return words[0].capitalize(), words[1].capitalize()

    return None, None
