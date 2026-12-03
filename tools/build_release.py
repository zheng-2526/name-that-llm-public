"""Rebuild the v4.0.0 public Windows package from the frozen runtime and two model heads."""
import argparse
import hashlib
import json
import tempfile
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
RUNTIME_DIGEST = "3b980a7faa0dbc7f61e010d71956bd27eb3b721e2e9b04a36311d84cb575d9bf"
SOURCES = ("app.py", "reader.py", "text_language.py", "Start.cmd", "README.md", "SUPPORT.md",
           "docs/METHOD.md", "models/产品规则.json", "models/en_模型.json", "models/zh_模型.json")
NAME = "NameThatLLM-v4.0.0-Windows-x64.zip"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def put(archive, path, content):
    info = ZipInfo(path, (2026, 12, 3, 0, 0, 0))
    info.create_system = 3
    info.external_attr = 0o100644 << 16
    archive.writestr(info, content, compress_type=ZIP_DEFLATED, compresslevel=6)


def build(runtime, weights, output):
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output) as tmp:
        stage = Path(tmp) / NAME
        with ZipFile(runtime) as original, ZipFile(stage, "w") as archive:
            rows = []
            for info in sorted(original.infolist(), key=lambda x: x.filename):
                name = info.filename
                if not name.startswith("python/") or info.is_dir():
                    continue
                content = original.read(info)
                rows.append(f"{name}\t{digest(content)}\n")
                put(archive, name, content)
            if digest("".join(sorted(rows)).encode()) != RUNTIME_DIGEST:
                raise ValueError("Unexpected Python runtime contents")
            for name in SOURCES:
                content = (ROOT / name).read_bytes().replace(b"\r\n", b"\n")
                if name.endswith(".cmd"):
                    content = content.replace(b"\n", b"\r\n")
                put(archive, name, content)
            for lang in ("zh", "en"):
                meta = json.loads((ROOT / "models" / f"{lang}_模型.json").read_text(encoding="utf-8"))
                name = f"{lang}_模型.npz"
                content = (weights / name).read_bytes()
                if digest(content) != meta["sha256"]:
                    raise ValueError(f"Unexpected model digest for {lang}")
                put(archive, "models/" + name, content)
        with ZipFile(stage) as archive:
            if archive.testzip() is not None:
                raise ValueError("ZIP integrity check failed")
        with stage.open("rb") as stream:
            checksum = hashlib.file_digest(stream, "sha256").hexdigest()
        target = output / NAME
        if target.exists():
            with target.open("rb") as stream:
                if hashlib.file_digest(stream, "sha256").hexdigest() != checksum:
                    raise FileExistsError(f"Version already built with different contents: {target}")
        else:
            stage.replace(target)
        (output / "SHA256SUMS.txt").write_bytes(f"{checksum}  {NAME}\n".encode("ascii"))
        print(f"{checksum}  {NAME}  ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runtime-zip", required=True, type=Path, help="ZIP with the frozen python/ runtime")
    parser.add_argument("--weights", required=True, type=Path, help="Directory with the published zh and en NPZ files")
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    build(args.runtime_zip, args.weights, args.output)
