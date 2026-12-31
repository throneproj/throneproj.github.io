"""Writes the update feed that an app's update check reads, so that it needs no GitHub API request of its own.

Usage: update_feed.py desktop|android OUTPUT, with the gh CLI signed in. "releases" keeps the names of the API's release
list, which the apps read when the feed offers nothing: the latest stable release and any pre-release after it. An Android
release also carries its body and, as "manifest", its throne-update.json.
"""
import json
import subprocess
import sys

APPS = {
    "desktop": ("repos/throneproj/Throne", ".zip", ("name", "browser_download_url", "digest")),
    "android": ("repos/throneproj/ThroneForAndroid", ".apk", ("name", "browser_download_url", "size")),
}
MANIFEST = "throne-update.json"


def gh(path, *args):
    return subprocess.run(["gh", "api", path, *args], check=True, stdout=subprocess.PIPE).stdout.decode("utf-8")


app, output_path = sys.argv[1:]
repo, archive, asset_keys = APPS[app]
releases = []
for release in json.loads(gh(f"{repo}/releases")):
    if release["draft"]:
        continue
    assets = [asset for asset in release["assets"] if asset["state"] == "uploaded"]
    entry = {
        "tag_name": release["tag_name"],
        "prerelease": release["prerelease"],
        "html_url": release["html_url"],
        "assets": [{key: asset[key] for key in asset_keys} for asset in assets if asset["name"].endswith(archive)],
    }
    if app == "android":
        manifest = next((asset["id"] for asset in assets if asset["name"] == MANIFEST), None)
        if manifest is None:
            continue
        entry["body"] = release["body"] or ""
        entry["manifest"] = json.loads(gh(f"{repo}/releases/assets/{manifest}", "-H", "Accept: application/octet-stream"))
    releases.append(entry)
    if not release["prerelease"]:
        break
if not releases:
    sys.exit("no published release")

changelog = gh(f"{repo}/contents/CHANGELOG.md?ref={releases[0]['tag_name']}", "-H", "Accept: application/vnd.github.raw+json")
with open(output_path, "w", encoding="utf-8", newline="\n") as output:
    json.dump({"releases": releases, "changelog": changelog}, output, ensure_ascii=False, separators=(",", ":"))
    output.write("\n")
