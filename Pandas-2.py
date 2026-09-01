import pandas as pd

# Q1
roll_no = input("Enter your roll number: ")

last_two_digits = [int(d) for d in roll_no[-2:]]

fixed_entries = [
    {
        "question": "what is the annual fee",
        "answer": "The annual fee is Rs 500.",
        "keywords": "fee cost price charge",
        "category": "billing"
    },
    {
        "question": "how to reset password",
        "answer": "Go to Settings > Reset Password.",
        "keywords": "password reset login",
        "category": "account"
    },
    {
        "question": "what are your working hours",
        "answer": "We are open 9 AM to 5 PM.",
        "keywords": "hours timing open time",
        "category": "general"
    },
    {
        "question": "how can i pay the fee",
        "answer": "You can pay via UPI, card, or net banking.",
        "keywords": "pay payment upi fee",
        "category": "billing"
    }
]

categories = ["billing", "account", "general"]

personalized_entries = []

for d in last_two_digits:
    category = categories[d % 3]

    if category == "billing":
        question = "how can i check my payment status"
        answer = "You can check your payment status from the billing section."
        keywords = "payment status billing transaction"

    elif category == "account":
        question = "how do i update my registered mobile number"
        answer = "You can update your registered mobile number from account settings."
        keywords = "mobile number update account"

    else:
        question = "how can i contact customer support"
        answer = "You can contact customer support through the help section."
        keywords = "support help contact"

    personalized_entries.append({
        "question": question,
        "answer": answer,
        "keywords": keywords,
        "category": category
    })

faq_data = fixed_entries + personalized_entries
df = pd.DataFrame(faq_data)

print(df)


# Q2
def score_query(query, df):
    query_words = set(query.lower().split())
    results = []

    for index, row in df.iterrows():
        keywords = set(row["keywords"].lower().split())
        question_words = set(row["question"].lower().split())

        score = len(query_words & keywords)
        score += len(query_words & question_words)

        if score > 0:
            results.append((index, score))

    results.sort(key=lambda x: x[1], reverse=True)

    for index, score in results:
        print("Score:", score)
        print(df.loc[index])
        print()

    return results


query = input("Enter your query: ")
score_query(query, df)


# Q3
def same_category(category_name, df):
    return df[df["category"] == category_name]["question"]

category_name = personalized_entries[0]["category"]
print(same_category(category_name, df))


# Q4
index = 0

new_keyword = input("Enter a new keyword: ")

df.loc[index, "keywords"] = (
    df.loc[index, "keywords"] + " " + new_keyword
)

df.to_csv(roll_no + "_faq_data.csv", index=False)

print(df)


# Q5
print(df.groupby("category").size())


# Q6
def score_query_with_ties(query, df):
    query_words = set(query.lower().split())
    scores = []

    for index, row in df.iterrows():
        keywords = set(row["keywords"].lower().split())
        question_words = set(row["question"].lower().split())

        score = len(query_words & keywords)
        score += len(query_words & question_words)

        if score > 0:
            scores.append((index, score))

    if not scores:
        print("No matching entries found.")
        return

    highest_score = max(score for index, score in scores)

    matches = [
        index for index, score in scores
        if score == highest_score
    ]

    print("Highest score:", highest_score)

    for index in matches:
        print(df.loc[index])
        print()


# Q6 Tie
score_query_with_ties("fee", df)


# Q6 No Tie
score_query_with_ties("password", df)