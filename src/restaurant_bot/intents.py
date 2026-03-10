"""Intent routing utilities for the restaurant handoff bot."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class Intent(StrEnum):
    """Supported top-level intents routed by the triage flow."""

    MENU = "menu"
    ORDER = "order"
    RESERVATION = "reservation"
    GENERAL = "general"


@dataclass(frozen=True)
class IntentRule:
    """Keyword rule mapped to one intent."""

    intent: Intent
    keywords: tuple[str, ...]


INTENT_RULES: tuple[IntentRule, ...] = (
    IntentRule(Intent.RESERVATION, ("예약", "테이블", "자리", "인원", "방문", "시간")),
    IntentRule(Intent.ORDER, ("주문", "포장", "배달", "결제", "추가", "취소")),
    IntentRule(
        Intent.MENU,
        ("메뉴", "요리", "추천", "재료", "알레르기", "채식", "비건", "글루텐"),
    ),
)


HANDOFF_MESSAGES: dict[Intent, str] = {
    Intent.MENU: "메뉴 전문가에게 연결합니다...",
    Intent.ORDER: "주문 담당자에게 연결합니다...",
    Intent.RESERVATION: "예약 담당자에게 연결합니다...",
}


def classify_intent(user_text: str) -> Intent:
    """Classify a user query with simple keyword matching.

    This is only for UX hints in the CLI and testability; actual response generation
    still runs through the OpenAI Agents SDK handoff graph.
    """

    normalized = user_text.strip().lower()
    if not normalized:
        return Intent.GENERAL

    for rule in INTENT_RULES:
        if any(keyword in normalized for keyword in rule.keywords):
            return rule.intent

    return Intent.GENERAL


def handoff_message_for(intent: Intent) -> str | None:
    """Return the user-facing handoff message for an intent if needed."""

    return HANDOFF_MESSAGES.get(intent)
