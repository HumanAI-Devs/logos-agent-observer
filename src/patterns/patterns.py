from src.state_space.schemas import SystemState


def has_constraint(state: SystemState, constraint: tuple[str, str]) -> int:
    if constraint in state.S_t:
        return 1
    return 0


def find_pattern(trajectory: list[tuple[int, SystemState]], constraint: tuple[str, str]) -> list[int]:
    steps = []
    for step, (label, state) in enumerate(trajectory):
        if has_constraint(state, constraint) == 1:
            steps.append(step)
    return steps


if __name__ == "__main__":
    kural = ("external_libraries", "none")

    var = SystemState(v_t=[1.0], S_t={("language", "python"), ("external_libraries", "none")})
    yok = SystemState(v_t=[1.0], S_t={("language", "python")})

    print(has_constraint(var, kural))  # 1 olmalı
    print(has_constraint(yok, kural))  # 0 olmalı

    trajectory = [(0, var), (0, var), (1, yok), (1, yok)]
    print(find_pattern(trajectory, kural))  # [0, 1] olmalı