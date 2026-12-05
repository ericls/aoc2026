import pytest

from .day5lib import Button, get_reachable


@pytest.mark.parametrize(
    "buttons_input,expected", [["[9] [*9] [/2] [1->9] [oct] [bksp]", 4268]]
)
def test_get_reachable(buttons_input, expected):
    buttons = Button.from_input(buttons_input)
    values = get_reachable(0, buttons, 3)
    assert sum(values) == expected
