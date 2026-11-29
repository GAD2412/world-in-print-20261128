"""Publish the finished editorial plate in the competition sandbox."""

from pathlib import Path
from shutil import copyfile


def main(output: Path = Path("/output/entry.png")) -> None:
    plate = Path(__file__).with_name("edition.png")
    output.parent.mkdir(parents=True, exist_ok=True)
    copyfile(plate, output)


if __name__ == "__main__":
    main()
