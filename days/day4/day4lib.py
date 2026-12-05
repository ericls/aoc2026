def at(pat, index):
    try:
        return pat[index]
    except IndexError:
        return "?"


def all_match(pats):
    pat_length = len(pats[0])
    for i in range(pat_length):
        el_at_pos = {at(p, i) for p in pats}
        el_at_pos.discard("?")
        if len(el_at_pos) > 1:
            return False
    return True


def chop(pat, length):
    cur = 0
    while cur < len(pat):
        yield pat[cur : length + cur]
        cur += length


def find_shortest_repeating_pattern(pat):
    letters = set(pat)
    if len(letters) == 1:
        return pat[0]
    for length in range(1, len(pat)):
        if all_match(list(chop(pat, length))):
            return pat[:length]
    return pat
