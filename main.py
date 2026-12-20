"""Write the funniest one-line sick-day excuse to the entry file."""
from pathlib import Path

EXCUSE = (
    "I can't come in today: my cold has moved into my sinuses "
    "with luggage, changed the locks, and put my fever in charge "
    "of the thermostat."
)


def main() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(f"{EXCUSE}\n", encoding="utf-8")


if __name__ == "__main__":
    raise SystemExit(main())
