import json
import os

with open(os.environ["GITHUB_EVENT_PATH"]) as f:
    event = json.load(f)

print(json.dumps(event, indent=4))
