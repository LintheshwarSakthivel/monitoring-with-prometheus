
from flask import Flask
import time

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello! Welcome to the session of monitoring with Kubernetes.\n"

@app.route("/health")
def health():
    return {"status": "healthy"}

@app.route("/cpu-intensive-task")
def work():
    print("Starting CPU-intensive workload")
    result = 0

    for item in range(1, 500000):
        result += item * item

    return {"message": "Work completed", "result": result}

@app.route("/simulate-delay")
def simulate_delay():
    print("Starting slow request simulation")
    time.sleep(2)
    return {"message": "Slow response completed"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
