def read_file(filename: str) -> str | None:
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()
    except (FileNotFoundError, PermissionError, UnicodeDecodeError, OSError) as e:
        print(f"I/O Error reading '{filename}': {e}")
        return None


def validate_transactions(content: str) -> list[str]:
    if not content or not content.strip():
        raise ValueError("Transaction file is empty.")

    lines = [clean for line in content.splitlines() if (clean := line.strip())]
    return lines


raw_content = read_file("data/transactions.txt")

if raw_content is None:
    print("System alert: Could not access file on disk.")
else:
    try:
        valid_rows = validate_transactions(raw_content)
        print(f"Ready to process {len(valid_rows)} transactions.")
    except ValueError as e:
        print(f"Data alert: {e}")
print(raw_content)
