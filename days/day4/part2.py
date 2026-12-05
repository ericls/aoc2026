from lib.input import get_input_lines

from .day4lib import find_shortest_repeating_pattern

lines = get_input_lines()

print(len(find_shortest_repeating_pattern("".join(get_input_lines()))))
