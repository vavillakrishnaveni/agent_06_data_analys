
from agents.data_loader import DataLoader
from agents.statistical_analyzer import StatisticalAnalyzer

loader = DataLoader()
analyzer = StatisticalAnalyzer()

df = loader.load_data("sample_data/sales_data.csv")

result = analyzer.analyze(df)

print("\n========== STATISTICAL ANALYSIS AGENT ==========")

print("\nBUSINESS METRICS")

for key in [
    "total_revenue",
    "average_sales",
    "highest_sale",
    "lowest_sale",
    "total_transactions"
]:
    print(f"{key}: {result[key]}")

for key in [
    "revenue_by_product",
    "revenue_by_category",
    "revenue_by_region"
]:
    print(f"\n{key.replace('_', ' ').title()}:")

    for name, value in result[key].items():
        print(f"  {name}: {value}")

print("\nCORRELATION MATRIX")

correlation = result["correlation"]

for column, values in correlation.items():
    print(f"\n{column}:")
    for target, value in values.items():
        print(f"  {target}: {value}")

print("\n================================================")
