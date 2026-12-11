from unicodedata import normalize


def normalize_label(label: str) -> str:
    label = label.replace("\u200b", " ")
    return normalize("NFC", " ".join(label.split()).upper())
