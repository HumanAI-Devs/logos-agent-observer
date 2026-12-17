from src.orchestrator.orchestrator import run as run_orchestrator
from src.state_space.schemas import AgentMessage
from src.state_space.state_space import StateSpace
from src.patterns.patterns import find_pattern
from src.patterns.order import coherence, find_appearances, logos_order, ordered_patterns, ordered_state_space, persistence, recurrence
import numpy as np


def main() -> None:
    task = "Write a quicksort in Python without using any external libraries."
    observer = StateSpace(epsilon=0.25, alpha=0.5)

    messages: list[AgentMessage] = []
    last_code: str | None = None
    approved = False

    for msg in run_orchestrator(task):
        messages.append(msg)

        if msg.sender == "coder":
            last_code = msg.content
        elif msg.sender == "tester" and msg.receiver == "end":
            approved = True

        state_label, state = observer.handle_new_step(msg)
        print(
            f"[LOGOS] step={msg.step} | {msg.sender} -> {msg.receiver} | "
            f"state_id={state_label} | S_t={sorted(state.S_t)}"
        )

    final_code = last_code if approved else None
    trajectory_labels = [label for label, _ in observer.trajectory]

    print("\n=== Logos Durum Uzayı Özeti ===")
    print(f"Toplam adım (ΔT): {max(0, len(messages) - 1)}")
    print(f"Farklı durum sayısı (|Ω_obs|): {len(observer.obs_state_space)}")
    print(f"Sistem Yörüngesi (X_T): {trajectory_labels}")
    print(f"Onay durumu: {'Başarılı' if final_code else 'Onay alınamadı'}")

    print("\n=== Örüntüler (2.2) ve Düzen (2.3) ===")
    first_state = observer.trajectory[0][1]
    total_steps = len(observer.trajectory)

    patterns = {}
    for constraint in sorted(first_state.S_t):
        patterns[constraint] = find_pattern(observer.trajectory, constraint)

    n_max = max((len(find_appearances(steps)) for steps in patterns.values()), default=1)

    scores = {}
    for constraint, steps in patterns.items():
        p = persistence(steps, total_steps)
        r = recurrence(steps, n_max)

        descriptors = []
        for appearance in find_appearances(steps):
            vectors = [observer.trajectory[step][1].v_t for step in appearance]
            descriptors.append(np.mean(vectors, axis=0))
        c = coherence(descriptors, sigma0=0.5)
        l = logos_order(p, r, c)

        c_text = f"{c:.2f}" if c is not None else "belirsiz"
        l_text = f"{l:.2f}" if l is not None else "hesaplanmadı"
        scores[constraint] = l
        print(f"{constraint} -> adımlar: {steps} | P={p:.2f} | R={r:.2f} | C={c_text} | L={l_text}")

    threshold = 0.5
    ordered = ordered_patterns(scores, threshold)
    print(f"\nEşik (λ0): {threshold}")
    print(f"Düzenli örüntüler: {ordered}")
    print(f"Düzenli adımlar (Ω_O): {sorted(ordered_state_space(patterns, ordered))}")


if __name__ == "__main__":
    main()