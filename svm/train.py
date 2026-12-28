import sys
from pathlib import Path

from sklearn.svm import SVC

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import run


def build():
    return SVC(kernel="linear", C=1.0)


if __name__ == "__main__":
    run("SVM", build())
