from collections import Counter
from functools import reduce
from operator import mul

from lib.input import get_input_lines

print(
    reduce(
        mul,
        [
            int(item[0])
            for item in Counter(get_input_lines()).most_common(
                len(get_input_lines())
            )[-3:]
        ],
    )
)
