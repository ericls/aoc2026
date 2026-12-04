from .day3lib import find_sqs


def test_find_sqs():
    assert (
        len(
            set(
                find_sqs(
                    """....#..
.......
#......
.......
......#
.......
..#....""".splitlines()
                )
            )
        )
    ) == 1

    assert (
        len(
            set(
                find_sqs(
                    """#.###
.##.#
##.##
.#.#.
.##.#
""".splitlines()
                )
            )
        )
    ) == 5

    assert (
        len(
            set(
                find_sqs(
                    """#######
#######
#######
#######
#######
#######
#######""".splitlines()
                )
            )
        )
    ) == 196
