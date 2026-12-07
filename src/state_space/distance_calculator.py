import numpy as np

from .schemas import SystemState


def calculate_distance(x_a: SystemState, x_b: SystemState, alpha: float = 0.5) -> float:
    if not 0.0 <= alpha <= 1.0:
        raise ValueError(f"alpha ağırlığı [0, 1] aralığında olmalı, gelen değer: {alpha}")

    d_cos = _calculate_cosine_distance(x_a.v_t, x_b.v_t)
    d_set = _calculate_jaccard_distance(x_a.S_t, x_b.S_t)

    if d_set is None:
        return d_cos

    return float((alpha * d_cos) + ((1.0 - alpha) * d_set))


def _calculate_cosine_distance(v_a: list[float], v_b: list[float]) -> float:
    similarity = float(np.dot(v_a, v_b))
    return max(0.0, 1.0 - similarity)


def _calculate_jaccard_distance(S_a: set[tuple[str, str]], S_b: set[tuple[str, str]]) -> float | None:
    union = len(S_a.union(S_b))
    if union == 0:
        return None

    intersection = len(S_a.intersection(S_b))
    return 1.0 - (intersection / union)