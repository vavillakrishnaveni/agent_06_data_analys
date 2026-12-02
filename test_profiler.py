
from agents.data_loader import DataLoader
from agents.data_profiler import DataProfiler

loader = DataLoader()
profiler = DataProfiler()

df = loader.load_data("sample_data/sales_data.csv")

result = profiler.profile_data(df)

print("\n========== DATA PROFILING AGENT ==========")

print("\nMissing Values:")
for column, count in result["missing_values"].items():
    print(f"{column}: {count}")

print("\nDuplicate Rows:", result["duplicate_rows"])

print("\nUnique Values:")
for column, count in result["unique_values"].items():
    print(f"{column}: {count}")

print("\nNumerical Statistics:")
for column, stats in result["numerical_summary"].items():
    print(f"\n{column}")
    for metric, value in stats.items():
        print(f"  {metric}: {value}")

print("\nCategorical Summaries:")
for column, counts in result["categorical_summary"].items():
    print(f"\n{column}:")
    for value, count in counts.items():
        print(f"  {value}: {count}")

print("\n==========================================")
