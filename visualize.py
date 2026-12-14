
import pandas as pd
import matplotlib.pyplot as plt

# Read data from exported CSV
df = pd.read_csv("exported_countries.csv")

# Create scatter plot
plt.figure(figsize=(10, 6))

plt.scatter(
    df["population"],
    df["area"],
    color="blue",
    alpha=0.7
)

# Add title and labels
plt.title("Population vs Area of Countries")
plt.xlabel("Population")
plt.ylabel("Area (sq. km)")

# Add grid
plt.grid(True)

# Save plot as an image
plt.savefig("population_vs_area.png")

# Display plot
plt.show()

print("Graph saved successfully!")
