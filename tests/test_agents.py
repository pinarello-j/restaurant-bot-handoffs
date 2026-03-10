from agents import Handoff

from restaurant_bot.agents import build_restaurant_agents


def test_triage_has_expected_handoffs() -> None:
    agents = build_restaurant_agents(model="gpt-4.1-mini")

    handoff_targets = {
        handoff.agent_name
        for handoff in agents.triage.handoffs
        if isinstance(handoff, Handoff)
    }
    assert handoff_targets == {"Menu Agent", "Order Agent", "Reservation Agent"}


def test_agent_instructions_are_defined() -> None:
    agents = build_restaurant_agents(model="gpt-4.1-mini")

    assert agents.triage.instructions
    assert agents.menu.instructions
    assert agents.order.instructions
    assert agents.reservation.instructions
