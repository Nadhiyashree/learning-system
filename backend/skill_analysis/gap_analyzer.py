from collections.abc import Iterable

from .validators import normalize_case, normalize_name


def unique_skill_names(skills: Iterable[str]) -> list[str]:
    seen: set[str] = set()
    unique: list[str] = []
    for skill in skills:
        name = normalize_name(skill)
        key = normalize_case(name)
        if name and key not in seen:
            seen.add(key)
            unique.append(name)
    return unique


def analyze_skill_gap(
    required_skills: Iterable[str],
    available_skills: Iterable[str],
) -> tuple[list[str], list[str], float, float]:
    required = unique_skill_names(required_skills)
    available_keys = {normalize_case(skill) for skill in available_skills if normalize_name(skill)}

    matching = [skill for skill in required if normalize_case(skill) in available_keys]
    missing = [skill for skill in required if normalize_case(skill) not in available_keys]

    total = len(required)
    if total == 0:
        return matching, missing, 0.0, 0.0

    coverage = round(len(matching) / total * 100, 2)
    gap = round(len(missing) / total * 100, 2)
    return matching, missing, coverage, gap

