
from agents.data_loader import DataLoader

loader = DataLoader()

file_path = "sample_data/sales_data.csv"

print("\n========== DATA LOADER AGENT ==========")

# Load dataset
df = loader.load_data(file_path)

print("\nDataset loaded successfully!")

# Display overview
overview = loader.get_overview(df)

print("\n========== DATASET OVERVIEW ==========")

print("Total Rows:", overview["rows"])
print("Total Columns:", overview["columns"])

print("\nColumn Names:")
for column in overview["column_names"]:
    print("-", column)

print("\nData Types:")
for column, dtype in overview["data_types"].items():
    print(f"{column}: {dtype}")

print("\nMemory Usage:", overview["memory_usage"], "KB")

print("\n========== DATA PREVIEW ==========")
print(df.head())

print("\n======================================")
