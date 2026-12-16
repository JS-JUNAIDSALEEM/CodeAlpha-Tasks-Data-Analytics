
import pandas as pd

data = {
    "Name": ["Ali", "Ahmed", "Sara", "John", "Ayesha"],
    "Age": [22, 25, 21, 24, 23],
    "Marks": [80, 75, 90, 65, 85]
}

df = pd.DataFrame(data)

# Display dataset
print("Dataset:")
print(df)

# Check data information
print("\nData Information:")
print(df.info())

# Statistical summary
print("\nStatistics:")
print(df.describe())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Average marks
print("\nAverage Marks:")
print(df["Marks"].mean())

# Highest marks
print("\nHighest Marks:")
print(df["Marks"].max())
