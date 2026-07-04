# =====================================
# Phishing Email Detection Model
# Pure Python Version
# =====================================

# Training dataset
emails = [
    "Congratulations! You won a free iPhone. Click here now.",
    "Your bank account has been suspended. Verify immediately.",
    "Claim your lottery prize today.",
    "Win cash now by clicking this secure link.",
    "Meeting scheduled for tomorrow at 10 AM.",
    "Please submit your assignment before tonight.",
    "Happy Birthday! Have a wonderful day.",
    "Project report has been attached.",
    "Let's have lunch tomorrow.",
    "Your Amazon order has been shipped."
]

labels = [
    "Phishing",
    "Phishing",
    "Phishing",
    "Phishing",
    "Safe",
    "Safe",
    "Safe",
    "Safe",
    "Safe",
    "Safe"
]

# Common phishing keywords
keywords = [
    "free", "winner", "won", "click", "verify",
    "lottery", "bank", "cash", "prize",
    "urgent", "link", "password", "account"
]


def predict_email(email):
    score = 0
    email = email.lower()

    for word in keywords:
        if word in email:
            score += 1

    if score >= 2:
        return "Phishing"
    else:
        return "Safe"


print("====== Phishing Email Detection ======\n")

correct = 0

for i in range(len(emails)):
    prediction = predict_email(emails[i])

    print("Email:", emails[i])
    print("Actual:", labels[i])
    print("Predicted:", prediction)
    print("-" * 50)

    if prediction == labels[i]:
        correct += 1

accuracy = (correct / len(emails)) * 100

print("\nAccuracy:", round(accuracy, 2), "%")

# Confusion Matrix
TP = TN = FP = FN = 0

for i in range(len(emails)):
    prediction = predict_email(emails[i])

    if labels[i] == "Phishing" and prediction == "Phishing":
        TP += 1
    elif labels[i] == "Safe" and prediction == "Safe":
        TN += 1
    elif labels[i] == "Safe" and prediction == "Phishing":
        FP += 1
    elif labels[i] == "Phishing" and prediction == "Safe":
        FN += 1

print("\nConfusion Matrix")
print("-------------------------")
print("TP:", TP)
print("FP:", FP)
print("FN:", FN)
print("TN:", TN)

# User Test
print("\n====== Test Your Own Email ======")
user_email = input("Enter an email: ")

result = predict_email(user_email)

print("\nPrediction:", result)