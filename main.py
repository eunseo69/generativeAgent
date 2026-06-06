import os

from dotenv import load_dotenv

from openai import OpenAI

from scripts.configs.preset import ROUNDS
from scripts.simulation import simulation

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '.env'))

if __name__ == "__main__":

    client = OpenAI(api_key=os.getenv("API_KEY"),
                    base_url="https://openrouter.ai/api/v1")

   
    sim = simulation(client=client,rounds=ROUNDS)
    sim. runScheduleSimulation()

   