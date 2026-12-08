from src.orchestrator.orchestrator import run, state_space


def main() -> None:
    task = "Write a quicksort in Python without using any external libraries."
    final_code = run(task)

    trajectory_labels = [label for label, _ in state_space.trajectory]
    print("\n=== Logos Durum Uzayı Özeti ===")
    print(f"Farklı durum sayısı (|Ω_obs|): {len(state_space.obs_state_space)}")
    print(f"Sistem Yörüngesi (X_T): {trajectory_labels}")
    print(f"Onay durumu: {'Başarılı' if final_code else 'Onay alınamadı'}")
    


if __name__ == "__main__":
    main()