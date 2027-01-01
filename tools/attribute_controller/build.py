"""Generate the catalog, test the native host and cross-build the Windows x64 package offline."""
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import zipfile

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[1] / "exports" / "attribute-controller"
OUT.mkdir(parents=True, exist_ok=True)
env = dict(os.environ, CGO_ENABLED="0", GOPROXY="off", GOTOOLCHAIN="local", GOWORK="off")


def run(*args):
    subprocess.run(args, cwd=HERE, env=env, check=True)


run(sys.executable, "catalog.py", OUT / "catalog.csv")
run("go", "test", "-buildvcs=false", ".")
env.update(GOOS="windows", GOARCH="amd64")
exe = OUT / "AttributeController.exe"
run("go", "build", "-buildvcs=false", "-trimpath", "-ldflags=-s -w -H=windowsgui", "-o", exe, ".")
data = exe.read_bytes()
pe = int.from_bytes(data[60:64], "little")
if data[:2] != b"MZ" or data[pe:pe+6] != b"PE\x00\x00\x64\x86" or data[pe+92:pe+94] != b"\x02\x00":
    raise RuntimeError("expected a Windows x64 GUI executable")
(OUT / "SHA256.txt").write_text(hashlib.sha256(data).hexdigest() + "  " + exe.name + "\n", encoding="ascii")
archive = OUT / "AttributeController-win64.zip"
with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as package:
    for part in [exe, OUT / "catalog.csv", OUT / "SHA256.txt", HERE / "README.md"]:
        package.write(part, part.name)
with zipfile.ZipFile(archive) as package:
    if package.testzip() is not None:
        raise RuntimeError("archive check failed")
print(archive)
