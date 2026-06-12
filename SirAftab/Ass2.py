import re
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold
from sklearn.metrics import accuracy_score

# 1. FORENSIC EXTRACTOR
class ForensicExtractor():
    def __init__(self, email):
        self.email = email
        self.lower_email = email.lower()
        self.words = self.lower_email.split()
        self.total_words = len(self.words) if len(self.words) > 0 else 1

    def sender_trust_score(self):
        if "@gmail.com" in self.email or "@yahoo.com" in self.email:
            return 2
        elif ".edu" in self.email or ".gov" in self.email:
            return 0
        elif ".xyz" in self.email or ".work" in self.email:
            return -2
        return 1

    def suspicious_emoji_count(self):
        emojis = ["🎉","🎁","🎈","💰","💵","💸","⚠️","🔴","🚨"]
        return sum(self.email.count(e) for e in emojis)

    def urgency_score(self):
        score = 0
        if "today only" in self.lower_email: score += 2
        if "now" in self.lower_email: score += 1
        if "!!!" in self.email: score += 2
        return score

    def suspicious_number_patterns(self):
        return 1 if re.search(r"\$\d{3,}", self.email) else 0

    def grammar_issues_count(self):
        count = 0
        if re.search(r"[a-z][A-Z]", self.email): count += 1
        if re.search(r"(.)\1{3,}", self.email): count += 1
        return count

    def shouting_frequency(self):
        return sum(1 for w in self.email.split() if w.isupper())

    def money_obsession(self):
        return self.email.count("$")

    def link_count(self):
        return self.email.count("http")

    def spam_word_monster(self):
        words = ["win","free","prize","money","click","now"]
        return sum(self.lower_email.count(w) for w in words)

    def suspicious_domains(self):
        return 1 if ".xyz" in self.email or ".work" in self.email else 0

    def attachment_mentioned(self):
        return 1 if any(k in self.lower_email for k in ["attached","invoice","pdf"]) else 0

    def link_density(self):
        return self.link_count() / self.total_words

    def subject_intensity(self):
        subject = self.email[:50]
        return subject.count("!") + subject.count("$")

    def avg_word_length(self):
        return sum(len(w) for w in self.words) / self.total_words

    def spam_ratio(self):
        spam_words = ["win","free","prize","money"]
        count = sum(self.lower_email.count(w) for w in spam_words)
        return count / self.total_words

    def subject_length(self):
        match = re.search(r"Subject:(.*)", self.email)
        return len(match.group(1)) if match else 0

    def extract(self):
        return [
            self.sender_trust_score(),
            self.suspicious_emoji_count(),
            self.urgency_score(),
            self.suspicious_number_patterns(),
            self.grammar_issues_count(),
            self.shouting_frequency(),
            self.money_obsession(),
            self.link_count(),
            self.spam_word_monster(),
            self.suspicious_domains(),
            self.attachment_mentioned(),
            self.link_density(),
            self.subject_intensity(),
            self.avg_word_length(),
            self.spam_ratio(),
            self.subject_length()
        ]
# 2. SAMPLE DATASET
emails = [
("""From: user@gmail.com
Subject: Meeting tomorrow
Body: Please attend meeting at 10am""", 0),

("""From: win@xyz.work
Subject: YOU WON $100000!!!
Body: Click here now http://spam.xyz""", 1),

("""From: bank@secure.com
Subject: Invoice attached
Body: Please check attached pdf""", 0),

("""From: prize@xyz.work
Subject: FREE MONEY!!!
Body: Claim now http://claim.xyz""", 1)
]


# 3. CREATE DATASET

data = []
for email, label in emails:
    obj = ForensicExtractor(email)
    features = obj.extract()
    features.append(label)
    data.append(features)

columns = [
    'sender_trust_score','emoji','urgency','numbers','grammar',
    'shouting','money','links','spam_words','suspicious_domain',
    'attachment','link_density','subject_intensity','avg_word_len',
    'spam_ratio','subject_length','label'
]

df = pd.DataFrame(data, columns=columns)

# SAVE CSV
df.to_csv("evidence_log.csv", index=False)

print("CSV Created:\n", df)


# 4. PREPROCESSING

X = df.drop("label", axis=1)
y = df["label"]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)


# 5. STRATIFIED K-FOLD + LOGISTIC REGRESSION
skf = StratifiedKFold(n_splits=2)
model = LogisticRegression()

accuracies = []

for train_idx, test_idx in skf.split(X_scaled, y):
    X_train, X_test = X_scaled[train_idx], X_scaled[test_idx]
    y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]

    model.fit(X_train, y_train)
    preds = model.predict(X_test)

    acc = accuracy_score(y_test, preds)
    accuracies.append(acc)

print("Accuracy:", sum(accuracies)/len(accuracies))


# 6. VISUALIZATIONS

# Histogram
plt.hist(df["subject_length"])
plt.title("Subject Length Distribution")
plt.show()

# Bar Chart
plt.bar(range(len(df)), df["money"])
plt.title("Money Obsession")
plt.show()

# Pie Chart
df["suspicious_domain"].value_counts().plot.pie(autopct='%1.1f%%')
plt.title("Suspicious Domains")
plt.show()

# Feature Importance
plt.bar(X.columns, model.coef_[0])
plt.xticks(rotation=90)
plt.title("Feature Importance")
plt.show()