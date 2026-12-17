from src.orchestrator.orchestrator import run as run_orchestrator
from src.state_space.schemas import AgentMessage
from src.state_space.state_space import StateSpace
from src.patterns.patterns import find_pattern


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
    print("\n=== Örüntüler (2.2) ===")
    first_state = observer.trajectory[0][1]
    for constraint in sorted(first_state.S_t):
        steps = find_pattern(observer.trajectory, constraint)
        print(f"{constraint} -> adımlar: {steps}")
    


if __name__ == "__main__":
    main()