from pathlib import Path

INPUT_PATH = Path(__file__).resolve().parents[2] / "data" / "input.txt"


def read_input() -> str:
    return INPUT_PATH.read_text().strip()


def part_one(data: str) -> int:
    raise NotImplementedError


def main():
    data = read_input()
    print(f"part one: {part_one(data)}")


if __name__ == "__main__":
    main()
