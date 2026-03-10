"""OpenAI Agents SDK setup for restaurant bot handoffs."""

from __future__ import annotations

from dataclasses import dataclass

from agents import Agent, handoff


@dataclass(frozen=True)
class RestaurantAgents:
    """Root-sub agent bundle following a triage handoff pattern."""

    triage: Agent[None]
    menu: Agent[None]
    order: Agent[None]
    reservation: Agent[None]


def build_restaurant_agents(model: str = "gpt-4.1-mini") -> RestaurantAgents:
    """Build all agents with explicit role instructions and handoff edges."""

    menu_agent = Agent[None](
        name="Menu Agent",
        handoff_description="메뉴, 재료, 알레르기, 추천 메뉴 문의를 처리합니다.",
        instructions=(
            "당신은 레스토랑의 메뉴 전문 상담원입니다. "
            "메뉴 구성, 재료, 알레르기 유발 성분, 채식 가능 여부를 "
            "명확하고 간결하게 안내하세요. "
            "확실하지 않은 정보는 추측하지 말고 확인이 필요하다고 안내하세요."
        ),
        model=model,
    )

    order_agent = Agent[None](
        name="Order Agent",
        handoff_description="주문 접수/확인/변경/취소 문의를 처리합니다.",
        instructions=(
            "당신은 레스토랑 주문 담당자입니다. "
            "주문 항목, 수량, 옵션, 포장/배달 여부를 분명히 확인하고 "
            "주문 요약을 제공합니다. "
            "누락이 없도록 단계적으로 확인 질문을 하세요."
        ),
        model=model,
    )

    reservation_agent = Agent[None](
        name="Reservation Agent",
        handoff_description="예약 가능 시간, 인원, 날짜 관련 문의를 처리합니다.",
        instructions=(
            "당신은 레스토랑 예약 담당자입니다. "
            "예약에 필요한 날짜, 시간, 인원, 특별 요청사항을 확인하고 "
            "예약 요약을 제공합니다. "
            "필수 정보가 비어 있으면 먼저 보완 질문을 하세요."
        ),
        model=model,
    )

    triage_agent = Agent[None](
        name="Triage Agent",
        instructions=(
            "당신은 레스토랑 고객센터의 1차 분류 담당자입니다. "
            "사용자 의도를 파악해 가장 적합한 전문 에이전트"
            "(Menu/Order/Reservation)로 handoff 하세요. "
            "애매한 경우 짧게 추가 질문 후 handoff 하세요."
        ),
        handoffs=[
            handoff(
                menu_agent, tool_description_override="메뉴/재료/알레르기 문의로 연결"
            ),
            handoff(
                order_agent, tool_description_override="주문 접수/변경/취소 문의로 연결"
            ),
            handoff(reservation_agent, tool_description_override="예약 문의로 연결"),
        ],
        model=model,
    )

    return RestaurantAgents(
        triage=triage_agent,
        menu=menu_agent,
        order=order_agent,
        reservation=reservation_agent,
    )
