from collections import defaultdict
from itertools import combinations
from pathlib import Path


def read_input() -> str:
    return (
        Path("/Users/nobelsmith/projects/advent_of_code_2026/day_three/data/input.txt")
        .read_text()
        .strip()
    )


def format_forest(forest: str) -> list[list[str]]:
    return [list(i) for i in forest.splitlines()]


def map_trees(forest: list[list[str]]) -> list[tuple[int, int]]:
    tree_cords: list[tuple[int, int]] = []
    for y, row in enumerate(forest):
        for x, v in enumerate(row):
            if v == "#":
                tree_cords.append((x, y))
    return tree_cords


def count_squares(tree_cords: list[tuple[int, int]]) -> int:
    trees: set[tuple[int, int]] = set(tree_cords)

    columns: dict[int, list[int]] = defaultdict(list)
    for x, y in tree_cords:
        columns[x].append(y)

    count = 0
    for x, ys in columns.items():
        # Each pair of trees in a column is the left side of a possible square.
        for y1, y2 in combinations(sorted(ys), 2):
            side = y2 - y1
            # Only look to the right, so each square is counted once.
            if (x + side, y1) in trees and (x + side, y2) in trees:
                count += 1
    return count


def main() -> None:
    forest = read_input()
    formatted_forest: list[list[str]] = format_forest(forest)
    tree_cords: list[tuple[int, int]] = map_trees(forest=formatted_forest)
    print(count_squares(tree_cords=tree_cords))


if __name__ == "__main__":
    main()
