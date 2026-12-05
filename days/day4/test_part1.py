from .day4lib import all_match, chop, find_shortest_repeating_pattern


def test_chop():
    assert list(chop("abcab", 3)) == ["abc", "ab"]
    assert list(chop("abcab", 1)) == ["a", "b", "c", "a", "b"]
    assert list(chop("abcabc", 3)) == ["abc", "abc"]
    assert list(chop("aba", 3)) == ["aba"]
    assert list(chop("o??v???y", 1)) == ["o", "?", "?", "v", "?", "?", "?", "y"]
    assert list(chop("o??v???y", 5)) == ["o??v?", "??y"]


def test_all_match():
    assert all_match(["o", "?", "?", "v", "?", "?", "?", "y"]) == False
    assert all_match(["o??v?", "??y"]) == True


def test_find_shortest_repeating_pattern():
    assert len(find_shortest_repeating_pattern("rgbrgbrgbr")) == 3
    assert len(find_shortest_repeating_pattern("?rv")) == 2
    assert len(find_shortest_repeating_pattern("o??v???y")) == 5
    assert len(find_shortest_repeating_pattern("??bg?v??")) == 4
    assert len(find_shortest_repeating_pattern("??b?????")) == 1
    assert len(find_shortest_repeating_pattern("???????")) == 1
