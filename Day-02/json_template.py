
import os
import json
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

# Load API key from the main project folder
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODEL = "openai/gpt-oss-120b"

# Five test tickets
tickets = [
    "I was charged twice for my monthly subscription.",
    "The application keeps crashing whenever I try to open it.",
    "I forgot my password and cannot log in to my account.",
    "I received the wrong product and want my money back.",
    "My order has not arrived even though the delivery date has passed."
]

# JSON prompt template
prompt = """
Classify the given support ticket into exactly one category:
Billing, Technical Issue, Account Access, Refund, Delivery.

Return the answer in valid JSON using this format:
{
    "category": "Billing"
}

Return only a JSON object. Do not include markdown or explanations.
"""

valid_count = 0

for i, ticket in enumerate(tickets, start=1):
    print("\nTicket:", i)
    print("Input:", ticket)

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": prompt},
                {"role": "user", "content": ticket}
            ],
            temperature=0,
            response_format={"type": "json_object"}
        )

        result = response.choices[0].message.content

        # Check whether the response is valid JSON
        parsed_result = json.loads(result)

        if (
            isinstance(parsed_result, dict)
            and isinstance(parsed_result.get("category"), str)
            and parsed_result["category"] in [
                "Billing",
                "Technical Issue",
                "Account Access",
                "Refund",
                "Delivery"
            ]
        ):
            valid_count += 1
            print("JSON Response:", parsed_result)
            print("Valid JSON: Yes")
        else:
            print("JSON Response:", result)
            print("Valid JSON: No")

    except Exception as e:
        print("Error:", e)
        print("Valid JSON: No")

print("\n------------------------------")
print("Valid JSON Responses:", valid_count, "/ 5")
print("------------------------------")
