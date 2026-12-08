
import csv

results = [
    ["Metric", "Value"],
    ["Total Blogs", 1490],
    ["Total Connections", 19025],
    ["Liberal to Liberal", 8387],
    ["Conservative to Conservative", 8955],
    ["Liberal to Conservative", 781],
    ["Conservative to Liberal", 902],
    ["Same Ideology Percentage", 91.15],
    ["Cross Ideology Percentage", 8.85],
    ["Random Label Average", 49.98],
    ["Random Label Z-score", 106.09],
    ["Random Label P-value", 0.001],
    ["Degree Preserving Random Average", 51.14],
    ["Degree Preserving Z-score", 120.33],
    ["Degree Preserving P-value", 0.0099]
]

output_path = "outputs/results/political_echo_chamber_results.csv"

with open(output_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(results)

print("Statistical results saved successfully!")
