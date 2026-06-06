import os

from dataclasses import dataclass
from openai import OpenAI
from typing import Optional

@dataclass
class Memory:
    fact: str
    source: str

class Agent:
    def __init__(self, name: str, age: int, occupation: str, personality: str, memories=None):
        self.name = name
        self.age = age
        self.occupation = occupation
        self.personality = personality
    
        self.memories: list[Memory] = []

        if memories:
            for m in memories:
                self.memories.append(Memory(fact=m['fact'], source=m['source']))
        self.reflections: dict[str, str] = {}
        self.schedule: dict[str, str] = {} 

    def addMemory(self, memory: Memory):
        self.memories.append(memory)

    def updateRelation(self, target: str, reflection: str):
        self.reflections[target] = reflection

    def speak(self, prev_conversation: list[dict], topic: Optional[str], client: OpenAI, other_agents: list[str]) -> str:
            persona = f"이름: {self.name}, 나이: {self.age}, 직업: {self.occupation}, 성격: {self.personality}"
            
            relevant_memories = [m.fact for m in self.memories if m.source in other_agents or m.source == self.name]
            memory_txt = "\n".join(relevant_memories) if relevant_memories else "없음"
            
            relations = [f"{target}: {ref}" for target, ref in self.reflections.items() if target in other_agents]
            relation_txt = "\n".join(relations) if relations else "처음 만나는 사이"

            has_memory = len(relevant_memories) > 0

            system_msg = f""" 당신은 가상 시뮬레이션의 캐릭터입니다. 다음 페르소나에 완벽히 몰입하여 한 마디만 답변하세요.
    [당신의 프로필]
    {persona}

    [당신이 기억하는 사실들]
    {memory_txt}

    [상대방들과의 관계]
    {relation_txt}

    [대화 규칙]
    - 성격과 직업에 맞는 말투를 사용하세요.
    - {"이미 구면이거나 대화 나눈 기억이 있으므로, 자기소개는 생략하고 [당신이 기억하는 사실들]과 이전 대화 맥락을 바탕으로 자연스럽고 친근하게 대화를 이어가세요." if has_memory else "만약 처음 만나는 사이라면, 정중한 인사와 자기소개부터 시작하세요."}
    - 상대방이 직전에 한 말에 호응하며, 한 문장 혹은 두 문장 내외로만 짧게 대답하세요."""

            # 이전 대화 맥락 조립
            messages = [{"role": "system", "content": system_msg}]
            for conv in prev_conversation:
                role = "assistant" if conv["speaker"] == self.name else "user"
                messages.append({"role": role, "name": conv["speaker"], "content": conv["content"]})

            import os
            res = client.chat.completions.create(
                model=os.getenv("MODEL", "gpt-4o-mini"),
                messages=messages
            )
            
            return res.choices[0].message.content.strip()