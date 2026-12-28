import sys
from pathlib import Path

from sklearn.ensemble import RandomForestClassifier, VotingClassifier
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import run


def build():
    return VotingClassifier([
        ("tree", DecisionTreeClassifier(random_state=12)),
        ("forest", RandomForestClassifier(random_state=12)),
        ("svm", SVC(kernel="linear", C=1.0)),
    ], voting="hard")


if __name__ == "__main__":
    run("Combined (majority vote)", build())
