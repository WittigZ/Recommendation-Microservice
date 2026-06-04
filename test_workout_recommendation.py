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

criteria = input("Enter workout criteria such as beginner, cardio, strength, endurance, or fat loss: ")

Path("recommendation_response.json").write_text("")

with open("recommendation_request.txt", "w") as file:
    file.write("REQUEST WORKOUT " + criteria)

print("Workout recommendation request sent.")

result = wait_for_json_response("recommendation_response.json")

print("\nWorkout Recommendation Response:")
print(json.dumps(result, indent=4))
