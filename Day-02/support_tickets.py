
# Assignment 2 - Question 1
# Create five fictional support tickets and label them

tickets = [
    {
        "id": 1,
        "ticket": "I was charged twice for my monthly subscription.",
        "label": "Billing"
    },
    {
        "id": 2,
        "ticket": "The application keeps crashing whenever I try to open it.",
        "label": "Technical Issue"
    },
    {
        "id": 3,
        "ticket": "I forgot my password and cannot log in to my account.",
        "label": "Account Access"
    },
    {
        "id": 4,
        "ticket": "I received the wrong product and want my money back.",
        "label": "Refund"
    },
    {
        "id": 5,
        "ticket": "My order has not arrived even though the delivery date has passed.",
        "label": "Delivery"
    }
]

# Display the tickets and their labels
for item in tickets:
    print("Ticket ID:", item["id"])
    print("Ticket:", item["ticket"])
    print("Correct Label:", item["label"])
    print("-" * 50)
