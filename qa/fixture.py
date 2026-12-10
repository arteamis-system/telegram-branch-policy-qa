from unicodedata import normalize


def normalize_label(label: str) -> str:
    return normalize("NFC", label.strip().upper())
