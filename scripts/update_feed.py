"""Writes the update feed that Throne's update check reads, so that it needs no GitHub API request of its own.

Usage: update_feed.py OUTPUT, with the gh CLI signed in. "releases" keeps the names of the API's release list, which the
app reads when the feed offers nothing: the latest stable release and any pre-release after it.
"""
import json
import subprocess
import sys

REPO = "repos/throneproj/Throne"


def gh(path, *args):
    return subprocess.run(["gh", "api", path, *args], check=True, stdout=subprocess.PIPE).stdout.decode("utf-8")


releases = []
for release in json.loads(gh(f"{REPO}/releases")):
    if release["draft"]:
        continue
    releases.append({
        "tag_name": release["tag_name"],
        "prerelease": release["prerelease"],
        "html_url": release["html_url"],
        "assets": [
            {key: asset[key] for key in ("name", "browser_download_url", "digest")}
            for asset in release["assets"]
            if asset["name"].endswith(".zip") and asset["state"] == "uploaded"
        ],
    })
    if not release["prerelease"]:
        break
if not releases:
    sys.exit("no published release")

changelog = gh(f"{REPO}/contents/CHANGELOG.md?ref={releases[0]['tag_name']}", "-H", "Accept: application/vnd.github.raw+json")
with open(sys.argv[1], "w", encoding="utf-8", newline="\n") as output:
    json.dump({"releases": releases, "changelog": changelog}, output, ensure_ascii=False, separators=(",", ":"))
    output.write("\n")
