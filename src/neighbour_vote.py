
import csv

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    f1_score,
    roc_auc_score,
    classification_report,
    confusion_matrix
)

# Load labels
labels = []

with open("data/netset_polblogs/labels.tsv", encoding="utf-8") as file:
    for row in csv.reader(file, delimiter="\t"):
        labels.append(int(row[0]))

# Load graph connections
neighbors = [set() for _ in labels]

with open("data/netset_polblogs/adjacency.tsv", encoding="utf-8") as file:
    for row in csv.reader(file, delimiter="\t"):
        source = int(row[0])
        target = int(row[1])

        # Treat connections as undirected for voting
        neighbors[source].add(target)
        neighbors[target].add(source)

# Split node IDs
node_ids = list(range(len(labels)))

train_ids, test_ids = train_test_split(
    node_ids,
    test_size=0.2,
    random_state=42,
    stratify=labels
)

# Only training labels are available for voting
train_labels = {
    node: labels[node] for node in train_ids
}

majority_class = max(
    set(train_labels.values()),
    key=list(train_labels.values()).count
)

predictions = []
probabilities = []
actual = []

nodes_with_neighbors = 0

for node in test_ids:

    # Find neighbors whose labels are in training data
    known_neighbors = [
        n for n in neighbors[node]
        if n in train_labels
    ]

    if known_neighbors:
        nodes_with_neighbors += 1

        votes = [train_labels[n] for n in known_neighbors]
        conservative_ratio = sum(votes) / len(votes)

        probability = conservative_ratio
        prediction = 1 if conservative_ratio > 0.5 else 0

        if conservative_ratio == 0.5:
            prediction = majority_class

    else:
        # Fallback for nodes with no labeled training neighbors
        probability = sum(train_labels.values()) / len(train_labels)
        prediction = majority_class

    predictions.append(prediction)
    probabilities.append(probability)
    actual.append(labels[node])

# Evaluation
print("--- NEIGHBOUR VOTE RESULTS ---")
print("Training blogs:", len(train_ids))
print("Testing blogs:", len(test_ids))
print("Test blogs with training neighbors:", nodes_with_neighbors)

print(
    "Accuracy:",
    round(accuracy_score(actual, predictions) * 100, 2), "%"
)

print("F1 Score:", round(f1_score(actual, predictions), 3))
print("ROC-AUC:", round(roc_auc_score(actual, probabilities), 3))

print("\nClassification Report:")
print(classification_report(
    actual,
    predictions,
    target_names=["Liberal", "Conservative"]
))

print("Confusion Matrix:")
print(confusion_matrix(actual, predictions))
