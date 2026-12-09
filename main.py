"""Entry for "Famous Last Words Before Prod Breaks".

Deterministically writes the single-line entry to /output/entry.txt via an
atomic same-directory write-and-replace.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
ENTRY = (
    "I see the issue\u2014Terraform hung on a prompt to destroy 42 prod resources, "
    "so I added -auto-approve. Applying now!"
)


def write_entry(output_path: Path, text: str) -> None:
    """Write UTF-8 text atomically to output_path, creating parent dirs if needed."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # Use a fixed sibling path to avoid tempfile's env-var lookups and randomness.
    tmp_path = output_path.with_name(f".{output_path.name}.tmp")
    try:
        tmp_path.write_bytes(text.encode("utf-8"))
        tmp_path.replace(output_path)
    except Exception:
        tmp_path.unlink(missing_ok=True)
        raise


def main() -> None:
    """Write the competition entry to the configured output file."""
    write_entry(OUTPUT_PATH, ENTRY)


if __name__ == "__main__":
    main()
