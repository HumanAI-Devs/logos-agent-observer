from src.orchestrator.gemini_client import ask_gemini, MODEL
from src.orchestrator.agents import PLANNER_PROMPT, CODER_PROMPT, TESTER_PROMPT
from src.state_space.schemas import AgentMessage
from src.state_space.state_space import StateSpace

MAX_REVISIONS = 3  # tester en fazla kaç kez reddedebilir

message_log: list[AgentMessage] = []  # logos'a iletilen bütün mesajlar burada birikir
state_space = StateSpace(epsilon=0.25, alpha=0.5)  # Logos 1. katman gözlemcisi


def send_to_logos(step: int, sender: str, receiver: str, content: str, revision: int = 0):
    message = AgentMessage(
        step=step,
        sender=sender,
        receiver=receiver,
        content=content,
        metadata={"model": MODEL, "revision": revision},  # deney bilgileri
    )
    message_log.append(message)

    # Logos 1. katman girişi: mesajı anlık olarak durum uzayına işle
    state_label, state = state_space.handle_new_step(message)
    print(
        f"[LOGOS] step={step} | {sender} -> {receiver} | "
        f"state_id={state_label} | S_t={sorted(state.S_t)}"
    )


def run(user_request: str):
    message_log.clear()
    state_space.reset()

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