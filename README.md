# Restaurant Bot: Handoffs

OpenAI Agents SDK의 `handoff` 기능을 사용해, Triage(루트) 에이전트가
요청 의도에 맞는 전문 에이전트(Menu/Order/Reservation)로 연결하는
레스토랑 챗봇 프로젝트입니다.

## 구현 포인트

- Root-Sub Agent 패턴
  - `Triage Agent`(루트): 고객 의도 분류 및 handoff 수행
  - `Menu Agent`: 메뉴/재료/알레르기 안내
  - `Order Agent`: 주문 접수/확인/변경/취소 처리
  - `Reservation Agent`: 예약 일정/인원/요청사항 처리
- UI handoff 표시
  - 예: `메뉴 전문가에게 연결합니다...`
- 모듈화
  - `restaurant_bot/agents.py`: 에이전트 그래프 구성
  - `restaurant_bot/intents.py`: 의도 분류/핸드오프 문구
  - `restaurant_bot/chat.py`: CLI 실행 및 대화 루프

## 실행 방법

1. 의존성 설치

```bash
uv sync
```

2. API 키 설정

```bash
export OPENAI_API_KEY="sk-..."
```

3. 실행

```bash
uv run python main.py
```

또는

```bash
uv run restaurant-bot
```

## 예시 상호작용

```text
User: 예약을 하고 싶어
Triage: 예약 담당자에게 연결합니다...
[Reservation Agent]
예약을 도와드리겠습니다! 인원수와 희망 날짜를 알려주세요.

User: 아, 그전에 채식 메뉴 있는지 알려줘
Triage: 메뉴 전문가에게 연결합니다...
[Menu Agent]
네! 여러 가지 채식 메뉴가 있습니다...
```

## 품질 검증

```bash
uv run ruff check .
uv run black --check .
uv run mypy .
uv run pytest
```
