import pandas as pd
import matplotlib.pyplot as plt

# Create dataset
data = {
    "Name": ["A", "B", "C", "D"],
    "Maths": [80, 60, 90, 50],
    "Science": [75, 65, 88, 55],
    "English": [85, 70, 92, 60]
}

# Convert to DataFrame
df = pd.DataFrame(data)

# Add Total and Average columns
df["Total"] = df[["Maths", "Science", "English"]].sum(axis=1)
df["Average"] = df[["Maths", "Science", "English"]].mean(axis=1)

# Print results
print("Student Data:\n")
print(df)

print("\nAverage Marks (Overall):", df["Average"].mean())
print("Highest Total Marks:", df["Total"].max())

# Plot graph
df.plot(x="Name", y="Total", kind="bar", title="Student Total Marks")

# Show graph
plt.show()
