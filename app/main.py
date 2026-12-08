from pathlib import Path
from app.log_analyzer import analyze_log

log_file = Path("sample_logs/build_failure.log")

with log_file.open("r", encoding="utf-8") as file:
    log_content = file.read()

result = analyze_log(log_content)

print("\n===== AI DEVOPS INCIDENT ANALYZER =====")

print("\nError Type:", result["error_type"])
print("Root Cause:", result["root_cause"])
print("Suggested Solution:", result["solution"])

print("\n===== ANALYSIS COMPLETED =====")
