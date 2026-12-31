"""The body of one inhabitant, handed to a brain from outside: what this body senses, and what it can do (portable/body.py's contract).

The town does everything else. Nothing here is named to the brain: it gets 97 plain numbers, two feelings and twelve anonymous acts.
  0-71   nine eye rays, from 100 degrees left to 100 degrees right: nearness, colour (3), and if it is a person: colour of what he carries (3), face turned to me
  72-83  the word that is spoken nearest in this step: its sound (8 numbers, the same for the same word), left ear, right ear, the speaker's voice (2)
  84-89  smell, left and right nostril, three kinds each: people have a scent, food smells
  90-96  something stopped me; somebody touches me; bread in my hand; raw food in my hand; how heavy my purse is; light; soft under me"""
from __future__ import annotations

import math
import zlib

import numpy as np

from cradle.ground import DIRS, H, W
from cradle.town import ACTIONS, DAY, YEAR, Town

RAYS = tuple(-100 + 25 * k for k in range(9))
FAR = 10
CARRY = {"bread": (0.95, 0.7, 0.2), "crop": (0.6, 0.85, 0.1)}
FOOD = np.array([0.9, 0.2, 0.6])
_codes: dict[str, np.ndarray] = {}


def code(word):
    v = _codes.get(word)
    if v is None:
        v = np.random.default_rng(zlib.crc32(word.encode())).normal(size=8)
        v = _codes[word] = v / np.sqrt((v ** 2).sum()) * 1.5
    return v


def _rays():
    out = []
    for fx, fy in DIRS:
        base, rays = math.atan2(fy, fx), []
        for a in RAYS:
            th, cells, seen = base + math.radians(a), [], set()
            for k in range(1, 4 * FAR + 1):
                d = k / 4
                x, y = round(math.cos(th) * d), round(math.sin(th) * d)
                if (x, y) != (0, 0) and (x, y) not in seen:
                    seen.add((x, y))
                    cells.append((x, y, math.hypot(x, y)))
            rays.append(cells)
        out.append(rays)
    return out


SIGHT = _rays()


