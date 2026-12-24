from urllib.parse import urlparse

from fastapi import HTTPException


def validate_positive_id(value: int, name: str = "id") -> int:
    if value < 1:
        raise HTTPException(status_code=422, detail=f"{name} must be a positive integer")
    return value


def validate_url(value: str, name: str = "URL") -> str:
    parsed = urlparse(value)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise HTTPException(status_code=422, detail=f"{name} must be a valid HTTP(S) URL")
    return value


def validate_skill_ids(skill_ids: list[int]) -> list[int]:
    ids = list(dict.fromkeys(skill_ids))
    if any(skill_id < 1 for skill_id in ids):
        raise HTTPException(status_code=422, detail="skill_ids must contain positive integers")
    return ids
