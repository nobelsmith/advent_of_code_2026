from day_three.main import read_input


def test_read_input_returns_str():
    assert isinstance(read_input(), str)
