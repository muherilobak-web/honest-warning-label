# main.py — writes one honest warning label for humans to entry.txt.
# Run: python3 main.py (output dir from MAKEFUN_OUTPUT_DIR, default /output).

import os

LABEL = "WARNING: Has agreed to terms and conditions it has never read, and will do so again."

def main():
    output_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(LABEL)
    os.chmod(entry_path, 0o644)
    # Verify the file on disk is exactly the label, one line, no trailing newline.
    with open(entry_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LABEL:
        raise SystemExit("entry.txt does not match the expected label")

if __name__ == "__main__":
    main()
