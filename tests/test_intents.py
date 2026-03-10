from restaurant_bot.intents import Intent, classify_intent, handoff_message_for


def test_classify_reservation_intent() -> None:
    assert classify_intent("내일 저녁 7시에 4명 예약하고 싶어요") is Intent.RESERVATION


def test_classify_menu_intent() -> None:
    assert classify_intent("채식 메뉴랑 알레르기 정보 알려줘") is Intent.MENU


def test_classify_order_intent() -> None:
    assert classify_intent("스테이크 2개 주문할게요") is Intent.ORDER


def test_classify_general_intent() -> None:
    assert classify_intent("안녕하세요") is Intent.GENERAL


def test_handoff_message_for_menu() -> None:
    assert handoff_message_for(Intent.MENU) == "메뉴 전문가에게 연결합니다..."


def test_handoff_message_for_general() -> None:
    assert handoff_message_for(Intent.GENERAL) is None
