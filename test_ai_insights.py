
from agents.data_loader import DataLoader
from agents.ai_insights import AIInsightsAgent

loader = DataLoader()
agent = AIInsightsAgent()

df = loader.load_data("sample_data/sales_data.csv")

print("\nGenerating AI business insights...\n")

result = agent.generate_insights(df)

print("========== AI INSIGHTS AGENT ==========")
print("Execution Mode:", result["mode"])

print("\nBUSINESS ANALYSIS\n")
print(result["insights"])

print("\n=======================================")
