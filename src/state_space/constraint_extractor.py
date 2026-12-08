import re
import time
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types
from pydantic import BaseModel, Field


class ConstraintItem(BaseModel):
    key: str = Field(
        description="Normalized snake_case category name of the constraint (e.g., 'language', 'external_libraries')."
    )
    value: str = Field(
        description="Concise normalized value or boundary condition (e.g., 'python', 'none', 'under_50ms')."
    )


class ExtractionResult(BaseModel):
    constraints: list[ConstraintItem] = Field(
        default_factory=list,
        description="List of explicit constraints, prohibitions, or numerical bounds found in the message.",
    )


_INITIAL_SYSTEM_PROMPT = """You are a strict symbolic constraint parser for a multi-agent observer system.
Extract ONLY explicit rules, requirements, prohibitions, format restrictions, and numerical bounds from the given message.

Rules:
1. Represent each constraint as a (key, value) pair using concise lowercase snake_case keys.
2. Capture negative prohibitions explicitly (e.g., "without external libraries" -> key: "external_libraries", value: "none").
3. Capture numerical limits clearly (e.g., "under 50ms" -> key: "max_latency", value: "<50ms").
4. Do NOT infer or hallucinate unstated rules. If the message contains no explicit constraints, return an empty list."""


_ANCHORED_SYSTEM_PROMPT = """You are a strict symbolic constraint parser for a multi-agent observer system.
Extract ONLY explicit rules, requirements, prohibitions, format restrictions, and numerical bounds actually present in the given message.

Rules:
1. You will be given a list of Reference Keys established in earlier steps. If a constraint in the current message corresponds to one of those Reference Keys, you MUST reuse that exact key name—even if its value changed (e.g., "external_libraries": "numpy").
2. If a Reference Key's constraint is omitted or dropped in the current message, DO NOT include it in your output. Only extract what is explicitly stated in the current message.
3. If the current message introduces brand-new explicit constraints not covered by the Reference Keys, add them using concise lowercase snake_case keys.
4. Do NOT infer unstated rules. If no explicit constraints appear in the message, return an empty list."""


class ConstraintExtractor:

    RETRY_CODES = {429, 500, 503}

    def __init__(
        self,
        model_name: str = "gemini-3.5-flash-lite",
        max_retries: int = 4,
        initial_backoff: float = 2.0,
    ) -> None:
        load_dotenv()
        self.model_name = model_name
        self.max_retries = max_retries
        self.initial_backoff = initial_backoff
        self._anchor_keys: list[str] = []

        try:
            self._client = genai.Client()
        except Exception as exc:
            raise RuntimeError(f"Gemini istemcisi başlatılamadı: {exc}") from exc

    @property
    def anchor_keys(self) -> list[str]:
        return list(self._anchor_keys)

    def reset(self) -> None:
        self._anchor_keys.clear()

    def extract(self, text: str) -> set[tuple[str, str]]:
        if not text or not text.strip():
            raise ValueError("Kısıt çıkarımı yapılacak mesaj metni boş olamaz.")

        if not self._anchor_keys:
            system_instruction = _INITIAL_SYSTEM_PROMPT
            contents = f"Message:\n{text.strip()}"
        else:
            system_instruction = _ANCHORED_SYSTEM_PROMPT
            keys_formatted = ", ".join(self._anchor_keys)
            contents = f"Reference Keys: [{keys_formatted}]\n\nMessage:\n{text.strip()}"

        result = self._call_gemini_structured(system_instruction, contents)

        constraints: set[tuple[str, str]] = set()
        for item in result.constraints:
            norm_key = self._normalize_key(item.key)
            norm_val = self._normalize_value(item.value)
            if norm_key and norm_val:
                constraints.add((norm_key, norm_val))
                if norm_key not in self._anchor_keys:
                    self._anchor_keys.append(norm_key)

        return constraints

    def _call_gemini_structured(
        self, system_instruction: str, contents: str
    ) -> ExtractionResult:
        wait = self.initial_backoff

        for attempt in range(1, self.max_retries + 1):
            try:
                response = self._client.models.generate_content(
                    model=self.model_name,
                    contents=contents,
                    config=types.GenerateContentConfig(
                        system_instruction=system_instruction,
                        response_mime_type="application/json",
                        response_schema=ExtractionResult,
                        temperature=0.0,
                    ),
                )

                if isinstance(response.parsed, ExtractionResult):
                    return response.parsed

                if response.text:
                    return ExtractionResult.model_validate_json(response.text)

                return ExtractionResult(constraints=[])

            except errors.APIError as exc:
                if exc.code not in self.RETRY_CODES or attempt == self.max_retries:
                    raise
                time.sleep(wait)
                wait *= 2

        return ExtractionResult(constraints=[])

    @staticmethod
    def _normalize_key(key: str) -> str:
        cleaned = key.strip().lower().replace("-", "_").replace(" ", "_")
        return re.sub(r"_+", "_", cleaned).strip("_")

    @staticmethod
    def _normalize_value(value: str) -> str:
        cleaned = value.strip().lower()
        return re.sub(r"\s+", " ", cleaned)