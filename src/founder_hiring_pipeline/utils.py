from __future__ import annotations

from pathlib import Path
from typing import Iterable

import pandas as pd


def project_root() -> Path:
    return Path(__file__).resolve().parents[2]


def normalize_text(value: object) -> str:
    if value is None or pd.isna(value):
        return ""
    return str(value).strip()


def lower_text(value: object) -> str:
    return normalize_text(value).lower()


def as_number(value: object, default: float = 0.0) -> float:
    if value is None or pd.isna(value):
        return default
    text = str(value).replace("$", "").replace(",", "").strip()
    try:
        return float(text)
    except ValueError:
        return default


def clamp(value: float, lower: float = 0.0, upper: float = 100.0) -> float:
    return max(lower, min(upper, float(value)))


def map_score(value: object, mapping: dict[str, float], default: float = 50.0) -> float:
    return float(mapping.get(lower_text(value), default))


def weighted_average(scores: dict[str, float], weights: dict[str, float]) -> float:
    total_weight = 0.0
    total_score = 0.0
    for key, score in scores.items():
        weight = as_number(weights.get(key), 0.0)
        total_weight += weight
        total_score += clamp(score) * weight
    if total_weight <= 0:
        return 0.0
    return round(clamp(total_score / total_weight), 1)


def join_unique(values: Iterable[object], limit: int = 6) -> str:
    seen: list[str] = []
    for value in values:
        text = normalize_text(value)
        if text and text not in seen:
            seen.append(text)
    if len(seen) > limit:
        return "; ".join(seen[:limit]) + f"; and {len(seen) - limit} more"
    return "; ".join(seen)


def parse_compensation_band_max(value: object) -> float:
    text = normalize_text(value).lower().replace("$", "").replace(",", "").replace("k", "000")
    numbers: list[float] = []
    for part in text.replace("-", " ").split():
        number = as_number(part, None)
        if number is not None:
            numbers.append(number)
    return max(numbers) if numbers else 0.0
