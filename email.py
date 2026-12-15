import json
from datetime import datetime, timezone, timedelta

now = datetime.now(timezone.utc)
rows = []
for a in json.load(open("docs/assignments.json")):
    if a["submitted"] or not a["due"]:
        continue
    d = datetime.fromisoformat(a["due"].replace("Z", "+00:00"))
    if a["missing"] or now - timedelta(days=1) < d < now + timedelta(days=2):
        rows.append(f"- {'**MISSING** ' if a['missing'] else ''}{a['course']}: {a['title']} ({a['due']})")

open("summary.md", "w").write("\n".join(rows))
