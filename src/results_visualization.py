
import matplotlib.pyplot as plt

# Results from political echo chamber analysis
same_ideology = 17342
cross_ideology = 1683

# Results from degree-preserving randomization
actual_percentage = 91.15
random_average = 51.14

# Create two visualizations
fig, axes = plt.subplots(1, 2, figsize=(13, 5))

# Graph 1: Same vs cross ideology connections
categories = ["Same Ideology", "Cross Ideology"]
connections = [same_ideology, cross_ideology]

axes[0].bar(categories, connections)
axes[0].set_title("Political Connections")
axes[0].set_ylabel("Number of Connections")

for i, value in enumerate(connections):
    axes[0].text(i, value + 200, str(value), ha="center")

# Graph 2: Actual vs randomized network
labels = ["Original Network", "Randomized Average"]
percentages = [actual_percentage, random_average]

axes[1].bar(labels, percentages)
axes[1].set_title("Degree-Preserving Randomization Test")
axes[1].set_ylabel("Same-Ideology Connections (%)")
axes[1].set_ylim(0, 100)

for i, value in enumerate(percentages):
    axes[1].text(i, value + 2, f"{value}%", ha="center")

plt.suptitle("Political Echo Chamber Analysis", fontsize=15)
plt.tight_layout()

plt.savefig(
    "outputs/figures/political_echo_chamber_results.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Results visualization saved successfully!")
