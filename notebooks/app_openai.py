from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPEN_API_KEY"))

result = client.responses.create(
    model="gpt-6.3-astra",
    input="""Explain me about Machine Learnign in 10 sentences""",
    reasoning={"effort": "high"},
)

print(result.output_text)