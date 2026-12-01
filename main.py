from pathlib import Path

PITCH_LINE = (
    "I'm asking $80K—okay, $40K—for SelfDry, "
    "a waterproof bath towel that repels every drop: yes, you drip-dry "
    "shivering on the bathmat, but you never touch a damp towel again."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(f"{PITCH_LINE}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
