import json
from datetime import datetime, timezone, timedelta

now = datetime.now(timezone.utc)
n = 0
for a in json.load(open("private/assignments.json")):
    if a["submitted"] or not a["due"]:
        continue
    d = datetime.fromisoformat(a["due"].replace("Z", "+00:00"))
    if a["missing"] or now - timedelta(days=1) < d < now + timedelta(days=2):
        n += 1

open("summary.md", "w").write(f"{n} assignments need attention. Open your page." if n else "")
