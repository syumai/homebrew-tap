"""Read GitHub's latest stable release or apply a previously checked version."""
import json
import re
import sys
from pathlib import Path

base = "https://github.com/syumai/mymo/releases/download"
pattern = r"[0-9]+\.[0-9]+\.[0-9]+"
formula = Path("Formula/mymo.rb")
source = formula.read_text()
current = re.search(r'/download/v(' + pattern + r')/', source)[1]
checksum = re.search(r'sha256 "([a-f0-9]{64})"', source)[1]

if len(sys.argv) == 1:
    release = json.load(sys.stdin)
    tag = release["tag_name"]
    if release["draft"] or release["prerelease"] or not re.fullmatch("v" + pattern, tag):
        sys.exit("Expected a stable release")
    version = tag[1:]
    name = f"mymo-{version}-go.tar.gz"
    asset, = (a for a in release["assets"] if a["name"] == name)
    if asset["state"] != "uploaded" or asset["browser_download_url"] != f"{base}/{tag}/{name}":
        sys.exit("Unexpected build kit")
    digest = re.fullmatch(r"sha256:([0-9a-f]{64})", asset["digest"])[1]
else:
    version, digest = sys.argv[1:]
    if not re.fullmatch(pattern, version) or not re.fullmatch(r"[0-9a-f]{64}", digest):
        sys.exit("Invalid version or SHA-256")

if version == current and digest != checksum:
    sys.exit("Published checksum changed. Review the release manually.")
if tuple(map(int, version.split("."))) < tuple(map(int, current.split("."))):
    sys.exit("Refusing a downgrade")
if version != current:
    old = f'{base}/v{current}/mymo-{current}-go.tar.gz'
    if source.count(old) != 1:
        sys.exit("Unexpected formula URL")
    formula.write_text(source.replace(old, old.replace(current, version)).replace(checksum, digest))
    print(f"version={version}")
    print(f"digest={digest}")
