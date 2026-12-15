import os, json, requests
BASE = os.environ["CANVAS_URL"]
H = {"Authorization": "Bearer " + os.environ["CANVAS_TOKEN"]}

items = requests.get(
    f"{BASE}/api/v1/planner/items",
    headers=H,
    params={"start_date": "2026-12-01", "per_page": 100},
).json()

out = [{
    "course": i.get("context_name"),
    "title": i["plannable"].get("title"),
    "due": i["plannable"].get("due_at") or i["plannable"].get("todo_date"),
    "url": BASE + i.get("html_url", ""),
} for i in items]

os.makedirs("docs", exist_ok=True)
json.dump(out, open("docs/assignments.json", "w"), indent=2)
