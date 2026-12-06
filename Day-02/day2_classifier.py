import llm
import json

model = llm.get_model("groq/openai/gpt-oss-120b")

tickets = [
    ("I was billed twice for my monthly plan, and now my login isn't working either.", "Billing"),
    ("My password reset email never arrived in my inbox.", "Account Access"),
    ("Can you help me change the shipping address on my profile?", "Needs Review"),
    ("My credit card was declined, so I can't access my dashboard.", "Billing"),
    ("Please help me.", "Needs Review")
]

prompts = {
    "Zero-Shot": """Classify the ticket as Billing, Account Access, or Needs Review.
Return one label only.
If it has both a billing and sign-in issue, choose Billing.

Ticket: """,

    "Few-Shot": """Classify the ticket as Billing, Account Access, or Needs Review.
Return one label only.
If it has both a billing and sign-in issue, choose Billing.

Examples:
"Charged twice; can't sign in." -> Billing
"My login link expired." -> Account Access
"Please help." -> Needs Review

Ticket: """,

    "JSON": """Classify the ticket as Billing, Account Access, or Needs Review.
If it has both a billing and sign-in issue, choose Billing.
Return only valid JSON with one key: "label".

Ticket: """
}

scores = {"Zero-Shot": 0, "Few-Shot": 0, "JSON": 0}

for i, (ticket, expected) in enumerate(tickets, 1):
    print(f"\nTicket {i}: {ticket}")
    print("Expected:", expected)

    for method, prompt in prompts.items():
        response = model.prompt(prompt + ticket)
        result = response.text().strip()

        print(f"{method}: {result}")

        if method == "JSON":
            try:
                data = json.loads(result)
                if set(data.keys()) == {"label"} and data["label"] == expected:
                    scores[method] += 1
            except (json.JSONDecodeError, AttributeError):
                pass
        elif result == expected:
            scores[method] += 1

print("\n========== FINAL RESULTS ==========")

for method, score in scores.items():
    print(f"{method} Score: {score}/5")