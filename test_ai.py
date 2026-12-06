
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key or api_key == "your_api_key_here":
    raise ValueError("API key is missing or invalid.")

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model="gemini-4-hydrogen",
    contents="Correct this sentence and explain the grammar: I am study English every day."
)

print(response.text)
