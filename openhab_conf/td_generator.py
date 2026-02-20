import json
import os
import sys

BASE_URL = "http://localhost:8080"
HTML_DIR = "/openhab/conf/html"
DIRECTORY_FILE = HTML_DIR + "/td-directory.json"
ITEMS = ["LivingRoomLight", "KitchenLight"]

os.makedirs(HTML_DIR, exist_ok=True)

if len(sys.argv) > 1 and sys.argv[1] not in ("--stdout",):
    items_to_generate = [sys.argv[1]]
else:
    items_to_generate = ITEMS

directory = {"things": []}

for item in items_to_generate:
    td = {
        "@context": "https://www.w3.org/2019/wot/td/v1",
        "title": item,
        "security": [{"scheme": "nosec"}],
        "properties": {
            "status": {
                "type": "boolean",
                "forms": [
                    {"href": f"{BASE_URL}/rest/items/{item}", "contentType": "application/json"}
                ]
            }
        },
        "actions": {
            "toggle": {
                "forms": [
                    {"href": f"{BASE_URL}/rest/items/{item}", "contentType": "text/plain"}
                ]
            }
        },
        "links": [
            {"rel": "directory", "href": f"{BASE_URL}/static/td-directory.json"}
        ]
    }

    file_path = os.path.join(HTML_DIR, f"td-{item}.json")
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(td, f, indent=2)

    print(f"TD saved: {file_path}")

    directory["things"].append({
        "id": item,
        "type": "Lightbulb",
        "location": "Unknown",
        "td": f"{BASE_URL}/static/td-{item}.json"
    })
print(directory)
with open(DIRECTORY_FILE, "w", encoding="utf-8") as f:
    json.dump(directory, f, indent=2)
print(f"TD Directory updated: {DIRECTORY_FILE}")