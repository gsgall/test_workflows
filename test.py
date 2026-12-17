import json
import os
import subprocess
import sys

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

try:
    result = subprocess.run(
        cmd,
        capture_output=True,
        check=True,
        text=True,
    )

except Exception as e:
    print(e)
    sys.exit(1)


print(result.stdout)
print(result.stderr)
