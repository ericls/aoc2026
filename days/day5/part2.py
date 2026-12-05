from lib.input import get_input

from .day5lib import Button, get_all_reachable

buttons = Button.from_input(get_input())
values = get_all_reachable(buttons)
print(sum(values))
