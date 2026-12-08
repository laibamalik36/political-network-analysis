# import csv
# import pandas as pd

# base_path = "data/netset_polblogs/"

# # Load blog names
# with open(base_path + "names.tsv", encoding="utf-8") as file:
#     names = [row[0] for row in csv.reader(file, delimiter="\t")]

# # Load political labels
# with open(base_path + "labels.tsv", encoding="utf-8") as file:
#     labels = [int(row[0]) for row in csv.reader(file, delimiter="\t")]

# # Create mapping
# data = []

# for node_id in range(len(names)):
#     data.append({
#         "node": node_id,
#         "blog": names[node_id],
#         "label": labels[node_id],
#         "ideology": "Liberal" if labels[node_id] == 0 else "Conservative"
#     })

# df = pd.DataFrame(data)

# # Save results
# df.to_csv(
#     "data/processed/political_labels.csv",
#     index=False
# )

# print("Political label mapping saved!")
# print("\nFirst 5 records:")
# print(df.head())

# print("\nLabel distribution:")
# print(df["ideology"].value_counts())

import csv

base_path = "data/netset_polblogs/"

# Load blog names
with open(base_path + "names.tsv", encoding="utf-8") as file:
    names = [row[0] for row in csv.reader(file, delimiter="\t")]

# Load political labels
with open(base_path + "labels.tsv", encoding="utf-8") as file:
    labels = [int(row[0]) for row in csv.reader(file, delimiter="\t")]

# Create mapping
data = []

for node_id in range(len(names)):
    data.append([
        node_id,
        names[node_id],
        labels[node_id],
        "Liberal" if labels[node_id] == 0 else "Conservative"
    ])

# Save CSV file
output_path = "data/processed/political_labels.csv"

with open(output_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow(["node", "blog", "label", "ideology"])
    writer.writerows(data)

print("Political label mapping saved!")

print("\nFirst 5 records:")
for row in data[:5]:
    print(row)

print("\nLabel distribution:")

liberal = sum(1 for row in data if row[3] == "Liberal")
conservative = sum(1 for row in data if row[3] == "Conservative")

print("Liberal:", liberal)
print("Conservative:", conservative)
print("Total:", len(data))