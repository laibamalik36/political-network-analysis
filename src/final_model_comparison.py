
import csv
import matplotlib.pyplot as plt
import os

models = [
    ["KNN", 63.42, 0.609, 0.681],
    ["Logistic Regression", 44.97, 0.333, 0.479],
    ["Random Forest", 65.77, 0.638, 0.703],
    ["Neighbour Vote", 86.58, 0.851, 0.948]
]

os.makedirs("outputs/results", exist_ok=True)
os.makedirs("outputs/figures", exist_ok=True)

# Save comparison CSV
with open(
    "outputs/results/model_comparison.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:
    writer = csv.writer(file)

    writer.writerow([
        "Model", "Accuracy (%)", "F1 Score", "ROC-AUC"
    ])

    writer.writerows(models)

# Create comparison graph
names = [row[0] for row in models]
accuracy = [row[1] / 100 for row in models]
f1 = [row[2] for row in models]
auc = [row[3] for row in models]

x = range(len(names))
width = 0.25

plt.figure(figsize=(11, 6))

plt.bar(
    [i - width for i in x],
    accuracy,
    width,
    label="Accuracy"
)

plt.bar(
    x,
    f1,
    width,
    label="F1 Score"
)

plt.bar(
    [i + width for i in x],
    auc,
    width,
    label="ROC-AUC"
)

plt.xticks(list(x), names, rotation=10)
plt.ylim(0, 1.1)
plt.ylabel("Score")
plt.title("Comparison of Machine Learning Models")
plt.legend()
plt.tight_layout()

plt.savefig(
    "outputs/figures/model_comparison.png",
    dpi=300
)

plt.close()

print("Model comparison saved successfully!")
print("CSV: outputs/results/model_comparison.csv")
print("Graph: outputs/figures/model_comparison.png")
