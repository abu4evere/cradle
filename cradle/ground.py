"""The ground of the town: houses with walls and doors, a school, a clinic, a market, a workshop, an office, a farm field, a park.
A cell is one number, y * W + x. Everything that stands (walls, tables, counters, trees) is solid; people walk around it."""
from __future__ import annotations

import colorsys
from collections import deque

W, H = 64, 44
DIRS = ((0, -1), (1, 0), (0, 1), (-1, 0))                # north, east, south, west
GO = tuple(dy * W + dx for dx, dy in DIRS)

HOUSES = ([(8 * k, 0, "S") for k in range(8)] + [(8 * k, 38, "N") for k in range(8)]
          + [(0, 9, "S"), (0, 18, "S"), (0, 27, "S"), (57, 9, "S"), (57, 18, "S"), (57, 27, "S")])


def cell(x, y):
    return y * W + x


def xy(c):
    return c % W, c // W


class Ground:
    def __init__(self):
        n = W * H
        self.solid = [False] * n
        self.look = [None] * n               # colour of what stands on a cell
        self.kind = [""] * n                 # "wall", "table", "cupboard", "bed", "stall", "bench", "desk", "plant", "lunch", "shelf", "tree", "board", "sickbed"
        self.place = ["street"] * n          # which building or ground a cell belongs to
        self.homes: list[dict] = []
        self.spots: dict[str, list[int]] = {}
        self._fields: dict[int, bytearray | list] = {}
        for i, (x, y, d) in enumerate(HOUSES):
            self._house(i, x, y, d)
        self._school(), self._clinic(), self._market(), self._works(), self._farm(), self._park(), self._lodge()
        for x in range(W):                   # the edge of the town: hedges where no house stands
            for y in (0, H - 1):
                if not self.solid[cell(x, y)] and self.place[cell(x, y)] == "street":
                    self._put(x, y, "hedge", (0.1, 0.45, 0.15))
        for y in range(H):
            for x in (0, W - 1):
                if not self.solid[cell(x, y)] and self.place[cell(x, y)] == "street":
                    self._put(x, y, "hedge", (0.1, 0.45, 0.15))

    # --- building ---------------------------------------------------------------------------------------------------
    def _put(self, x, y, kind, colour, solid=True):
        c = cell(x, y)
        self.kind[c], self.look[c], self.solid[c] = kind, colour, solid
        return c

    def _walls(self, name, x0, y0, w, h, colour, doors):
        for y in range(y0, y0 + h):
            for x in range(x0, x0 + w):
                self.place[cell(x, y)] = name
                if x in (x0, x0 + w - 1) or y in (y0, y0 + h - 1):
                    if (x, y) not in doors:
                        self._put(x, y, "wall", colour)

    def _house(self, i, x0, y0, d):
        colour = tuple(round(v, 2) for v in colorsys.hsv_to_rgb((i * 0.381966) % 1.0, 0.45, 0.8))
        name = f"home{i}"
        door = (x0 + 3, y0 + 5) if d == "S" else (x0 + 3, y0)
        self._walls(name, x0, y0, 7, 6, colour, {door})
        far = (lambda k: y0 + 1 + k) if d == "S" else (lambda k: y0 + 4 - k)          # rows counted from the wall across from the door
        beds = [self._put(x0 + a, far(b), "bed", (0.85, 0.85, 0.95), False) for a, b in ((1, 0), (2, 0), (4, 0), (5, 0), (1, 2), (1, 3))]
        table = self._put(x0 + 3, far(2), "table", (0.55, 0.35, 0.15))
        cup = self._put(x0 + 5, far(2), "cupboard", (0.75, 0.6, 0.2))
        self.homes.append(dict(name=name, door=cell(*door), beds=beds, table=table, cupboard=cup, colour=colour,
                               inside=[cell(x0 + a, y0 + b) for a in range(1, 6) for b in range(1, 5) if not self.solid[cell(x0 + a, y0 + b)]],
                               by_table=[cell(x0 + 2, far(2)), cell(x0 + 4, far(2)), cell(x0 + 3, far(1)), cell(x0 + 3, far(3))], by_cup=cell(x0 + 5, far(3))))

    def _school(self):
        x0, y0 = 20, 8
        self._walls("school", x0, y0, 15, 10, (0.9, 0.5, 0.3), {(x0 + 7, y0 + 9), (x0 + 6, y0 + 9)})
        for x in range(x0 + 2, x0 + 8):
            self._put(x, y0 + 1, "board", (0.05, 0.2, 0.1))
        self.spots["teacher"] = [cell(x0 + 4, y0 + 2), cell(x0 + 11, y0 + 3), cell(x0 + 7, y0 + 3)]
        self.spots["seats"] = [cell(x0 + 2 + 1 * a, y0 + 4 + 2 * b) for b in range(2) for a in range(6)] + [cell(x0 + 2 + a, y0 + 5) for a in range(6)]
        self.spots["nursery"] = [cell(x0 + 10 + a, y0 + 2 + b) for b in range(4) for a in range(4)]
        self.spots["lunch"] = [self._put(x0 + 10 + a, y0 + 7, "lunch", (0.55, 0.35, 0.15)) for a in range(3)]
        self.spots["by_lunch"] = [cell(x0 + 9, y0 + 7), cell(x0 + 13, y0 + 7)] + [cell(x0 + 10 + a, y0 + 6) for a in range(3)] + [cell(x0 + 10 + a, y0 + 8) for a in range(3)]

    def _clinic(self):
        self._walls("clinic", 44, 8, 9, 7, (0.95, 0.95, 0.95), {(48, 14)})
        self.spots["doctor"] = [cell(48, 10)]
        self.spots["sickbeds"] = [self._put(x, 9, "sickbed", (0.8, 0.95, 0.95), False) for x in (45, 46, 50, 51)]
        self.spots["waiting"] = [cell(x, 12) for x in (46, 47, 49, 50)]

    def _market(self):
        self.spots["stalls"] = [self._put(x, 24, "stall", (0.95, 0.75, 0.2)) for x in range(25, 35)]
        self.spots["keepers"] = [cell(x, 25) for x in (27, 30, 33)]
        self.spots["customers"] = [cell(x, 23) for x in range(25, 35)]
        for y in range(21, 27):
            for x in range(22, 38):
                self.place[cell(x, y)] = "market"
        for x in (22, 37):
            for y in (21, 26):
                self._put(x, y, "post", (0.9, 0.2, 0.2))

    def _works(self):
        self._walls("workshop", 43, 18, 11, 8, (0.5, 0.35, 0.3), {(43, 21), (43, 22)})
        self.spots["benches"] = [self._put(x, y, "bench", (0.45, 0.3, 0.2)) for y in (20, 23) for x in (46, 48, 50, 52)]
        self.spots["at_bench"] = [c + W for c in self.spots["benches"]]
        self._walls("office", 43, 28, 11, 8, (0.55, 0.6, 0.7), {(43, 31), (43, 32)})
        self.spots["desks"] = [self._put(x, y, "desk", (0.7, 0.7, 0.75)) for y in (30, 33) for x in (46, 48, 50, 52)]
        self.spots["at_desk"] = [c + W for c in self.spots["desks"]]

    def _farm(self):
        self.spots["plants"] = []
        for y in range(19, 36):
            for x in range(9, 19):
                c = cell(x, y)
                self.place[c] = "farm"
                if x % 5 != 3:
                    self.kind[c] = "plant"
                    self.spots["plants"].append(c)

    def _park(self):
        for y in range(29, 37):
            for x in range(22, 41):
                self.place[cell(x, y)] = "park"
        for x, y in ((23, 30), (26, 34), (30, 30), (35, 35), (39, 30), (24, 36), (33, 32), (40, 34)):
            self._put(x, y, "tree", (0.15, 0.55, 0.2))
        for x, y in ((36, 31), (37, 31), (36, 32), (37, 32)):
            self._put(x, y, "pond", (0.2, 0.45, 0.9))
        self.spots["park"] = [cell(x, y) for y in range(30, 36) for x in range(23, 40) if not self.solid[cell(x, y)]]

    def _lodge(self):
        """The young people's house: whoever turns 18 moves here, with a shelf of his own."""
        self._walls("lodge", 8, 8, 10, 8, (0.35, 0.6, 0.6), {(12, 15), (13, 15)})
        beds = [self._put(x, y, "bed", (0.85, 0.85, 0.95), False) for y in (9, 11) for x in (9, 10, 11, 14, 15, 16)]
        shelf = [self._put(x, 13, "shelf", (0.75, 0.6, 0.2)) for x in (9, 16)]
        self.lodge = dict(name="lodge", door=cell(12, 15), beds=beds, table=shelf[0], cupboard=shelf[1], colour=(0.35, 0.6, 0.6),
                          inside=[cell(x, y) for y in range(9, 15) for x in range(9, 17) if not self.solid[cell(x, y)]],
                          by_table=[cell(10, 13), cell(9, 12), cell(9, 14), cell(15, 13)], by_cup=cell(16, 14))

    # --- finding the way ---------------------------------------------------------------------------------------------
    def field(self, goal: int):
        """For every cell the direction of the next step towards `goal` (0-3), 4 at the goal, 5 where there is no way."""
        f = self._fields.get(goal)
        if f is None:
            f, q, solid = bytearray([5]) * (W * H), deque([goal]), self.solid
            f[goal] = 4
            while q:
                c = q.popleft()
                x = c % W
                for d in (0, 1, 2, 3):
                    if d == 1 and x == W - 1 or d == 3 and x == 0:
                        continue
                    e = c + GO[d]
                    if 0 <= e < W * H and f[e] == 5 and not solid[e]:
                        f[e] = (d + 2) % 4           # from e one goes back the way we came
                        q.append(e)
            self._fields[goal] = f
        return f


