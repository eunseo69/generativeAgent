import os
import json

# from scripts.agent import Memory

class simulation:
    def __init__(self, rounds: list[dict], client):
        from scripts.configs.preset import AGENTS
        self.agents = AGENTS 
        self.rounds = rounds
        self.client = client

    def runSimulation(self):
        pass

   
    def runScheduleSimulation(self):
        """
        임의로 가상의 시간과 공간을 정의하고
        이틀 동안 에이전트들의 스케줄에 따라 자동 매칭 대화를 제어하세요.
        """
        hours = ["08:00", "12:00", "15:00", "19:00", "22:00"]
        locations = ["집", "학교", "카페", "레스토랑", "약국"]

        print("\n==================================================")
        print(" 스케줄 기반 가상 시뮬레이션 (이틀 간)을 시작합니다.")
        print("==================================================")

        for day in [1, 2]:
            print(f"\n☀️ [DAY {day}] 하루가 시작되었습니다.")
            print("--------------------------------------------------")
            
            # [단계 A] 하루 시작 전, 각 Agent가 Planning Prompt를 통해 장소 계획 수립 (docx 요구사항 21번)
            for name, agent in self.agents.items():
                planning_prompt = f"""당신은 {agent.name}입니다. (나이: {agent.age}, 직업: {agent.occupation}, 성격: {agent.personality})
오늘 하루 동안 각 시간대에 어디서 시간을 보낼지 스케줄을 짜야 합니다.
제공된 장소 목록: {locations}
제공된 시간대: {hours}

반드시 다른 설명 없이 오직 아래와 같은 정확한 JSON Dictionary 형식으로만 응답하세요.
출력 예시: {{"08:00": "집", "12:00": "레스토랑", "15:00": "카페", "19:00": "학교", "22:00": "집"}}"""

                res = self.client.chat.completions.create(
                    model=os.getenv("MODEL", "gpt-4o-mini"),
                    messages=[{"role": "user", "content": planning_prompt}]
                )
                
                try:
                    content = res.choices[0].message.content.strip()
                    if "```json" in content:
                        content = content.split("```json")[1].split("```")[0].strip()
                    agent.schedule = json.loads(content)
                    print(f"[{agent.name}]의 오늘 계획: {agent.schedule}")
                except Exception as e:
                   
                    agent.schedule = {"08:00": "집", "12:00": "레스토랑", "15:00": "카페", "19:00": "집", "22:00": "집"}

            print("\n--------------------------------------------------")
            print(f" [DAY {day}] 시간대별 이동 및 자동 대화 시작")
            print("--------------------------------------------------")


            for hour in hours:
                print(f"\n 현재 시간 - {hour}")
                
                current_location_map = {}
                for name, agent in self.agents.items():
                    loc = agent.schedule.get(hour, "집")
                    if loc not in current_location_map:
                        current_location_map[loc] = []
                    current_location_map[loc].append(agent)


                for loc, present_agents in current_location_map.items():
                
                    if len(present_agents) >= 2:
                        agent_names = [a.name for a in present_agents]
                        print(f" [{loc}]에 {', '.join(agent_names)} 가 모였습니다. 대화를 시작합니다.")
                        
                       
                        conversation = []
                        turns_per_round = 4 
                        
                        for t in range(turns_per_round):
                     
                            speaker = present_agents[t % len(present_agents)]
                            other_names = [a.name for a in present_agents if a.name != speaker.name]
                            
      
                            saying = speaker.speak(conversation, None, self.client, other_names)
                            conversation.append({"speaker": speaker.name, "content": saying})
                            print(f"   [{speaker.name}]: {saying}")
                        
                       
                        full_conv_text = "\n".join([f"{c['speaker']}: {c['content']}" for c in conversation])
                        
                       
                        print(f"   [시스템] '{loc}' 대화 종료. Fact 추출 및 Reflection 업데이트를 진행합니다...")
                        self.extract_facts_and_reflect(present_agents, full_conv_text)
                    else:
               
                        if present_agents:
                            print(f" [{loc}]에는 {present_agents[0].name} 혼자 있습니다. ")
                        # simulation.py 파일 맨 아래에 추가 (runScheduleSimulation 함수와 들여쓰기 라인을 맞춰주세요!)

        print("\n==================================================")
        print("이틀 스케줄 시뮬레이션이 모두 종료되었습니다.")
        print("==================================================")

    def extract_facts_and_reflect(self, present_agents, full_conv_text):
            """
            대화 내용을 OpenAI LLM에 보내어 각 에이전트 입장에서 
            기억해야 할 중요한 Fact들을 추출하고 기억에 추가합니다.
            """
            import os
            # 💡 Memory 객체를 다루기 위해 원래 프로젝트에 있던 Memory 클래스를 가져옵니다.
            from scripts.agent import Memory

            print(f"\n   [시스템] 현재 모인 사람들({', '.join([a.name for a in present_agents])})의 기억 업데이트 중...")

            for agent in present_agents:
                reflection_prompt = f"""당신은 '{agent.name}'의 기억입니다.
    아래는 당신을 포함한 사람들이 방금 나눈 대화 내용입니다.

    [대화 내용]
    {full_conv_text}

    이 대화에서 당신({agent.name})이 새로 알게 된 타인의 정보나 중요한 Fact를 추출하세요.
    반드시 다른 설명 없이 오직 아래와 같은 JSON List 형식으로만 응답하세요.
    출력 예시: [{{"fact": "Sarah는 최근에 이 동네로 이사 온 작가이다.", "source": "Sarah"}}]
    (만약 새로 알게 된 중요한 사실이 없다면 빈 리스트 [] 만 반환하세요.)"""

                try:
                    res = self.client.chat.completions.create(
                        model=os.getenv("MODEL", "gpt-4o-mini"),
                        messages=[{"role": "user", "content": reflection_prompt}]
                    )
                    
                    content = res.choices[0].message.content.strip()
                    
                    if "```json" in content:
                        content = content.split("```json")[1].split("```")[0].strip()
                    elif "```" in content:
                        content = content.split("```")[1].strip()

                    new_facts = json.loads(content)
                    
                    if isinstance(new_facts, list) and len(new_facts) > 0:
                        for item in new_facts:
                            memory_obj = Memory(fact=item.get("fact", ""), source=item.get("source", ""))
                            agent.memories.append(memory_obj)
                        print(f"   └─ [{agent.name}]의 기억에 {len(new_facts)}개의 새로운 사실이 추가되었습니다!")
                    else:
                        print(f"   └─ [{agent.name}]은(는) 이번 대화에서 새로 기억할 만한 사실이 없다고 판단했습니다.")

                except Exception as e:
                    print(f"   [{agent.name}] 기억 추출 중 오류 발생: {e}")