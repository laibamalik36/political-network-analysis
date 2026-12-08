import csv
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Load features
X = []
y = []

with open("data/processed/blog_features.csv", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        X.append([
            float(row["in_degree"]),
            float(row["out_degree"]),
            float(row["pagerank"]),
            float(row["clustering"])
        ])
        y.append(int(row["label"]))

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Train model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

# Evaluation
print("--- Machine Learning Results ---")
print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))
print("Accuracy:", round(accuracy_score(y_test, predictions) * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(
    y_test,
    predictions,
    target_names=["Liberal", "Conservative"]
))

print("Confusion Matrix:")
print(confusion_matrix(y_test, predictions))