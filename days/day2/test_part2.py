from .day2lib import reorg


def test_1():
    assert reorg("rybryb") == 32
    assert reorg("vrvbvg") == 33
