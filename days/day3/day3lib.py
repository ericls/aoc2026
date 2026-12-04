from collections import OrderedDict
from collections.abc import Iterable
from itertools import permutations

from lib.path import Pt


def build_row_col_map(graph_lines):

    by_row = OrderedDict()
    by_col = OrderedDict()
    all_pts = set()

    for row, line in enumerate(graph_lines):
        for col, cell in enumerate(line):
            if cell == "#":
                cur = Pt(x=col, y=row)
                all_pts.add(cur)
                by_row.setdefault(row, []).append(cur)
                by_col.setdefault(col, []).append(cur)

    return by_row, by_col, all_pts


def find_aasq_by_top_row(by_row, by_col, all_pts, pt1: Pt, pt2: Pt):
    col1, col2 = pt1.x, pt2.x
    size = col2 - col1
    c, d = Pt(x=pt1.x, y=pt1.y + size), Pt(x=pt2.x, y=pt2.y + size)
    if c in all_pts and d in all_pts:
        return [(pt1, pt2, c, d)]
    return []


def find_aasqs(graph_lines):
    by_row, by_col, all_pts = build_row_col_map(graph_lines)
    row_numbers = list(by_row.keys())
    res = []
    for row_i in row_numbers:
        row_pts = by_row[row_i]
        if len(row_pts) < 2:
            continue
        i = 0
        for i in range(len(row_pts) - 1):
            for j in range(i + 1, len(row_pts)):
                pt1, pt2 = row_pts[i], row_pts[j]
                res.extend(find_aasq_by_top_row(by_row, by_col, all_pts, pt1, pt2))
    return res


def find_sq_by_top_row(all_pts, pt1: Pt, pt2: Pt):
    diff = pt2 - pt1
    diff_p = Pt(diff.y, -diff.x)
    c = pt2 + diff_p
    if c not in all_pts:
        return []
    diff_r = -diff
    d = c + diff_r
    if d not in all_pts:
        return []
    return [(pt1, pt2, c, d)]


def find_sqs(graph_lines):
    _, _, pts = build_row_col_map(graph_lines)
    pairs = permutations(pts, 2)
    res = []
    for pt1, pt2 in pairs:
        if pt2.x < pt1.x:
            continue
        if pt2.y >= pt1.y:
            continue
        res.extend(find_sq_by_top_row(pts, pt1, pt2))
    return res


def print_sq(graph_lines, sq: Iterable[Pt]):
    sq = set(sq)
    joined = ""
    for row, line in enumerate(graph_lines):
        for col, cell in enumerate(line):
            if Pt(col, row) in sq:
                joined += "\033[1;91m#\033[0m"
            else:
                joined += cell
        joined += "\n"
    print(joined)