def draw(g: Ground) -> str:
    sign = {"wall": "#", "table": "T", "cupboard": "C", "bed": "b", "stall": "$", "bench": "w", "desk": "d", "plant": ",", "lunch": "L", "shelf": "C",
            "tree": "Y", "board": "=", "sickbed": "+", "pond": "~", "post": "|", "hedge": "%"}
    return "\n".join("".join(sign.get(g.kind[cell(x, y)], " " if g.place[cell(x, y)] != "street" else ".") for x in range(W)) for y in range(H))


if __name__ == "__main__":
    g = Ground()
    print(draw(g))
    f = g.field(g.spots["customers"][0])
    goals = [h["by_cup"] for h in g.homes] + [c for h in g.homes for c in h["beds"] + h["by_table"] + h["inside"]] + g.spots["teacher"] + g.spots["seats"] + g.spots["nursery"]
    goals += g.spots["by_lunch"] + g.spots["doctor"] + g.spots["sickbeds"] + g.spots["waiting"] + g.spots["keepers"] + g.spots["at_bench"] + g.spots["at_desk"] + g.spots["plants"]
    goals += g.spots["park"] + g.lodge["beds"] + g.lodge["by_table"] + [g.lodge["by_cup"]]
    print("cells with no way to the market:", [(xy(c), g.kind[c], g.place[c]) for c in goals if f[c] == 5 or g.solid[c]])
