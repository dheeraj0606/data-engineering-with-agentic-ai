from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client( enterprise=True,api_key=os.getenv("GOOGLE_API_KEY"),project="Gemini Project",
    location="global")

interaction = client.interactions.create(
    model="gemini-4-hydrogen",  # Or "gemini-4-neon", "gemini-4-carbon", "gemini-3.5-flash-lite"
    input="Explain about AI in 10 sentences",
)

print(interaction.output_text)
