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


if __name__ == "__main__":
    print(persistence([0, 1, 2, 3], 4))  # 1.0 olmalı
    print(persistence([0, 1], 4))        # 0.5 olmalı

    print(find_appearances([0, 1, 4]))   # [[0, 1], [4]] olmalı

    print(recurrence([0, 1, 2, 3], 1))          # 1.0 olmalı
    print(round(recurrence([0, 1, 4], 3), 2))   # 0.67 olmalı