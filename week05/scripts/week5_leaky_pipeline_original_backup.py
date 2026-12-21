
"""Week 5 Thursday: this script reports a very good score.
Do not trust the number. Find what is wrong. Find every leakage
problem, fix it, and explain what changed."""

import re
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

df = pd.read_csv("week05/data/raw/week5_phishing_urls.csv")


def features(u):
    return [
        len(u),
        sum(c.isdigit() for c in u),
        u.count("-"),
        u.count("."),
        int("@" in u),
        int(u.startswith("https")),
        len(re.findall(r"[?&=]", u)),
        int(bool(re.search(r"\d+\.\d+\.\d+\.\d+", u))),
    ]


X = np.array([features(u) for u in df["url"]])
y = df["label"].values

X = StandardScaler().fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=1
)

model = LogisticRegression(max_iter=1000).fit(X_train, y_train)

print("Accuracy:", round(accuracy_score(y_test, model.predict(X_test)), 4))
