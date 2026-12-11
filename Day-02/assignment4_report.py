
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

tickets = [
    {
        "ticket": "I was charged twice for my monthly subscription.",
        "label": "Billing"
    },
    {
        "ticket": "The application keeps crashing whenever I try to open it.",
        "label": "Technical Issue"
    },
    {
        "ticket": "I forgot my password and cannot log in to my account.",
        "label": "Account Access"
    },
    {
        "ticket": "I received the wrong product and want my money back.",
        "label": "Refund"
    },
    {
        "ticket": "My order has not arrived even though the delivery date has passed.",
        "label": "Delivery"
    }
]

categories = [
    "Billing", "Technical Issue", "Account Access",
    "Refund", "Delivery"
]

# Zero-shot prompt
zero_shot_prompt = """
Classify the support ticket into exactly one of these categories:
Billing, Technical Issue, Account Access, Refund, Delivery.

Return only the category name.
"""

# Few-shot prompt
few_shot_prompt = """
Classify the support ticket into exactly one category:
Billing, Technical Issue, Account Access, Refund, Delivery.

Examples:
Ticket: I cannot access my account because I forgot my password.
Category: Account Access

Ticket: I was charged twice.
Category: Billing

Ticket: My parcel has not arrived.
Category: Delivery

Ticket: The app crashes when I open it.
Category: Technical Issue

Ticket: I want a refund for the wrong product.
Category: Refund

Return only the category name.
"""

def classify(prompt, ticket):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": ticket}
        ],
        temperature=0
    )
    return response.choices[0].message.content.strip()


def calculate_score(prompt):
    correct = 0

    for item in tickets:
        prediction = classify(prompt, item["ticket"])
        print("Ticket:", item["ticket"])
        print("Expected:", item["label"])
        print("Predicted:", prediction)

        if prediction.lower() == item["label"].lower():
            correct += 1

    return correct


print("ZERO-SHOT PROMPT")
print(zero_shot_prompt)
zero_score = calculate_score(zero_shot_prompt)

print("\nFEW-SHOT PROMPT")
print(few_shot_prompt)
few_score = calculate_score(few_shot_prompt)

# Check valid JSON responses
json_prompt = """
Classify the support ticket into exactly one category:
Billing, Technical Issue, Account Access, Refund, Delivery.

Return a JSON object with this format:
{"category": "Billing"}
Return only valid JSON.
"""

valid_json = 0

for item in tickets:
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": json_prompt},
                {"role": "user", "content": item["ticket"]}
            ],
            temperature=0,
            response_format={"type": "json_object"}
        )

        result = json.loads(response.choices[0].message.content)

        if (
            isinstance(result, dict)
            and isinstance(result.get("category"), str)
            and result["category"] in categories
        ):
            valid_json += 1

    except Exception:
        pass

# Final report
print("\n========== ASSIGNMENT 4 REPORT ==========")
print("Zero-shot routing score:", zero_score, "/ 5")
print("Few-shot routing score:", few_score, "/ 5")
print("Valid JSON score:", valid_json, "/ 5")

print("\nLimitation:")
print("The classifier may misunderstand ambiguous tickets or assign an incorrect category.")

print("=========================================")
