
import csv

from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    f1_score,
    roc_auc_score,
    classification_report
)

# Load dataset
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

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Define models
models = {
    "KNN": make_pipeline(
        StandardScaler(),
        KNeighborsClassifier(n_neighbors=5)
    ),

    "Logistic Regression": make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=1000)
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )
}

# Train and evaluate
print("--- MODEL COMPARISON ---")

for name, model in models.items():

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    probabilities = model.predict_proba(X_test)[:, 1]

    print("\nModel:", name)
    print("Accuracy:", round(accuracy_score(y_test, predictions) * 100, 2), "%")
    print("F1 Score:", round(f1_score(y_test, predictions), 3))
    print("ROC-AUC:", round(roc_auc_score(y_test, probabilities), 3))

    print(classification_report(
        y_test,
        predictions,
        target_names=["Liberal", "Conservative"]
    ))
