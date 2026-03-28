import pandas as pd

rows = [
    {
        "id": 1,
        "task_type": "billing",
        "customer_message": "I was charged twice for my monthly subscription and need a refund."
    },
    {
        "id": 2,
        "task_type": "bug",
        "customer_message": "The app crashes every time I try to upload a photo."
    },
    {
        "id": 3,
        "task_type": "feature_request",
        "customer_message": "Please add dark mode. The bright screen hurts my eyes at night."
    },
    {
        "id": 4,
        "task_type": "account",
        "customer_message": "I cannot log into my account even after resetting my password."
    },
    {
        "id": 5,
        "task_type": "shipping",
        "customer_message": "My order says delivered, but I never received the package."
    },
    {
        "id": 6,
        "task_type": "billing",
        "customer_message": "Why did my invoice increase this month when I did not change my plan?"
    },
    {
        "id": 7,
        "task_type": "bug",
        "customer_message": "Search is taking forever to load and sometimes shows no results."
    },
    {
        "id": 8,
        "task_type": "account",
        "customer_message": "I want to change the email connected to my account, but I cannot find the setting."
    },
    {
        "id": 9,
        "task_type": "feature_request",
        "customer_message": "Can you add Google Calendar integration for scheduling?"
    },
    {
        "id": 10,
        "task_type": "shipping",
        "customer_message": "My package arrived damaged and one item is missing."
    },
    {
        "id": 11,
        "task_type": "billing",
        "customer_message": "I canceled last week, so why was I charged again today?"
    },
    {
        "id": 12,
        "task_type": "bug",
        "customer_message": "The save button freezes the page whenever I edit my profile."
    },
    {
        "id": 13,
        "task_type": "account",
        "customer_message": "I got locked out after too many login attempts and now I do not know what to do."
    },
    {
        "id": 14,
        "task_type": "feature_request",
        "customer_message": "It would be really helpful if I could export my data as a CSV file."
    },
    {
        "id": 15,
        "task_type": "shipping",
        "customer_message": "How long does international shipping usually take? Mine has not updated in days."
    },
    {
        "id": 16,
        "task_type": "billing",
        "customer_message": "I need a copy of my receipt for reimbursement."
    },
    {
        "id": 17,
        "task_type": "bug",
        "customer_message": "Notifications are not showing up on my phone anymore."
    },
    {
        "id": 18,
        "task_type": "account",
        "customer_message": "Can I merge two accounts that were created with different email addresses?"
    },
    {
        "id": 19,
        "task_type": "feature_request",
        "customer_message": "Please add a calendar view for tasks instead of only the list view."
    },
    {
        "id": 20,
        "task_type": "shipping",
        "customer_message": "I entered the wrong shipping address. Can it still be changed before it ships?"
    },
]

df = pd.DataFrame(rows)
df.to_csv("data/prompts.csv", index=False)

print("Created data/prompts.csv with", len(df), "rows.")