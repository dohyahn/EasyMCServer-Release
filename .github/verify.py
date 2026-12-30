"""Validate the exact release archive before making it available to the updater."""
import base64
import hashlib
import json
from pathlib import Path
import plistlib
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
import zipfile

tag = sys.argv[1]
if not re.fullmatch(r"v\d+\.\d+\.\d+", tag) or not __debug__:
    raise ValueError("Expected a stable version tag and enabled assertions")
pinned = "rO8L7mOMjbl9JlaBFa0hGnzkGVxkNf7E7NZoE0QDVzw="
name = "EasyMCServer-macOS.zip"
archive = Path(name)
manifest = json.loads(Path("update.json").read_bytes())
assert tag == "v" + manifest["version"] and manifest["build"] > 5
digest = hashlib.sha256(archive.read_bytes()).hexdigest()
assert digest == manifest["sha256"]
assert Path(name + ".sha256").read_text().strip() == f"{digest}  {name}"
with tempfile.TemporaryDirectory() as tmp:
    key = Path(tmp, "key.der")
    sig = Path(tmp, "signature")
    key.write_bytes(bytes.fromhex("302a300506032b6570032100") + base64.b64decode(pinned))
    sig.write_bytes(base64.b64decode(manifest["signature"], validate=True))
    subprocess.run(["openssl", "pkeyutl", "-verify", "-pubin", "-keyform", "DER",
                    "-inkey", key, "-rawin", "-in", name, "-sigfile", sig], check=True)
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    root = "EasyMCServer.app/Contents/"
    info = plistlib.loads(z.read(root + "Info.plist"))
    assert info["CFBundleIdentifier"] == "com.dohyahn.EasyMCServer"
    assert info["CFBundleExecutable"] == "ServerManager"
    assert info["CFBundleName"] == info["CFBundleDisplayName"] == "EasyMCServer"
    assert info["SUPublicEDKey"] == pinned
    assert info["CFBundleShortVersionString"] == manifest["version"]
    assert info["CFBundleVersion"] == str(manifest["build"])
    assert info["LSMinimumSystemVersion"] == manifest["minimum"]
    assert z.getinfo(root + "MacOS/ServerManager").external_attr >> 16 & 0o111
    assert z.getinfo(root + "Resources/TickProbe.jar").file_size > 0
ns = "{http://www.andymatuschak.org/xml-namespaces/sparkle}"
item = ET.parse("appcast.xml").find("./channel/item")
assert item.findtext(ns + "version") == str(manifest["build"])
assert item.findtext(ns + "shortVersionString") == manifest["version"]
assert item.findtext(ns + "minimumSystemVersion") == manifest["minimum"]
enclosure = item.find("enclosure")
assert enclosure.get(ns + "edSignature") == manifest["signature"]
assert enclosure.get("length") == str(archive.stat().st_size)
assert enclosure.get("url") == f"https://github.com/dohyahn/EasyMCServer-Release/releases/download/{tag}/{name}"
print(f"Validated EasyMCServer {tag} build {manifest['build']} SHA-256 {digest}")
