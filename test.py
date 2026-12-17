import json
import os
import subprocess

with open(os.environ["GITHUB_EVENT_PATH"]) as f:
    event = json.load(f)

cmd = [
    "gh",
    "pr",
    "view",
    f"{event["number"]}",
    #    "--repo",
    #    "idaholab/moose",
    "--json",
    "commits",
    "--jq",
    ".commits[] | .authors[].login",
]

result = subprocess.run(
    cmd,
    capture_output=True,
    check=True,
    text=True,
)

print(result.stdout)
print(result.stderr)
