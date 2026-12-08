import pandas as pd

# Dataset file path
file_path = "data/raw/out.dimacs10-polblogs"

# Read the edge list
edges = pd.read_csv(
    file_path,
    sep=r"\s+",
    comment="%",
    header=None
)

# Display first 5 rows
print(edges.head())

# Display dataset information
print("Total connections:", len(edges))
print("Total columns:", len(edges.columns))

# Count unique nodes
all_nodes = pd.concat([edges[0], edges[1]])
total_nodes = all_nodes.nunique()

print("Total unique nodes:", total_nodes)

# Check duplicate connections
duplicate_edges = edges.duplicated().sum()

print("Duplicate connections:", duplicate_edges)

# Check missing values
missing_values = edges.isnull().sum().sum()

print("Missing values:", missing_values)