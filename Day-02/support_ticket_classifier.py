
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Same model and settings for both prompts
MODEL = "openai/gpt-oss-120b"

tickets = [
    "I was charged twice for my monthly subscription.",
    "The application keeps crashing whenever I try to open it.",
    "I forgot my password and cannot log in to my account.",
    "I received the wrong product and want my money back.",
    "My order has not arrived even though the delivery date has passed."
]

categories = [
    "Billing",
    "Technical Issue",
    "Account Access",
    "Refund",
    "Delivery"
]

# Zero-shot prompt
zero_shot_prompt = """
Classify the support ticket into exactly one of these categories:
Billing, Technical Issue, Account Access, Refund, Delivery.

Return only the category name.
"""

# Few-shot prompt with examples
few_shot_prompt = """
Classify the support ticket into exactly one of these categories:
Billing, Technical Issue, Account Access, Refund, Delivery.

Examples:
Ticket: I cannot access my account because my password is not working.
Category: Account Access

Ticket: I paid for an order but was charged two times.
Category: Billing

Ticket: My package has not arrived yet.
Category: Delivery

Ticket: The app displays an error whenever I open it.
Category: Technical Issue

Ticket: I want my money back for a damaged product.
Category: Refund

Return only the category name.
"""

def classify_ticket(prompt, ticket):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": ticket}
        ],
        temperature=0
    )

    return response.choices[0].message.content.strip()

# Compare both prompting methods
for i, ticket in enumerate(tickets):
    zero_result = classify_ticket(zero_shot_prompt, ticket)
    few_result = classify_ticket(few_shot_prompt, ticket)

    print("\nTicket", i + 1)
    print("Ticket:", ticket)
    print("Zero-shot prediction:", zero_result)
    print("Few-shot prediction:", few_result)
    print("Correct label:", categories[i])
    print("-" * 60)
