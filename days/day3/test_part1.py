from .day3lib import find_aasqs


def test_foo():
    assert (
        len(
            find_aasqs(
                """#...#
.....
.....
.....
#...#
""".splitlines(),
            )
        )
    ) == 1
    assert (
        len(
            set(
                find_aasqs(
                    """#####
#####
#####
#####
#####""".splitlines(),
                )
            )
        )
    ) == 30
    assert (
        len(
            set(
                find_aasqs(
                    """#.#.#
.....
#.#.#
.....
#.#.#""".splitlines(),
                )
            )
        )
    ) == 5

    assert (
        len(
            set(
                find_aasqs(
                    """#...#..
.......
..#...#
.......
#...#..
.......
..#...#
""".splitlines(),
                )
            )
        )
    ) == 2
