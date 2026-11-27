import base64
import os
from pathlib import Path


def main():
    here = Path(__file__).parent
    # Tolerate wrapped/whitespace-padded base64 shipped in the repo.
    encoded = "".join((here / "image.b64").read_text().split())
    data = base64.b64decode(encoded, validate=True)
    # Fail loudly rather than writing a corrupt entry the gate would reject.
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("decoded image is not a PNG")
    if len(data) > 1_048_576:
        raise ValueError("decoded image exceeds the 1 MiB gate cap")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.png"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)


if __name__ == "__main__":
    main()
