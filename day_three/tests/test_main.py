import pytest

from day_three.main import (
    count_rotated_squares,
    count_squares,
    format_forest,
    map_trees,
    read_input,
)


def squares_in(forest: str) -> int:
    """Run a map string through the same pipeline main() uses."""
    return count_squares(tree_cords=map_trees(forest=format_forest(forest)))


def test_read_input_returns_str():
    assert isinstance(read_input(), str)


def test_forest_formatting() -> None:
    assert len(format_forest(forest=read_input())) == 141


# --- map_trees: coordinates are (x, y) = (column, row) ---


def test_map_trees_returns_x_then_y() -> None:
    # tree in row 0, column 2 -> x=2, y=0
    assert map_trees(forest=format_forest("..#\n...")) == [(2, 0)]


def test_map_trees_finds_all_trees_in_reading_order() -> None:
    forest = format_forest("#.#\n...\n.#.")
    assert map_trees(forest=forest) == [(0, 0), (2, 0), (1, 2)]


def test_map_trees_with_no_trees_is_empty() -> None:
    assert map_trees(forest=format_forest("...\n...")) == []


# --- count_squares, using the example maps ---


ONE_SQUARE_MAPS = [
    pytest.param("#...#\n.....\n.....\n.....\n#...#", id="corners-of-whole-map"),
    pytest.param(".#..#\n.....\n.....\n.#..#\n.....", id="offset-side-3"),
    pytest.param(".....\n.....\n.##..\n.##..\n.....", id="tiny-side-1"),
    pytest.param("#.###\n.##.#\n##.##\n.#.#.\n.##.#", id="busy-map"),
]

TWO_SQUARE_MAPS = [
    pytest.param("#..#\n.##.\n.##.\n#..#", id="nested"),
    pytest.param("#...#\n.....\n..#.#\n.....\n#.#.#", id="shared-corner"),
    pytest.param(
        "#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#",
        id="overlapping-7x7",
    ),
    pytest.param(".##..\n.##.#\n.....\n#.##.\n..##.", id="two-small"),
]


@pytest.mark.parametrize("forest", ONE_SQUARE_MAPS)
def test_maps_with_one_square(forest: str) -> None:
    assert squares_in(forest) == 1


@pytest.mark.parametrize("forest", TWO_SQUARE_MAPS)
def test_maps_with_two_squares(forest: str) -> None:
    assert squares_in(forest) == 2


def test_grid_of_nine_trees_has_five_squares() -> None:
    # four small (side 2) and one large (side 4)
    assert squares_in("#.#.#\n.....\n#.#.#\n.....\n#.#.#") == 5


def test_full_5x5_forest_has_thirty_squares() -> None:
    # 16 of side 1 + 9 of side 2 + 4 of side 3 + 1 of side 4
    assert squares_in("#####\n#####\n#####\n#####\n#####") == 30


# --- count_squares called directly with coordinate lists ---


def test_four_corner_coords_make_one_square() -> None:
    assert count_squares(tree_cords=[(0, 0), (3, 0), (0, 3), (3, 3)]) == 1


def test_rectangle_is_not_a_square() -> None:
    # 3 wide, 2 tall
    assert count_squares(tree_cords=[(0, 0), (3, 0), (0, 2), (3, 2)]) == 0


def test_three_corners_are_not_a_square() -> None:
    assert count_squares(tree_cords=[(0, 0), (2, 0), (0, 2)]) == 0


def test_no_trees_means_no_squares() -> None:
    assert count_squares(tree_cords=[]) == 0


# --- Part two: count_rotated_squares, squares at any rotation ---


def rotated_squares_in(forest: str) -> int:
    return count_rotated_squares(tree_cords=map_trees(forest=format_forest(forest)))


PART_TWO_ONE_SQUARE_MAPS = [
    pytest.param("#...#\n.....\n.....\n.....\n#...#", id="axis-aligned"),
    pytest.param(".#...\n....#\n.....\n#....\n...#.", id="tilted-5x5"),
    pytest.param("..#..\n.....\n#...#\n.....\n..#..", id="diamond"),
    pytest.param(
        "....#..\n.......\n#......\n.......\n......#\n.......\n..#....",
        id="tilted-7x7",
    ),
]

PART_TWO_SIX_SQUARE_MAPS = [
    pytest.param(
        "#..#..#\n.......\n.......\n#..#..#\n.......\n.......\n#..#..#",
        id="spaced-grid",
    ),
    pytest.param(
        "..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..",
        id="tilted-grid",
    ),
]


@pytest.mark.parametrize("forest", PART_TWO_ONE_SQUARE_MAPS)
def test_part_two_maps_with_one_square(forest: str) -> None:
    assert rotated_squares_in(forest) == 1


@pytest.mark.parametrize("forest", PART_TWO_SIX_SQUARE_MAPS)
def test_part_two_maps_with_six_squares(forest: str) -> None:
    # four small, one medium, one large
    assert rotated_squares_in(forest) == 6


def test_part_two_busy_map_has_five_squares() -> None:
    # the same map has only 1 axis-aligned square in part one
    assert rotated_squares_in("#.###\n.##.#\n##.##\n.#.#.\n.##.#") == 5


def test_part_two_full_7x7_forest_has_196_squares() -> None:
    assert rotated_squares_in("#######\n" * 7) == 196


def test_diamond_coords_make_one_square() -> None:
    # 45° square: top, right, bottom, left
    assert count_rotated_squares(tree_cords=[(1, 0), (2, 1), (1, 2), (0, 1)]) == 1


def test_tilted_coords_make_one_square() -> None:
    # sides go 2 right / 1 down, so no side is horizontal or diagonal
    assert count_rotated_squares(tree_cords=[(1, 0), (3, 1), (2, 3), (0, 2)]) == 1


def test_rhombus_is_not_a_square() -> None:
    # all four sides are equal, but the corners aren't right angles
    assert count_rotated_squares(tree_cords=[(0, 0), (2, 1), (3, 3), (1, 2)]) == 0


def test_rotated_still_counts_axis_aligned_squares() -> None:
    assert count_rotated_squares(tree_cords=[(0, 0), (3, 0), (0, 3), (3, 3)]) == 1


def test_no_trees_means_no_rotated_squares() -> None:
    assert count_rotated_squares(tree_cords=[]) == 0
