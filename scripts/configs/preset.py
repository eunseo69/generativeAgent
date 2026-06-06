from scripts.agent import Agent

AGENTS = {
    "John": Agent(
        name="John",
        age=35,
        occupation="약사",
        personality="친절하고 유머감각이 있음.",
        memories = [
            {"fact": "John은 이 동네의 약국에서 13년째 운영하고 있다.", "source": "John"}
        ]
    ),
    "Mike": Agent(
        name="Mike",
        age=42,
        occupation="학교 선생님",
        personality="신중하고 말수가 적음",
        memories = [
            {"fact": "Mike는 중학교에서 수학을 가르친다", "source": "Mike"}
        ]
    ),
    "Sarah": Agent(
        name="Sarah",
        age=28,
        occupation="작가",
        personality="창의적이고 감정 표현이 풍부하다",
        memories = [
            {"fact": "Sarah는 이 동네에 새로 이사왔다.", "source": "Sarah"}
        ]
    )
}

ROUNDS = [
    {"agents" : ["John", "Mike", "Sarah"], "topic" : "새로 이사온 이웃", "turns": 3},
    {"agents" : ["John", "Mike", "Sarah"], "topic" : "새로 이사온 이웃", "turns": 5}
]