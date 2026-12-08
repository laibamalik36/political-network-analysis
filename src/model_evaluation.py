
import csv
import os
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    confusion_matrix,
    ConfusionMatrixDisplay,
    RocCurveDisplay
)

labels = []

with open("data/netset_polblogs/labels.tsv", encoding="utf-8") as file:
    for row in csv.reader(file, delimiter="\t"):
        labels.append(int(row[0]))

neighbors = [set() for _ in labels]

with open("data/netset_polblogs/adjacency.tsv", encoding="utf-8") as file:
    for row in csv.reader(file, delimiter="\t"):
        u, v = int(row[0]), int(row[1])
        neighbors[u].add(v)
        neighbors[v].add(u)

train_ids, test_ids = train_test_split(
    list(range(len(labels))),
    test_size=0.2,
    random_state=42,
    stratify=labels
)

train_labels = {n: labels[n] for n in train_ids}

majority = max(
    set(train_labels.values()),
    key=list(train_labels.values()).count
)

actual = []
predictions = []
probabilities = []

for node in test_ids:
    known = [n for n in neighbors[node] if n in train_labels]

    if known:
        votes = [train_labels[n] for n in known]
        probability = sum(votes) / len(votes)
        prediction = 1 if probability > 0.5 else 0

        if probability == 0.5:
            prediction = majority
    else:
        probability = sum(train_labels.values()) / len(train_labels)
        prediction = majority

    actual.append(labels[node])
    predictions.append(prediction)
    probabilities.append(probability)

os.makedirs("outputs/figures", exist_ok=True)

# Confusion Matrix
cm = confusion_matrix(actual, predictions)

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Liberal", "Conservative"]
)

display.plot()
plt.title("Neighbour Vote - Confusion Matrix")
plt.tight_layout()
plt.savefig("outputs/figures/confusion_matrix.png", dpi=300)
plt.close()

# ROC Curve
RocCurveDisplay.from_predictions(actual, probabilities)
plt.title("Neighbour Vote - ROC Curve")
plt.tight_layout()
plt.savefig("outputs/figures/roc_curve.png", dpi=300)
plt.close()

print("Evaluation graphs saved successfully!")
print("Confusion Matrix:", cm.tolist())
print("Saved in outputs/figures/")
