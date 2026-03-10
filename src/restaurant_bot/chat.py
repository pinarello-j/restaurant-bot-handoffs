"""CLI entrypoint for the restaurant handoff bot."""

from __future__ import annotations

import os
from typing import Final

from agents import Runner
from agents.exceptions import AgentsException

from restaurant_bot.agents import build_restaurant_agents
from restaurant_bot.intents import classify_intent, handoff_message_for

EXIT_WORDS: Final[set[str]] = {"exit", "quit", "종료"}


def _ensure_api_key() -> None:
    if os.getenv("OPENAI_API_KEY"):
        return
    raise RuntimeError(
        "OPENAI_API_KEY 환경변수가 필요합니다. 예: export OPENAI_API_KEY='sk-...'"
    )


def run() -> None:
    """Run a local interactive chat session."""

    _ensure_api_key()
    agents = build_restaurant_agents()

    print("Restaurant Bot: Handoffs")
    print("종료하려면 exit/quit/종료 를 입력하세요.")

    while True:
        user_input = input("\nUser: ").strip()
        if user_input.lower() in EXIT_WORDS:
            print("Bot: 이용해주셔서 감사합니다.")
            break
        if not user_input:
            continue

        hint_intent = classify_intent(user_input)
        handoff_hint = handoff_message_for(hint_intent)
        if handoff_hint:
            print(f"Triage: {handoff_hint}")

        try:
            result = Runner.run_sync(agents.triage, user_input)
        except AgentsException as exc:
            print(f"Bot: 처리 중 오류가 발생했습니다: {exc}")
            continue

        print(f"[{result.last_agent.name}]")
        print(f"{result.final_output}")