class Newcomer:
    n_senses, n_needs, n_actions = 97, 2, len(ACTIONS)

    def __init__(self, until: float = 24.0, before: int = 3, name: str = "Bob", outside: bool = True, **town):
        self.until, self.before, self.name, self.outside, self.kw = until, before, name, outside, town
        self.town, self.odd = None, None

    def reset(self, seed: int):
        self.town = t = Town(seed, **self.kw)
        for _ in range(self.before * DAY + 9 * DAY // 24):                         # the town has a past before he comes
            t.step()
        mums = [p for p in t.living if p.sex == "F" and p.partner and t.age(p) < 38 and len(p.children) <= 2 and all(t.age(t.people[c]) > 1.5 for c in p.children)]
        self.me = me = t.bear(min(mums, key=lambda p: (t.age(p), p.id)), self.name)
        if self.outside:
            t.outside.add(me.id)
        g = t.g
        spots = [(c, k) for c, k in enumerate(g.kind) if k in ("cupboard", "shelf", "stall", "lunch", "table")]
        self.smelly = [[(c, k) for c, k in spots if abs(c % W - e % W) + abs(c // W - e // W) <= 6] for e in range(W * H)]
        self.voice = {}
        return self.obs()

    def step(self, a: int):
        self.town.step({self.me.id: int(a)})
        return self.obs()

    # --- the senses -------------------------------------------------------------------------------------------------
    def obs(self):
        from portable.body import Obs
        t, me = self.town, self.me
        s = np.zeros(97)
        self._eyes(s), self._ears(s), self._nose(s)
        s[90] = me.bumped
        s[91] = me.led_by is not None or any(q.c == me.c and q is not me for q in t.living)
        s[92], s[93] = me.load == "bread", me.load == "crop"
        s[94] = min(me.coins / 10, 1.0)
        s[95] = t.light()
        s[96] = t.g.kind[me.c] in ("bed", "sickbed")
        return Obs(s, np.array([me.hunger, me.tired]), t.age(me) >= self.until or me.gone is not None)

    def _eyes(self, s):
        t, me, g = self.town, self.me, self.town.g
        if me.rest and (me.out or t.light() < 0.3):
            return                                                                  # eyes closed
        light = t.light()
        far, dim = FAR if light > 0.3 else 4, 0.3 + 0.7 * light
        here = {}
        for q in t.living:
            here.setdefault(q.c, q) if q is not me else None
        balls = {b[0] for b in t.balls}
        x0, y0 = me.c % W, me.c // W
        self.seen = []
        for k, ray in enumerate(SIGHT[me.face]):
            hit = None
            for dx, dy, d in ray:
                x, y = x0 + dx, y0 + dy
                if d > far or not (0 <= x < W and 0 <= y < H):
                    break
                c = y * W + x
                q = here.get(c)
                if q is not None:
                    col = _clothes(q)
                    held = CARRY.get(q.load, (0, 0, 0)) if q.n else (0, 0, 0)
                    fx, fy = DIRS[q.face]
                    s[8 * k:8 * k + 8] = (1 - d / 11, *(v * dim for v in col), *(v * dim for v in held), 1.0 if -(fx * dx + fy * dy) > 0.7 * d else 0.0)
                    hit = (c, d, q.id)
                    break
                col = (1.0, 0.3, 0.6) if c in balls else CARRY["bread"] if t.shown.get(c, 0) > t.t else (0.6, 0.85, 0.1) if c in t.ripe and t.ripe[c] <= t.t else g.look[c]
                if col is not None:
                    s[8 * k:8 * k + 4] = (1 - d / 11, *(v * dim for v in col))
                    hit = (c, d, None)
                    break
            self.seen.append(hit)

    def _ears(self, s):
        t, me = self.town, self.me
        best = None
        for q in t.living:
            w = t.word(q) if q is not me else None                                  # his own mouth he knows from having used it
            if w is None:
                continue
            if self.odd and q.id == self.odd[0] and t.t < self.odd[2]:                                    # only in the frozen copies of the study: this voice falls silent, or speaks sounds he never heard
                if self.odd[1] == "silence":
                    continue
                w = "~" + w
            dx, dy = q.c % W - me.c % W, q.c // W - me.c // W
            d = math.hypot(dx, dy)
            if d > 8:
                continue
            loud = 1 / (1 + d / 2) * (1.0 if t.g.place[q.c] == t.g.place[me.c] else 0.4)
            if best is None or loud > best[0]:
                best = (loud, q, w, dx, dy, d)
        self.hears = best and (best[1].id, best[2], round(best[0], 2))
        if best is None:
            return
        loud, q, w, dx, dy, d = best
        fx, fy = DIRS[me.face]
        side = 0.0 if d == 0 else (-dx * fy + dy * fx) / d                            # +1 right, -1 left (the y axis points down)
        s[72:80] = code(w) * loud
        s[80], s[81] = loud * (1 - 0.5 * side), loud * (1 + 0.5 * side)
        s[82], s[83] = (0.9 if t.age(q) < 14 else 0.6 if q.sex == "F" else 0.3) + 0.1 * q.scent[0], q.scent[1]

    def _nose(self, s):
        t, me = self.town, self.me
        fx, fy = DIRS[me.face]
        x0, y0 = me.c % W, me.c // W
        tips = [(x0 + (fx + side * fy) / 2, y0 + (fy - side * fx) / 2) for side in (1, -1)]      # left, right
        src = []
        for q in t.living:
            if q is not me and abs(q.c % W - x0) <= 5 and abs(q.c // W - y0) <= 5 and t.g.place[q.c] == t.g.place[me.c]:
                src.append((q.c, 0.5 * np.array(q.scent)))
                if q.load == "bread" and q.n:
                    src.append((q.c, FOOD))
        for c, k in self.smelly[me.c]:
            hh = me.home
            if t.shown.get(c, 0) > t.t or k == "stall" and t.stock or k == "lunch" and t.lunch or k == "cupboard" and (c != hh.house["cupboard"] or hh.food) or k == "table" and c == hh.house["table"] and hh.plates or k == "shelf" and hh.food:
                src.append((c, FOOD))
        for i, (x, y) in enumerate(tips):
            v = np.zeros(3)
            for c, w in src:
                v += w / (1 + math.hypot(c % W - x, c // W - y)) ** 2
            s[84 + 3 * i:87 + 3 * i] = np.minimum(v, 3.0)


def _clothes(q):
    from cradle.town import CLOTHES
    base = CLOTHES.get(q.job)
    return q.clothes if base is None else tuple(0.75 * b + 0.25 * c for b, c in zip(base, q.clothes))
