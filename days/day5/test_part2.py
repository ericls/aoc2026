import pytest

from .day5lib import Button, get_all_reachable


@pytest.mark.parametrize(
    "buttons_input,expected", [["[9] [*9] [/2] [1->9] [oct] [bksp]", 35332647]]
)
def test_get_reachable(buttons_input, expected):
    buttons = Button.from_input(buttons_input)
    values = get_all_reachable(buttons)
    assert sum(values) == expected
