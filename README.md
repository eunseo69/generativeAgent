Generative Agent Simulation

여러 Agent가 가상의 공간 안에서 만나 대화하고, 대화에서 얻은 사실과 관계 요약을 Memory에 저장하고 활용하는 Python 기반 시뮬레이션 시스템입니다.

## 핵심 구현 기능
- Agent Persona: 이름, 나이, 직업, 성격 등을 반영한 페르소나 몰입 대화 구현
- Memory Stream: 대화 내용을 기반으로 중요한 Fact를 추출하고 기억에 반영
- Context-Aware Dialogue: 구면인 상대방을 기억하고, 이전 대화 맥락을 이어가는 대화 로직

## 실행 방법
```bash
# 의존성 라이브러리 설치
pip install -r requirement.txt

# 시뮬레이션 실행
PYTHONPATH=. python3 main.py
