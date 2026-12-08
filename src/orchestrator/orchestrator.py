from src.orchestrator.gemini_client import ask_gemini, MODEL
from src.orchestrator.agents import PLANNER_PROMPT, CODER_PROMPT, TESTER_PROMPT
from src.state_space.schemas import AgentMessage

MAX_REVISIONS = 3  # tester en fazla kaç kez reddedebilir

message_log: list[AgentMessage] = []  # logos'a iletilen bütün mesajlar burada birikir


def send_to_logos(step: int, sender: str, receiver: str, content: str, revision: int = 0):
    message = AgentMessage(
        step=step,
        sender=sender,
        receiver=receiver,
        content=content,
        metadata={"model": MODEL, "revision": revision},  # deney bilgileri
    )
    message_log.append(message)
    # TODO: 1. katmanın giriş fonksiyonu yazılınca burada onu çağıracağız
    print(f"[LOGOS] step={step} | {sender} -> {receiver} | {len(content)} karakter")


def run(user_request: str):
    step = 0
    send_to_logos(step, "user", "planner", user_request)

    step += 1
    plan = ask_gemini(PLANNER_PROMPT, user_request)
    send_to_logos(step, "planner", "coder", plan)

    coder_input = plan
    for revision in range(MAX_REVISIONS + 1):
        step += 1
        code = ask_gemini(CODER_PROMPT, coder_input)
        send_to_logos(step, "coder", "tester", code, revision)

        step += 1
        review = ask_gemini(TESTER_PROMPT, code)
        first_line = review.strip().splitlines()[0].upper()

        if first_line.startswith("APPROVED"):
            send_to_logos(step, "tester", "end", review, revision)
            print("Tester onayladı.")
            return code

        send_to_logos(step, "tester", "coder", review, revision)
        coder_input = review

    print("Revizyon sınırına ulaşıldı, onay alınamadı.")
    return None


if __name__ == "__main__":
    final_code = run("Write a quicksort in Python without using any external libraries.")
    print(final_code)
    print(f"Logos'a iletilen mesaj sayısı: {len(message_log)}")