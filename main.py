from pathlib import Path

PITCH_LINE = (
    "Look, nobody likes a clammy towel, so I need $80K for SelfDry, "
    "a waterproof bath towel that repels every drop: you stand there dripping, "
    "sure, but you never touch a damp towel again."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(f"{PITCH_LINE}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
