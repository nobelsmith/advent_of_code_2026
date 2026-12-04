from day_two.main import (
    build_rank_waypoints,
    rearrage_program,
    travel_distance,
)


def test_walkthrough_example_obbvb_travels_16():
    # Worked example from instructions.txt: o(1) + b(3) + b(6) + v(1) + b(5) = 16
    assert travel_distance("obbvb") == 16


def test_walkthrough_example_roygbv_travels_11():
    assert travel_distance("roygbv") == 11


def test_walkthrough_example_vbgyor_travels_30():
    assert travel_distance("vbgyor") == 30


def test_walkthrough_example_vvvvvv_travels_35():
    assert travel_distance("vvvvvv") == 35


def test_rearrange_rybryb_to_rrbbyy():
    assert rearrage_program("rybryb") == "rrbbyy"


def test_rearrange_vrvbvg_to_rvvvbg():
    assert rearrage_program("vrvbvg") == "rvvvbg"


def test_rearrange_rybryb_travels_32():
    new_program = rearrage_program("rybryb")
    assert travel_distance(new_program) == 32


def test_rearrange_vrvbvg_travels_33():
    new_program = rearrage_program("vrvbvg")
    assert travel_distance(new_program) == 33


def test_rearrange_groovyyoyo_travels_55():
    new_program = rearrage_program("groovyyoyo")
    assert travel_distance(new_program) == 55


def test_rearrange_roygbvroygbvroygbv_travels_103():
    new_program = rearrage_program("roygbvroygbvroygbv")
    assert travel_distance(new_program) == 103


def test_ranked_waypoints() -> None:
    assert build_rank_waypoints() == ["r", "v", "b", "g", "y", "o"]
