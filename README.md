🔐 Sentinel – Real-Time Log Anomaly Detection System

Sentinel is a Python-based DevOps security tool that monitors system log files in real time and detects anomalies such as errors, failures, and suspicious activities using Machine Learning.

This project helps DevOps and SRE teams automatically identify critical issues from large volumes of logs without manual inspection.

📌 Problem Statement

DevOps and SRE teams are overwhelmed by massive volumes of log files.
Manually analyzing logs to detect errors or security threats is slow, inefficient, and often happens after a system failure.

Sentinel solves this by:

Continuously monitoring logs

Automatically detecting anomalies

Alerting about critical issues in real time

🚀 Features

✅ Real-time log monitoring

✅ Anomaly detection using Machine Learning

✅ Detects errors, failures, and suspicious log entries

✅ Lightweight and easy to run

✅ Suitable for DevOps & Security use cases

🛠️ Technologies Used

Python 3

NumPy

Scikit-learn

Isolation Forest (ML Model)

📂 Project Structure

sentinel/
│
├── sentinel.py          # Main Python program
├── sample_logs.txt      # Sample log file for testing
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation

▶️ How to Run

python sentinel.py

The `sample_logs.txt` file contains example system logs used for testing anomaly detection.


📊 Output Example

[ANOMALY DETECTED]
ERROR Database connection failed

[ANOMALY DETECTED]
CRITICAL Unauthorized access detected

🔮 Future Enhancements

Email / SMS alerts

Dashboard visualization

Support for multiple log files

Integration with cloud platforms
