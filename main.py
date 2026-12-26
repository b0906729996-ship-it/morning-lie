from pathlib import Path


def main():
    entry = Path(__file__).with_name("ENTRY.txt").read_text(encoding="ascii").strip()
    output = Path("/output")
    if output.is_dir():
        (output / "entry.txt").write_bytes(entry.encode("utf-8"))
    print(entry)


if __name__ == "__main__":
    main()
