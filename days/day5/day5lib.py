class Button:
    def __call__(self, value: int): ...

    def legal(self, value):
        return True

    @staticmethod
    def from_str(s: str):
        s = s.removeprefix("[").removesuffix("]")
        if "/" in s:
            return DivButton(int(s[1:]))
        elif "->" in s:
            a, b = list(map(int, s.split("->", 1)))
            return ReplaceButton(a, b)
        elif "*" in s:
            return MulButton(int(s[1:]))
        elif "bksp" in s:
            return BkspButton()
        elif "oct" in s:
            return OctButton()
        return AppendButton(int(s))

    @staticmethod
    def from_input(s: str) -> list[Button]:
        return [Button.from_str(item) for item in s.split(" ")]


class AppendButton(Button):
    value: int

    def __init__(self, v):
        self.value = v

    def __call__(self, value: int):
        if value == 0:
            return self.value
        else:
            return int(str(value) + str(self.value))


class MulButton(Button):
    value: int

    def __init__(self, v):
        self.value = v

    def __call__(self, value: int):
        return value * self.value


class DivButton(Button):
    value: int

    def __init__(self, v):
        self.value = v

    def __call__(self, value: int):
        return value // self.value

    def legal(self, value):
        if value == 0:
            return False
        return super().legal(value)


class ReplaceButton(Button):
    a: int
    b: int

    def __init__(self, a, b):
        self.a = a
        self.b = b

    def __call__(self, value: int):
        return int(str(value).replace(str(self.a), str(self.b)))


class OctButton(Button):
    def __call__(self, value: int):
        return int(oct(value).removeprefix("0o"))


class BkspButton(Button):
    def __call__(self, value: int):
        s = str(value)
        if len(s) == 1:
            return 0
        return int(s[:-1])


def act(cur, button: Button):
    return button(cur)


def get_reachable(cur, buttons, rem_count):
    if rem_count == 0:
        return {cur}
    next_values = set()
    for button in buttons:
        new = act(cur, button)
        if new != cur and new not in next_values:
            next_values.add(new)

    # TOOD: python 3.15 https://peps.python.org/pep-0798/
    res = {*next_values}
    for v in next_values:
        res.update(get_reachable(v, buttons, rem_count - 1))
    return res


def act2(cur, button: Button):
    v = button(cur)
    if v > 9999:
        return cur
    return v


def get_all_reachable(buttons):
    seen = {0}
    queue = [0]
    while queue:
        cur = queue.pop(0)
        for button in buttons:
            new = act2(cur, button)
            if new != cur and new not in seen:
                seen.add(new)
                queue.append(new)
    return seen
