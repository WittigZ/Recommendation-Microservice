import json
import time
from pathlib import Path


def wait_for_json_response(response_file, timeout_seconds=10):
    response_path = Path(response_file)

    for second in range(timeout_seconds):
        if response_path.exists() and response_path.read_text().strip() != "":
            with open(response_path, "r") as file:
                return json.load(file)

        time.sleep(1)

    print("ERROR: No response received. Make sure the correct microservice is running.")
    exit()

Path("recommendation_response.json").write_text("")

with open("recommendation_request.txt", "w") as file:
    file.write("REQUEST TASK")

print("Task recommendation request sent.")

result = wait_for_json_response("recommendation_response.json")

print("\nTask Recommendation Response:")
print(json.dumps(result, indent=4))
