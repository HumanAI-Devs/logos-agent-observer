import numpy as np

def persistence(steps: list[int], total_steps: int) -> float:
    return len(steps) / total_steps


def find_appearances(steps: list[int]) -> list[list[int]]:
    appearances = []
    for step in steps:
        if appearances and step == appearances[-1][-1] + 1:
            appearances[-1].append(step)
        else:
            appearances.append([step])
    return appearances


def recurrence(steps: list[int], n_max: int) -> float:
    appearances = find_appearances(steps)
    longest = max(len(a) for a in appearances)
    continuity = longest / len(steps)

    if n_max == 1:
        return continuity

    reformation = (len(appearances) - 1) / (n_max - 1)
    return max(reformation, continuity)


def coherence(descriptors: list[list[float]], sigma0: float) -> float | None:
    if len(descriptors) == 1:
        return None

    vectors = np.array(descriptors)
    mean = vectors.mean(axis=0)
    distances = np.linalg.norm(vectors - mean, axis=1)
    sigma = np.sqrt(np.mean(distances ** 2))
    return float(np.exp(-sigma / sigma0))


def logos_order(p: float, r: float, c: float | None,
                alpha: float = 1/3, beta: float = 1/3, gamma: float = 1/3) -> float | None:
    if c is None:
        return None
    return (p ** alpha) * (r ** beta) * (c ** gamma)

def ordered_patterns(scores: dict, threshold: float) -> list:
    ordered = []
    for constraint, l in scores.items():
        if l is not None and l >= threshold:
            ordered.append(constraint)
    return ordered


def ordered_state_space(patterns: dict, ordered: list) -> set[int]:
    steps = set()
    for constraint in ordered:
        steps = steps | set(patterns[constraint])
    return steps

if __name__ == "__main__":
    print(persistence([0, 1, 2, 3], 4))  # 1.0 olmalı
    print(persistence([0, 1], 4))        # 0.5 olmalı

    print(find_appearances([0, 1, 4]))   # [[0, 1], [4]] olmalı

    print(recurrence([0, 1, 2, 3], 1))          # 1.0 olmalı
    print(round(recurrence([0, 1, 4], 3), 2))   # 0.67 olmalı
    print(coherence([[1.0, 0.0]], 0.5))                 # None olmalı
    print(coherence([[1.0, 0.0], [1.0, 0.0]], 0.5))     # 1.0 olmalı
    print(round(coherence([[1.0, 0.0], [0.0, 1.0]], 0.5), 2))  # 0.24 olmalı

    print(logos_order(1.0, 1.0, None))                  # None olmalı
    print(round(logos_order(0.5, 1.0, 1.0), 2))         # 0.79 olmalı
    scores = {"a": 0.74, "b": 0.30, "c": None}
    print(ordered_patterns(scores, 0.5))                # ['a'] olmalı
    print(ordered_state_space({"a": [0, 2, 3], "b": [1]}, ["a"]))  # {0, 2, 3} olmalı