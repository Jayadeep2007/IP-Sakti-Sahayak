
import os
from dotenv import load_dotenv
from google import genai

# Load API key from .env file
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Send a test question
response = client.models.generate_content(
    model="gemini-3.7-flash",
    contents="Introduce yourself as the AI assistant of IP-SAKTI Sahayak."
)

# Display Gemini's response
print("\nGemini Response:")
print(response.text)
