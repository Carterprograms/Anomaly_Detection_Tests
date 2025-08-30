import json
import os

# File path to the log file
LOG_FILE = "odometry_log.json"

# Thresholds for anomaly detection
X_THRESHOLD = (-5.0, 5.0)  # Example thresholds for x position
Y_THRESHOLD = (-5.0, 5.0)  # Example thresholds for y position

def detect_anomalies(data):
    anomalies = []
    for entry in data:
        print(f"Processing entry: {entry}")  # Debugging
        x = entry.get("x", None)
        y = entry.get("y", None)
        timestamp = entry.get("timestamp", "unknown")

        if x is not None and not (X_THRESHOLD[0] <= x <= X_THRESHOLD[1]):
            print(f"Anomaly detected in x: {x}")  # Debugging
            anomalies.append(f"Anomaly detected in x at {timestamp}: {x}")
        if y is not None and not (Y_THRESHOLD[0] <= y <= Y_THRESHOLD[1]):
            print(f"Anomaly detected in y: {y}")  # Debugging
            anomalies.append(f"Anomaly detected in y at {timestamp}: {y}")
    return anomalies

def read_log_file(file_path):
    if not os.path.exists(file_path):
        print(f"Log File {file_path} not found.")
        return []
    
    valid_entries = []
    try:
        with open(file_path, "r") as file:
            lines = file.readlines()
            for line in lines:
                if line.strip():  # Skip empty lines
                    try:
                        valid_entries.append(json.loads(line))
                    except json.JSONDecodeError as e:
                        print(f"Skipping invalid JSON line: {line.strip()} - Error: {e}")
    except Exception as e:
        print(f"Error reading file {file_path}: {e}")
    return valid_entries

def main():
    try:
        # Read the log file
        data = read_log_file(LOG_FILE)

        # Detect anomalies
        anomalies = detect_anomalies(data)

        # Print anomalies
        if anomalies:
            print("Anomalies detected:")
            for anomaly in anomalies:
                print(anomaly)
        else:
            print("No anomalies detected.")
    except KeyboardInterrupt:
        print("\nProcess interrupted by the user. Exiting gracefully...")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()