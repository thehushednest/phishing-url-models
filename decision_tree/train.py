import sys
from pathlib import Path

from sklearn.tree import DecisionTreeClassifier

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import run


def build():
    return DecisionTreeClassifier(random_state=12)


if __name__ == "__main__":
    run("Decision tree", build())
