import json
import os
import matplotlib.pyplot as plt
from datetime import datetime

# File path to the velocity log file
LOG_FILE = "velocity_log.json"

# Threshold for velocity anomaly detection
VELOCITY_THRESHOLD = (0.0, 20.0)  # Example thresholds for velocity (min, max)

def detect_anomalies(data):
    anomalies = []
    for entry in data:
        print(f"Processing entry: {entry}")  # Debugging
        velocity = entry.get("velocity", None)
        timestamp = entry.get("timestamp", None)

        # Check if velocity is outside the acceptable range
        if velocity is not None and not (VELOCITY_THRESHOLD[0] <= velocity <= VELOCITY_THRESHOLD[1]):
            # Convert timestamp from milliseconds to a readable datetime
            readable_timestamp = datetime.fromtimestamp(timestamp / 1000).isoformat()
            print(f"Anomaly detected in velocity: {velocity}")  # Debugging
            anomalies.append(f"Anomaly detected in velocity at {readable_timestamp}: {velocity}")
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

def plot_velocity(data):
    # Extract timestamps and velocities
    timestamps = []
    velocities = []

    for entry in data:
        timestamp = entry.get("timestamp", None)
        velocity = entry.get("velocity", None)

        if timestamp and velocity is not None:
            # Convert timestamp from milliseconds to datetime object
            timestamps.append(datetime.fromtimestamp(timestamp / 1000))
            velocities.append(velocity)

    # Convert timestamps to seconds since the start
    if timestamps:
        start_time = timestamps[0]
        time_in_seconds = [(t - start_time).total_seconds() for t in timestamps]

        # Create the plot
        plt.figure(figsize=(10, 6))
        plt.plot(time_in_seconds, velocities, marker='o', label='Velocity')
        plt.axhline(VELOCITY_THRESHOLD[0], color='red', linestyle='--', label='Min Threshold')
        plt.axhline(VELOCITY_THRESHOLD[1], color='red', linestyle='--', label='Max Threshold')

        # Add labels, title, and legend
        plt.title("Velocity vs Time")
        plt.xlabel("Time (seconds)")
        plt.ylabel("Velocity")
        plt.legend()
        plt.grid(True)

        # Show the plot
        plt.show()
    else:
        print("No valid data to plot.")

def main():
    # Read the velocity log file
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

    # Plot the velocity data
    plot_velocity(data)

if __name__ == "__main__":
    main()