import re
import time
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.feature_extraction.text import HashingVectorizer

# -----------------------------
# Log parsing
# -----------------------------
LOG_REGEX = re.compile(r'^\[(?P<level>\w+)\]\s*(?P<message>.*)$')

vectorizer = HashingVectorizer(n_features=256, alternate_sign=False)

def parse_log(line):
    match = LOG_REGEX.match(line.strip())
    if match:
        return match.groupdict()
    return {"level": "UNKNOWN", "message": line.strip()}

def extract_features(parsed):
    level_map = {
        "DEBUG": 0,
        "INFO": 1,
        "WARN": 2,
        "ERROR": 3,
        "CRITICAL": 4
    }
    level = level_map.get(parsed["level"], -1)
    msg = parsed["message"]

    text_vec = vectorizer.transform([msg]).toarray()[0]
    return np.append(text_vec, [level, len(msg)])

# -----------------------------
# Tail log file (real-time)
# -----------------------------
def tail_file(filepath):
    with open(filepath, "r") as file:
        file.seek(0, 2)  # go to end of file
        while True:
            line = file.readline()
            if not line:
                time.sleep(0.5)
                continue
            yield line

# -----------------------------
# Main real-time monitor
# -----------------------------
def run_realtime(logfile):
    print("🚀 Sentinel Real-Time Log Monitoring Started")
    print("📄 Monitoring file:", logfile)
    print("⏳ Collecting warm-up logs...\n")

    model = IsolationForest(contamination=0.1, random_state=42)
    warmup_data = []

    for line in tail_file(logfile):
        parsed = parse_log(line)
        features = extract_features(parsed)

        # Train model with first 50 logs
        if len(warmup_data) < 50:
            warmup_data.append(features)
            continue

        if len(warmup_data) == 50:
            model.fit(np.array(warmup_data))
            print("✅ Model trained. Live monitoring started.\n")
            warmup_data.append("done")
            continue

        score = model.decision_function([features])[0]

        if score < 0:
            print("🔴 ANOMALY DETECTED:", parsed["message"])
        else:
            print("🟢 NORMAL:", parsed["message"])

# -----------------------------
# Run
# -----------------------------
if __name__ == "__main__":
    run_realtime("sample_logs.txt")


