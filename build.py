"""Build the standalone WebHID updater from four existing firmware images."""
import argparse
import base64
import hashlib
import json
from pathlib import Path
import shutil


ROOT = Path(__file__).resolve().parent
IMAGES = {
    "candidate": ("0036-mute-beeps.bin", "f793525e7001efe88eed2800260f8d27d9e88c87b69487269925acbea983d8c8"),
    "original": ("0036.bin", "24f6b9a30d3418e789dc56d1a1ad0944cb6493f8dbb203756b4cc32c1f182c62"),
    "english": ("1015.bin", "4893aba8c1b8b6007c7bc4a6a7d5b4c449787773a4b720313e23e87eb4dc290b"),
    "english_mute": ("1015-mute-beeps.bin", "05406b1f917b6adf5c85cbda4952f66e0bbe0e6272cf1770d10fa34e19771e9c"),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--firmware-dir", type=Path, default=ROOT / "firmware")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "dist")
    args = parser.parse_args()

    images = {}
    for key, (filename, expected) in IMAGES.items():
        path = args.firmware_dir / filename
        try:
            payload = path.read_bytes()
        except OSError as exc:
            parser.exit(1, f"Falha ao ler {path}: {exc.strerror}\n")
        if hashlib.sha256(payload).hexdigest() != expected:
            parser.exit(1, f"SHA-256 inesperado: {path}\n")
        images[key] = {
            "base64": base64.b64encode(payload).decode("ascii"),
            "sha256": expected,
            "size": len(payload),
        }

    template = (ROOT / "src/index.html").read_text(encoding="utf-8")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / "index.html").write_text(
        template.replace("__IMAGES__", json.dumps(images)), encoding="utf-8"
    )
    shutil.copyfile(ROOT / "src/_headers", args.output_dir / "_headers")


if __name__ == "__main__":
    main()
