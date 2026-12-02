
from agents.data_loader import DataLoader
from agents.data_cleaner import DataCleaner

loader = DataLoader()
cleaner = DataCleaner()

df = loader.load_data("sample_data/sales_data.csv")

cleaned_df, report = cleaner.clean_data(df)

print("\n========== DATA CLEANING AGENT ==========")

print("\nCleaning Report:")

for key, value in report.items():
    print(f"{key}: {value}")

print("\nCleaned Dataset Preview:")
print(cleaned_df.head())

print("\n=========================================")
