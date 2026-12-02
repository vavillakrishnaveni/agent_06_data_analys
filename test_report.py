
from agents.data_loader import DataLoader
from agents.statistical_analyzer import StatisticalAnalyzer
from agents.anomaly_detector import AnomalyDetector
from agents.ai_insights import AIInsightsAgent
from agents.report_generator import ReportGenerator

loader = DataLoader()
analyzer = StatisticalAnalyzer()
detector = AnomalyDetector()
insights_agent = AIInsightsAgent()
report_generator = ReportGenerator()

df = loader.load_data("sample_data/sales_data.csv")

print("\nRunning business analysis...")

statistics = analyzer.analyze(df)

anomalies = detector.detect_anomalies(df)

print("\nGenerating AI insights...")

ai_result = insights_agent.generate_insights(df)

print("\nGenerating PDF, Excel and charts...")

anomaly_summary = {
    column: {
        "anomaly_count": details["anomaly_count"],
        "anomaly_values": details["anomaly_values"]
    }
    for column, details in anomalies["column_results"].items()
}

outputs = report_generator.generate_all(
    df,
    statistics,
    ai_result["insights"],
    anomaly_summary
)

print("\n========== REPORT GENERATOR ==========")

print("\nExecution Mode:", ai_result["mode"])

print("\nGenerated Files:")

print("PDF:", outputs["pdf"])
print("Excel:", outputs["excel"])

print("\nCharts:")

for chart in outputs["charts"]:
    print(chart)

print("\nAll reports generated successfully!")

print("\n======================================")
