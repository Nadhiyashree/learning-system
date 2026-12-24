import re


def normalize_name(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip()


def normalize_case(value: str) -> str:
    return normalize_name(value).casefold()

