from .constraint_extractor import ConstraintExtractor
from .distance_calculator import calculate_distance
from .encoder import TextEncoder
from .schemas import AgentMessage, SystemState

class StateSpace:
    def __init__(
        self,
        epsilon: float = 0.25,
        alpha: float = 0.5,
        encoder: TextEncoder | None = None,
        constraint_extractor: ConstraintExtractor | None = None,
    ) -> None:
        
        if epsilon <= 0.0:
            raise ValueError(f"epsilon pozitif olmalı, gelen değer: {epsilon}")
        if not 0.0 <= alpha <= 1.0:
            raise ValueError(f"alpha [0, 1] aralığında olmalı, gelen değer: {alpha}")

        self._epsilon = epsilon
        self._alpha = alpha

        self.trajectory: list[tuple[int, SystemState]] = []
        self.obs_state_space: dict[int, SystemState] = {}
        self._next_state_label: int = 0

        self._encoder = encoder if encoder is not None else TextEncoder()
        self._constraint_extractor = (
            constraint_extractor
            if constraint_extractor is not None
            else ConstraintExtractor()
        )

    def handle_new_step(self, msg: AgentMessage) -> tuple[int, SystemState]:
        expected_step = len(self.trajectory)
        if msg.step != expected_step:
            raise ValueError(
                f"Beklenen adım indeksi {expected_step}, ancak gelen mesaj adımı {msg.step}."
            )

        print(f"\n\nMesaj işleniyor: {msg.sender} -> {msg.receiver}")
        print(msg.content)
        v_t = self._encoder.encode(msg.content)
        S_t = self._constraint_extractor.extract(msg.content)
        x_t = SystemState(v_t=v_t, S_t=S_t)

        state_label = self._get_same_state_id(x_t)

        if state_label is None:
            state_label = self._next_state_label
            self._next_state_label += 1
            self.obs_state_space[state_label] = x_t

        record = (state_label, x_t)
        self.trajectory.append(record)
        return record

    def reset(self) -> None:

        self.trajectory.clear()
        self.obs_state_space.clear()
        self._next_state_label = 0
        self._constraint_extractor.reset()

    def _get_same_state_id(self, candidate: SystemState) -> int | None:
        best_id: int | None = None
        best_distance = self._epsilon

        for state_id, state in self.obs_state_space.items():
            distance = calculate_distance(candidate, state, self._alpha)
            if distance < best_distance:
                best_distance = distance
                best_id = state_id

        return best_id