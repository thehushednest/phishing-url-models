"""Shared steps: load the data, split it, and score a model."""
import argparse

import pandas as pd
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split

# Left out in 2021: many timeouts, or no difference between the two groups.
DROPPED = ["Domain", "Num _HiddenTags", "Num_Hyperlinks", "Num_Iframe", "RightClick_Disabled"]


def load(path):
    """Return X_train, X_test, y_train, y_test (80:20). Label 1 is phishing."""
    data = pd.read_csv(path).drop(columns=DROPPED, errors="ignore")
    return train_test_split(data.drop(columns="Label"), data["Label"],
                            test_size=0.2, random_state=12)


def scores(actual, predicted):
    return {
        "accuracy": accuracy_score(actual, predicted),
        "precision": precision_score(actual, predicted, zero_division=0),
        "recall": recall_score(actual, predicted, zero_division=0),
        "f1": f1_score(actual, predicted, zero_division=0),
    }


def report(name, actual, predicted):
    print(name + ": " + "  ".join(f"{k} {v:.3f}" for k, v in scores(actual, predicted).items()))


def run(name, model):
    p = argparse.ArgumentParser(description=f"Train and test: {name}")
    p.add_argument("csv")
    X_train, X_test, y_train, y_test = load(p.parse_args().csv)
    model.fit(X_train, y_train)
    report(name + " (train)", y_train, model.predict(X_train))
    report(name + " (test)", y_test, model.predict(X_test))
