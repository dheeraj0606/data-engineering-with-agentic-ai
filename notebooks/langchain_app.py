import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI


#testing with langchain
load_dotenv()

llm= ChatGoogleGenerativeAI(model="gemini-3.7-flesh", api_key=os.getenv("GOOGLE_API_KEY"))

response=llm.invoke("Explain me about prabhas in 10 sentences")

print(response.content)
