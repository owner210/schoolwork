import os, json, base64, requests
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

BASE = os.environ["CANVAS_URL"]
H = {"Authorization": "Bearer " + os.environ["CANVAS_TOKEN"]}
items = requests.get(f"{BASE}/api/v1/planner/items", headers=H,
    params={"start_date": "2026-12-01", "per_page": 100}).json()

def sub(i):
    s = i.get("submissions")
    return s if isinstance(s, dict) else {}

out = [{
    "course": i.get("context_name"),
    "title": i["plannable"].get("title"),
    "due": i["plannable"].get("due_at") or i["plannable"].get("todo_date"),
    "url": BASE + i.get("html_url", ""),
    "missing": bool(sub(i).get("missing")),
    "submitted": bool(sub(i).get("submitted")),
} for i in items]

salt, iv = os.urandom(16), os.urandom(12)
key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt,
                 iterations=200000).derive(os.environ["PASSPHRASE"].encode())
ct = AESGCM(key).encrypt(iv, json.dumps(out).encode(), None)
b = lambda x: base64.b64encode(x).decode()

os.makedirs("docs", exist_ok=True)
os.makedirs("private", exist_ok=True)
json.dump({"salt": b(salt), "iv": b(iv), "data": b(ct)}, open("docs/assignments.enc.json", "w"))
json.dump(out, open("private/assignments.json", "w"))
