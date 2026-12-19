import os
from google import genai
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("Google_API_KEY")
if not api_key:
    raise ValueError("Google_API_KEY environment variable is not set.")
client = genai.Client(api_key=api_key)
response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="what is color the apple."
)

print(response.text)