import requests
import time

URL = "http://127.0.0.1:5000"

print("\nMonitoring Started...\n")

while True:

    try:

        response = requests.get(URL)

        if response.status_code == 200:

            print("Application Status: RUNNING")

        else:

            print(
                f"Application Issue Detected | Status Code: {response.status_code}"
            )

    except Exception as e:

        print("Application Status: DOWN")
        print("Error:", e)

    print("-" * 50)

    time.sleep(10)