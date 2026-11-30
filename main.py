import hashlib
import os
import shutil

ENTRY = "entry.txt"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), ENTRY)
    dst = os.path.join(output_dir, ENTRY)
    with open(src, "rb") as f:
        data = f.read()
    text = data.decode("utf-8")
    if not 1 <= len(text) <= 160:
        raise SystemExit(f"entry.txt must be 1-160 characters, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry.txt must not be only whitespace")
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != len(data):
        raise SystemExit("size mismatch after copy")
    expected = hashlib.sha256(data).hexdigest()
    with open(dst, "rb") as f:
        copied = f.read()
    if hashlib.sha256(copied).hexdigest() != expected:
        raise SystemExit("sha256 mismatch after copy")


if __name__ == "__main__":
    main()
