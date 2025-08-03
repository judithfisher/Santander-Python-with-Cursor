import pandas as pd

# Read the CSV file       
df = pd.read_csv('numbers.csv')

# Display the data
print("Data from numbers.csv:")
print(df)

# print("\nData info:")
# print(df.info())

# Display basic statistics
# print("\nBasic statistics:")
# print(df.describe())

# Calculate and display simple statistics for each column
print("\n" + "="*50)
print("SIMPLE STATISTICS BY COLUMN")
print("="*50)

for column in df.columns:
    print(f"\n{column} column:")
    print(f"  Mean: {df[column].mean():.2f}")
    print(f"  Median: {df[column].median():.2f}")
    print(f"  Standard Deviation: {df[column].std():.2f}")
    print(f"  Min: {df[column].min()}")
    print(f"  Max: {df[column].max()}")

