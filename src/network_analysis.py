import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

# Load dataset
edges = pd.read_csv(
    "data/raw/out.dimacs10-polblogs",
    sep=r"\s+",
    comment="%",
    header=None
)

# Create directed graph
G = nx.from_pandas_edgelist(
    edges,
    source=0,
    target=1,
    create_using=nx.DiGraph()
)

# Display network information
print("Number of nodes:", G.number_of_nodes())
print("Number of edges:", G.number_of_edges())

# Draw network
plt.figure(figsize=(12, 9))

pos = nx.spring_layout(G, seed=42)

nx.draw_networkx(
    G,
    pos,
    node_size=15,
    with_labels=False,
    arrows=False
)

plt.title("Political Blogs Network")
plt.axis("off")
plt.show()

# Calculate degree of each node
in_degrees = dict(G.in_degree())
out_degrees = dict(G.out_degree())

# Average degree
average_in_degree = sum(in_degrees.values()) / G.number_of_nodes()
average_out_degree = sum(out_degrees.values()) / G.number_of_nodes()

# Network density
density = nx.density(G)

print("\n--- Network Analysis Results ---")
print("Average In-Degree:", round(average_in_degree, 2))
print("Average Out-Degree:", round(average_out_degree, 2))
print("Network Density:", round(density, 4))

# Find most connected blogs
top_in = sorted(in_degrees.items(), key=lambda x: x[1], reverse=True)[:5]
top_out = sorted(out_degrees.items(), key=lambda x: x[1], reverse=True)[:5]

print("\nTop 5 Blogs by In-Degree:")
print(top_in)

print("\nTop 5 Blogs by Out-Degree:")
print(top_out)

# Verify degree values of top 5 nodes
print("\n--- Degree Verification ---")

for node in [9, 163, 460, 5, 21]:
    print(
        f"Blog {node}: "
        f"In-Degree = {G.in_degree(node)}, "
        f"Out-Degree = {G.out_degree(node)}"
    )

# Check reciprocal connections
reciprocal_edges = sum(
    1 for u, v in G.edges()
    if G.has_edge(v, u)
)

print("Reciprocal connections:", reciprocal_edges)
print(
    "Reciprocity ratio:",
    round(reciprocal_edges / G.number_of_edges(), 4)
)