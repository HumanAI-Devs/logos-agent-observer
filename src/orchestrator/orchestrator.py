from collections.abc import Iterator

from src.orchestrator.agents import CODER_PROMPT, PLANNER_PROMPT, TESTER_PROMPT
from src.orchestrator.gemini_client import MODEL, ask_gemini
from src.state_space.schemas import AgentMessage

MAX_REVISIONS = 3

def _create_message(
    step: int,
    sender: str,
    receiver: str,
    content: str,
    revision: int = 0,
) -> AgentMessage:
    return AgentMessage(
        step=step,
        sender=sender,
        receiver=receiver,
        content=content,
        metadata={"model": MODEL, "revision": revision},
    )


def run(user_request: str, max_revisions: int = MAX_REVISIONS) -> Iterator[AgentMessage]:
    step = 0
    yield _create_message(step, "user", "planner", user_request)

    step += 1
    plan = ask_gemini(PLANNER_PROMPT, user_request)
    yield _create_message(step, "planner", "coder", plan)

    coder_input = plan
    for revision in range(max_revisions + 1):
        step += 1
        code = ask_gemini(CODER_PROMPT, coder_input)
        yield _create_message(step, "coder", "tester", code, revision)

        step += 1
        tester_input = f"Original Request:\n{user_request}\n\nSubmitted Code:\n{code}"
        review = ask_gemini(TESTER_PROMPT, tester_input)

        lines = review.strip().splitlines()
        first_line = lines[0].upper() if lines else ""

        if first_line.startswith("APPROVED"):
            yield _create_message(step, "tester", "end", review, revision)
            return

        yield _create_message(step, "tester", "coder", review, revision)
        coder_input = review