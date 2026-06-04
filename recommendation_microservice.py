import json
import time
from pathlib import Path

REQUEST_FILE = Path("recommendation_request.txt")
RESPONSE_FILE = Path("recommendation_response.json")

TASK_DATA_FILE = Path("tasks.json")
WORKOUT_DATA_FILE = Path("workouts.json")


def load_json(path):
    with open(path, "r") as file:
        return json.load(file)


def write_response(data):
    with open(RESPONSE_FILE, "w") as file:
        json.dump(data, file, indent=4)


def priority_score(priority):
    priority = priority.lower()

    if priority == "high":
        return 3
    elif priority == "medium":
        return 2
    else:
        return 1


def recommend_tasks():
    tasks = load_json(TASK_DATA_FILE)

    incomplete_tasks = []

    for task in tasks:
        if task.get("status", "").lower() != "completed":
            incomplete_tasks.append(task)

    sorted_tasks = sorted(
        incomplete_tasks,
        key=lambda task: (
            -priority_score(task.get("priority", "low")),
            task.get("due_date", "9999-99-99")
        )
    )

    return {
        "request_type": "task_recommendation",
        "recommendations": sorted_tasks[:2]
    }


def recommend_workouts(criteria):
    workouts = load_json(WORKOUT_DATA_FILE)
    criteria = criteria.lower().strip()

    matches = []

    for workout in workouts:
        difficulty = workout.get("difficulty", "").lower()
        category = workout.get("category", "").lower()
        goal = workout.get("goal", "").lower()

        if criteria == difficulty or criteria == category or criteria == goal:
            matches.append(workout)

    if len(matches) == 0:
        return {
            "request_type": "workout_recommendation",
            "criteria": criteria,
            "message": "No exact matches found. Returning first available workouts.",
            "recommendations": workouts[:2]
        }

    return {
        "request_type": "workout_recommendation",
        "criteria": criteria,
        "recommendations": matches[:2]
    }


def handle_request(request_text):
    parts = request_text.strip().split()

    if len(parts) < 2 or parts[0].upper() != "REQUEST":
        return {
            "error": "Invalid request. Use REQUEST TASK or REQUEST WORKOUT <criteria>."
        }

    request_type = parts[1].upper()

    if request_type == "TASK":
        return recommend_tasks()

    if request_type == "WORKOUT":
        criteria = "beginner"

        if len(parts) >= 3:
            criteria = parts[2]

        return recommend_workouts(criteria)

    return {
        "error": "Unknown request type. Use TASK or WORKOUT."
    }


def main():
    print("Recommendation microservice running...")
    print("Waiting for requests in recommendation_request.txt")

    last_request = ""

    while True:
        if REQUEST_FILE.exists():
            request_text = REQUEST_FILE.read_text().strip()

            if request_text != "" and request_text != last_request:
                last_request = request_text
                result = handle_request(request_text)
                write_response(result)
                print("Processed request:", request_text)

        time.sleep(1)


if __name__ == "__main__":
    main()
