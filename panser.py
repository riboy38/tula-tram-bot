import re
from config import KEYWORDS


def is_relevant(text: str) -> bool:
    text_lower = text.lower()
    return any(keyword in text_lower for keyword in KEYWORDS)


def extract_route(text: str) -> str:
    patterns = [
        r"№\s?(\d+)",
        r"маршрут\s?(\d+)",
        r"\b(\d+)\b"
    ]

    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return match.group(1)

    return "Уточняется"


def extract_reason(text: str) -> str:
    for keyword in KEYWORDS:
        if keyword in text.lower():
            return keyword
    return "Уточняется"


def extract_location(text: str) -> str:
    street_match = re.search(r"ул\.?\s?[А-Яа-яA-Za-z\-]+", text)
    if street_match:
        return street_match.group(0)

    district_match = re.search(r"район\s?[А-Яа-яA-Za-z\-]+", text)
    if district_match:
        return district_match.group(0)

    return "Уточняется"
