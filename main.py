from pathlib import Path

LINE = "He traded his best napping hours for a glowing rectangle, then wonders why I sit on it. The food arrives on time; the lap does not. Three stars \u2014 the bed is warm, the human is not."

OUT = Path("/output/entry.txt")
MAX_CHARS = 199


def checked_bytes(text):
    if not text or text != text.strip():
        raise ValueError("entry must be non-blank with no surrounding space")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit {MAX_CHARS}")
    return text.encode("utf-8")


def main():
    data = checked_bytes(LINE)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_bytes(data)
    if OUT.read_bytes() != data:
        raise ValueError("read-back mismatch")


if __name__ == "__main__":
    main()
