
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["Ali", "Ahmed", "Sara", "John", "Ayesha"],
    "Marks": [80, 75, 90, 65, 85]
}

df = pd.DataFrame(data)

# Create bar chart
plt.bar(df["Name"], df["Marks"])

# Add title and labels
plt.title("Students Marks Analysis")
plt.xlabel("Students")
plt.ylabel("Marks")

# Show grid
plt.grid(axis="y")

# Display chart
plt.show()

print("Chart created successfully!")
