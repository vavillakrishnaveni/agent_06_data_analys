
from agents.data_loader import DataLoader
from agents.anomaly_detector import AnomalyDetector

loader = DataLoader()
detector = AnomalyDetector()

df = loader.load_data("sample_data/sales_data.csv")

result = detector.detect_anomalies(df)

print("\n========== ANOMALY DETECTION AGENT ==========")

print("\nColumns Analyzed:")
print(result["columns_analyzed"])

print("\nANOMALY SUMMARY")

for column, details in result["column_results"].items():

    print(f"\nColumn: {column}")
    print("Lower Limit:", details["lower_limit"])
    print("Upper Limit:", details["upper_limit"])
    print("Anomaly Count:", details["anomaly_count"])
    print("Anomaly Values:", details["anomaly_values"])

print("\nTotal Anomaly Records:",
      result["total_anomaly_records"])

print("\nANOMALOUS RECORDS")

if result["anomaly_records"].empty:
    print("No anomalies detected.")
else:
    print(result["anomaly_records"].to_string(index=False))

print("\n==============================================")
