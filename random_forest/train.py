import sys
from pathlib import Path

from sklearn.ensemble import RandomForestClassifier

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import run


def build():
    return RandomForestClassifier(random_state=12)


if __name__ == "__main__":
    run("Random forest", build())
