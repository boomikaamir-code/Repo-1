
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("API key not found!")
else:
    client = Groq(api_key=api_key)

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": "Hello! Introduce yourself in one sentence."
            }
        ]
    )

    print(response.choices[0].message.content)
print("Python is working!")
print("My Groq project is starting...")