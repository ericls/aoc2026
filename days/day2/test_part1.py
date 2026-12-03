from .day2lib import get_distance_of_inst


def test_1():
    assert get_distance_of_inst("obbvb") == 16
    assert get_distance_of_inst("roygbv") == 11
