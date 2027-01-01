"""The town: the old city (world.py: families, jobs, school, births, illness, old age, the Director's events) on a real ground, walked step by step.

One law of the body for everybody (`Town.act`, `Town.body`): steps, hands, eating, resting, hunger, tiredness. What a person DOES comes from a script
(`Town.script`), except for the ids in `outside`: their actions are handed in from elsewhere. That is the only place where the town makes a difference,
and it says nothing about who that is or why. How people treat a child depends on its age, its family, where it is, how hungry it looks and what it says.

A step is 2 minutes, a day 720 steps, a week 7 days, a year 10 days."""
from __future__ import annotations

import random

from cradle import speech
from cradle.ground import DIRS, GO, W, Ground
from cradle.words import name as new_name

DAY, HOUR, YEAR_DAYS = 720, 30, 10
YEAR = DAY * YEAR_DAYS
SOUNDS = ("mama", "papa", "food", "hello", "no", "play")
ACTIONS = ("step", "left", "right", "hand", "eat", "rest") + SOUNDS
HOLD, MOMENT, PATIENCE = 3, 10, 12          # steps a bread is held before the bite (seen); to come by oneself, to try by oneself (lessons)
BREAD, CROP = 0.35, 0.12                  # how much hunger one piece takes away
HUNGRY, TIRED = 0.0014, 0.0012            # a step awake
JOBS = ("farm", "market", "school", "clinic", "workshop", "office")
CLOTHES = {"clinic": (1.0, 1.0, 1.0), "school": (0.2, 0.3, 0.9), "market": (0.9, 0.15, 0.15), "farm": (0.2, 0.6, 0.15), "workshop": (0.5, 0.3, 0.1), "office": (0.4, 0.4, 0.45)}
TEMPERS = tuple(speech.TALK)


class Household:
    def __init__(self, i, house):
        self.id, self.house, self.members, self.food, self.plates = i, house, [], 0, 0
        self.inside = frozenset(house["inside"])
        self.meal = -1                    # the last meal that was called


class Person:
    __slots__ = ("id", "name", "sex", "born", "home", "role", "job", "mother", "father", "partner", "children", "c", "face", "load", "n", "hunger", "tired", "sick",
                 "coins", "what", "goal", "until", "led_by", "leading", "errand", "saying", "said", "to", "reply", "friends", "known", "news", "greeted", "temper", "scent",
                 "clothes", "rest", "bumped", "out", "collapsed", "box", "k", "count", "gone", "last_meal", "bite")

    def __init__(self, i, name, sex, born, home):
        self.id, self.name, self.sex, self.born, self.home = i, name, sex, born, home
        self.role, self.job, self.mother, self.father, self.partner, self.children = "child", None, None, None, None, []
        self.c, self.face, self.load, self.n = home.house["beds"][0], 2, None, 0
        self.hunger, self.tired, self.sick, self.coins = 0.2, 0.3, 0.0, 0
        self.what, self.goal, self.until, self.led_by, self.leading, self.errand = "sleep", -1, 0, None, None, None
        self.saying, self.said, self.to, self.reply = None, 0, None, None
        self.friends, self.known, self.news, self.greeted = {}, {}, set(), set()
        self.rest, self.bumped, self.out, self.collapsed, self.box, self.k = True, False, False, False, False, 0
        self.count, self.gone, self.last_meal, self.bite = {}, None, -1, 0


class Town:
    def __init__(self, seed: int = 1, families: int = 12, director: bool = True, table: str = "unseen", lessons=False):
        """table: how the scripted people eat. "unseen": the bread goes from the cupboard straight into them (C3, the first look). "seen": everybody takes it into the
        hand, holds it and bites. "ghost": eaten unseen, but the same bread shows on the table (or the cupboard) for as long and is gone, in nobody's hand.
        lessons: parents teach their children, all children alike (family table, bed, names of things): see `lesson`. "placed": the same leading,
        turning and waiting, but the parent names nothing, shows nothing and says no good: only the chances."""
        self.table, self.lessons, self.shown = table, lessons, {}
        self.rng = random.Random(seed)
        self.g, self.t, self.next = Ground(), 0, 1
        self.people: dict[int, Person] = {}
        self.living: list[Person] = []
        self.homes: list[Household] = []
        self.outside: set[int] = set()
        self.stock, self.lunch = 500, 0
        self.ripe = {c: 0 for c in self.g.spots["plants"]}         # plant -> the step from which it is ripe
        self.balls = [[self.g.spots["park"][k * 23 % len(self.g.spots["park"])], 0, 0] for k in range(3)] + [[self.g.spots["nursery"][5], 0, 0]]
        self.stories: list[str] = []
        self.said: list[tuple] = []                                 # (step, who, to whom, words): everything said today
        self.chronicle: list[tuple] = []
        self.festival = self.storm = False
        self.director, self.quiet = director, 0
        self.at: dict[int, list[Person]] = {}
        self._found(families)
        self._jobs()
        self._clock()

    # --- people -------------------------------------------------------------------------------------------------------
    def age(self, p):
        return (self.t - p.born) / YEAR

    def pick(self, s):
        return self.rng.choice(s)

    def night(self):
        return self.h < 6.5 or self.h >= 20

    def parent_job(self, p):
        q = self.people.get(p.father) or self.people.get(p.mother)
        return q.job if q else p.job

    def _clock(self):
        self.h, self.day = (self.t % DAY) / HOUR, self.t // DAY
        self.dow = self.day % 7

    def light(self):
        h = self.h
        d = 1.0 if 7 <= h < 19 else 0.15 if h < 5.5 or h >= 20.5 else 0.15 + 0.85 * ((h - 5.5) / 1.5 if h < 12 else (20.5 - h) / 1.5)
        return d * (0.5 if self.storm else 1.0)

    def _person(self, sex, born, home, name=None):
        r = self.rng
        p = Person(self.next, name or self._name(), sex, born, home)
        self.next += 1
        p.temper, p.scent = r.choice(TEMPERS), tuple(round(r.random(), 3) for _ in range(3))
        p.clothes = tuple(round(r.random(), 2) for _ in range(3))
        self.people[p.id] = p
        self.living.append(p)
        home.members.append(p.id)
        p.c = home.house["beds"][min(len(home.members) - 1, len(home.house["beds"]) - 1)]
        return p

    def _name(self):
        used = {p.name for p in self.living}
        while True:
            n = new_name(self.rng)
            if n not in used and n.lower() not in SOUNDS and n != "Bob":
                return n

    def _household(self, house=None):
        if house is None:
            taken = {h.house["name"] for h in self.homes if h.members}
            free = [x for x in self.g.homes if x["name"] not in taken]
            house = self.rng.choice(free) if free else self.g.lodge
        hh = Household(len(self.homes), house)
        self.homes.append(hh)
        return hh

    def _found(self, families):
        r = self.rng
        for f in range(families + 3):
            old = f >= families
            hh = self._household()
            a = self._person("F", -int((r.uniform(63, 72) if old else r.uniform(24, 42)) * YEAR), hh)
            b = self._person("M", a.born - int(r.uniform(-3, 5) * YEAR), hh)
            a.partner, b.partner = b.id, a.id
            for _ in range(0 if old else r.randint(0, 3)):
                c = self._person(r.choice("FM"), max(a.born + 19 * YEAR, -int(r.uniform(0.5, 16) * YEAR)), hh)
                self._parents(c, a, b)
            for q in (a, b):
                q.coins = 40
            hh.food = 20
        for _ in range(4):
            hh = self._household(self.g.lodge)
            q = self._person(r.choice("FM"), -int(r.uniform(18, 24) * YEAR), hh)
            q.coins, hh.food = 20, 6
        for q in self.living:
            q.role = self._role(q)

    def _parents(self, c, a, b):
        c.mother, c.father = a.id, b.id
        a.children.append(c.id)
        b.children.append(c.id)

    def _role(self, p):
        a = self.age(p)
        return "child" if a < 6 else "student" if a < 18 else "retired" if a >= 65 else {"clinic": "doctor", "school": "teacher", "market": "shopkeeper"}.get(p.job, "worker")

    def bear(self, mother, name=None):
        """A child is born. The same for every child."""
        a, b = mother, self.people[mother.partner]
        c = self._person(self.rng.choice("FM"), self.t, a.home, name)
        self._parents(c, a, b)
        c.c = c.home.house["beds"][2]
        self.story(f"{a.name} has a new baby and the name is {c.name}", (a, b))
        return c

    def _jobs(self):
        """Every job that the town cannot do without is filled first."""
        grown = [p for p in self.living if 18 <= self.age(p) < 65]
        need = {"clinic": 1, "school": 3, "market": 3, "farm": max(6, round(0.16 * len(self.living)))}
        for p in self.living:
            if self.age(p) >= 65:
                p.job = None
        for j, n in need.items():
            have = [p for p in grown if p.job == j and not self.carer(p)]
            pool = sorted((p for p in grown if (p.job not in need or p.job is None) and not self.carer(p)), key=lambda p: (p.job is not None, p.id))
            while len(have) < n and pool:
                q = pool.pop(0)
                q.job = j
                have.append(q)
        for p in grown:
            if p.job is None:
                p.job = self.rng.choice(("workshop", "office"))
        for p in self.living:
            p.role = self._role(p)

    # --- what everybody can do: the law of the body ----------------------------------------------------------------------
    def act(self, p, a):
        """One of the twelve things a body can do."""
        p.rest = p.bumped = False
        if p.collapsed or p.out:
            p.rest = True
        elif a == 0:
            self.stride(p, p.face)
        elif a == 1:
            p.face = (p.face + 3) % 4
        elif a == 2:
            p.face = (p.face + 1) % 4
        elif a == 3:
            self.hand(p)
        elif a == 4:
            self.eat(p)
        elif a == 5:
            p.rest = True
        else:
            self.say(p, [SOUNDS[a - 6]], None)
            self.heard(p, SOUNDS[a - 6])

    def stride(self, p, d):
        if p.led_by is not None:
            return False
        a = self.age(p)
        if a < 3 and (self.t + p.id) % (3 if a < 1 else 2):
            return False                                                    # a baby crawls
        e = p.c + GO[d]
        x = p.c % W
        if not 0 <= e < len(self.g.solid) or (d == 1 and x == W - 1) or (d == 3 and x == 0) or self.g.solid[e]:
            p.bumped = True
            return False
        p.c = e
        return True

    def cap(self, p):
        a = self.age(p)
        return 20 if a >= 16 else 5 if a >= 12 else 1

    def tally(self, p, key, n=1):
        p.count[key] = p.count.get(key, 0) + n

    def eat(self, p):
        if p.n < 1:
            return False
        p.hunger = max(0.0, p.hunger - (BREAD if p.load == "bread" else CROP))
        p.n -= 1
        self.tally(p, "ate_" + p.load)
        if p.n == 0:
            p.load = None
        return True

    def take(self, p, kind, n=1):
        if p.n and p.load != kind:
            return 0
        n = min(n, self.cap(p) - p.n)
        if n > 0:
            p.load, p.n = kind, p.n + n
        return max(n, 0)

    def keeper(self):
        """A shopkeeper stands behind the counter."""
        return next((q for c in self.g.spots["keepers"] for q in self.at.get(c, ()) if q.job == "market"), None)

    def hand(self, p):
        """The hand does what the thing right ahead lets a hand do."""
        e, g = p.c + GO[p.face], self.g
        if not 0 <= e < len(g.kind):
            return None
        a, kind, home = self.age(p), g.kind[e], p.home
        for b in self.balls:
            if b[0] == e or b[0] == p.c:
                b[1], b[2] = p.face, self.rng.randint(2, 6)
                self.tally(p, "kicked")
                return "ball"
        if kind == "table" and e == home.house["table"] and home.house is not g.lodge:
            if home.plates and not p.n and self.take(p, "bread"):
                home.plates -= 1
                self.tally(p, "plate")
                return "plate"
        elif kind == "lunch":
            if self.lunch and not p.n and 3 <= a < 18 and self.take(p, "bread"):
                self.lunch -= 1
                self.tally(p, "lunch")
                return "lunch"
        elif kind in ("cupboard", "shelf") and (kind == "shelf") == (home.house is g.lodge) and (kind == "shelf" or e == home.house["cupboard"]):
            if a >= 10:                                                         # it hangs high
                if p.load == "bread" and p.n > 1:
                    home.food += p.n
                    p.load, p.n = None, 0
                    return "stored"
                if home.food and self.take(p, "bread"):
                    home.food -= 1
                    self.tally(p, "cupboard")
                    return "cupboard"
        elif kind == "stall":
            k = self.keeper()
            if k is not None:
                if p.load == "crop":
                    return self.sell(p)
                if p.coins and self.stock:
                    return self.buy(p, 1)
                if not k.saying:
                    self.say(k, speech.fill(self.pick(speech.PAY), self, k, p), p.id)
        elif kind in ("bench", "desk"):
            if a >= 14:
                return self.labour(p)
        c = e if e in self.ripe and self.ripe[e] <= self.t else p.c
        if c in self.ripe and self.ripe[c] <= self.t:
            return self.harvest(p, c)
        q = next((q for q in self.at.get(e, ()) if q.id != p.id), None)
        if q is not None and p.n and self.take(q, p.load):
            p.n -= 1
            if not p.n:
                p.load = None
            self.tally(p, "gave")
            q.friends[p.id] = q.friends.get(p.id, 0) + 5
            if q.id not in self.outside and not q.saying:
                self.say(q, speech.fill(self.pick(speech.THANKS), self, q, p), p.id)
            return "gave"
        return None

    def harvest(self, p, c):
        if self.take(p, "crop", 4):
            self.ripe[c] = self.t + self.rng.randint(400, 800)
            self.tally(p, "picked")
            return "picked"
        return None

    def sell(self, p):
        self.stock += p.n
        p.k += p.n                                                      # one coin for three pieces; what is left over counts next time
        self.earn(p, p.k // 3)
        p.k %= 3
        p.load, p.n = None, 0
        return "sold"

    def earn(self, p, n):
        p.coins += n
        self.tally(p, "earned", n)

    def buy(self, p, n):
        n = min(n, p.coins, self.stock)
        n = self.take(p, "bread", n)
        p.coins -= n
        self.stock -= n
        self.tally(p, "bought", n)
        return "bought" if n else None

    def labour(self, p):
        p.k += 1
        if p.k >= 12:
            p.k = 0
            self.earn(p, 1)
            return "earned"
        return "worked"

    def body(self, p):
        """Hunger and tiredness, the same for all."""
        ill = 1.5 if p.sick > 0.2 else 1.0
        if p.rest:
            p.hunger += 0.5 * HUNGRY * ill
            bed = self.g.kind[p.c] in ("bed", "sickbed")
            p.tired = max(0.0, p.tired - (0.0014 if bed else 0.0007) * (1.5 if self.dark else 1.0) / ill)
            if p.out and p.tired < 0.5:
                p.out = False
        else:
            p.hunger += HUNGRY * ill
            p.tired += TIRED * ill
            if p.tired >= 1.0:
                p.tired, p.out = 1.0, True                                      # falls asleep where he stands
        if p.hunger >= 1.0:
            p.hunger = 1.0
            if not p.collapsed:
                p.collapsed = True
                self.tally(p, "collapsed")
                self.chronicle.append((self.t, "world", "collapse", f"{p.name} ({self.age(p):.1f}) collapses from hunger"))
        if p.sick > 0:
            if p.hunger > 0.6 and self.doctor_in and self.g.place[p.c] == "clinic":
                p.hunger -= BREAD                                                       # the doctor gives soup
                self.tally(p, "soup")
            p.sick = max(0.0, p.sick - (0.008 if self.g.place[p.c] == "clinic" and self.doctor_in else 0.0004))

    # --- one step of the town ----------------------------------------------------------------------------------------------
    def step(self, acts=None):
        self._clock()
        self.dark = self.light() < 0.3
        at = {}
        for p in self.living:
            at.setdefault(p.c, []).append(p)
        self.at = at
        self.doctor_in = any(q.job == "clinic" for c in self.g.spots["doctor"] for q in at.get(c, ()))
        if self.t % DAY == 0:
            self._daily()
        self._school()
        for hh in self.homes:
            if (hh.id + self.t) % 5 == 0 and hh.members:
                self.family(hh)
        for p in list(self.living):
            if p.id in self.outside:
                self.act(p, acts[p.id])
            else:
                self.script(p)
            self.body(p)
        for b in self.balls:
            if b[2]:
                e = b[0] + GO[b[1]]
                if 0 <= e < len(self.g.solid) and not self.g.solid[e] and self.g.kind[e] != "bed":
                    b[0], b[2] = e, b[2] - 1
                else:
                    b[2] = 0
        self._voices()
        self.t += 1

    # --- voices ----------------------------------------------------------------------------------------------------------
    def say(self, p, words, to, answer=None):
        if words:
            p.saying, p.said, p.to = words, -1, to                          # the first word sounds at the end of this step
            self.said.append((self.t, p.id, to, " ".join(words)))
            if to is not None:
                q = self.people[to]
                q.friends[p.id] = q.friends.get(p.id, 0) + 1
                p.friends[q.id] = p.friends.get(q.id, 0) + 1
                if self.age(q) < 18:
                    for w in words:
                        q.known[w] = q.known.get(w, 0) + 1
                if answer and q.id not in self.outside:
                    q.reply = (self.t + len(words) + 1, p.id, answer)

    def word(self, p):
        """The word p is speaking in this step, or None."""
        return p.saying[p.said] if p.saying and p.said >= 0 else None

    def _voices(self):
        r = self.rng.random
        busy = {p.id for p in self.living if p.saying}
        for p in self.living:
            if p.id in busy:
                p.said += 1
                if p.said >= len(p.saying):
                    p.saying = None
        for p in self.living:
            if p.id in busy or p.saying:
                continue
            if p.id in self.outside or p.rest or p.collapsed:
                continue
            if p.reply:
                if self.t >= p.reply[0]:
                    q = self.people.get(p.reply[1])
                    if q is not None and q.gone is None:
                        self.say(p, speech.answer(self, p, q, p.reply[2]), q.id)
                        p.said = 0
                    p.reply = None
                continue
            if r() < (0.12 if p.what == "teach" else 0.03 if p.what in ("home", "free", "eat") else 0.015):
                near = [q for q in self.living if q is not p and abs(q.c // W - p.c // W) <= 3 and abs(q.c % W - p.c % W) <= 3
                        and self.g.place[q.c] == self.g.place[p.c] and not q.collapsed and not (q.rest and q.what == "sleep")]
                if near:
                    q = self.rng.choice(near)
                    self.say(p, speech.line(self, p, q), q.id, "talk" if r() < 0.5 else None)
                    p.said = 0

    def before(self, q):
        """The thing a child holds or looks straight at, near by: what a parent can see and name. None if there is nothing to name."""
        if q.load == "bread" and q.n:
            return "food"
        c = q.c
        for _ in range(3):
            if q.face in (1, 3) and not 0 < c % W < W - 1:
                return None
            c += GO[q.face]
            if not 0 <= c < len(self.g.kind):
                return None
            if any(b[0] == c for b in self.balls):
                return "ball"
            if self.g.kind[c] in ("table", "bed", "cupboard"):
                return self.g.kind[c]
            if self.g.solid[c]:
                return None
        return None

    def near(self, p, d):
        x, y = p.c % W, p.c // W
        out = [(abs(q.c % W - x) + abs(q.c // W - y), q.id, q) for q in self.living if q is not p]
        return [(k, q) for k, _, q in sorted(o for o in out if o[0] <= d)]

    def heard(self, p, sound):
        """How people answer a sound from anybody's mouth: as people do."""
        a = self.age(p)
        around = [(k, q) for k, q in self.near(p, 10) if q.id not in self.outside and not q.collapsed]
        tell = lambda q, s: None if q.saying else self.say(q, speech.fill(self.pick(s), self, q, p), p.id)      # noqa: E731
        free = lambda q: q.errand is None and (q.what not in ("sleep", "work", "teach") or q.what == "sleep" and a < 6) and not (self.lessons and sound == "play" and self.night())      # noqa: E731
        if sound in ("mama", "papa"):
            q = next((q for _, q in around if q.id == (p.mother if sound == "mama" else p.father)), None)
            if q and free(q) and a < 12:
                q.errand = ("come", p.id, self.t + 40)
                tell(q, speech.YES)
        elif sound == "food":
            for k, q in around:
                own = q.id in (p.mother, p.father)
                if own and free(q) and q.home is p.home:
                    if p.hunger < 0.2:
                        tell(q, speech.NOFOOD)
                    elif not p.home.food:
                        tell(q, speech.NOTHING)
                    elif a < 18 and p.c in p.home.inside:
                        q.errand = ("give", p.id, self.t + 40)
                    break
                if not own and k <= 4 and p.hunger > 0.6 and q.load == "bread" and q.n and self.age(q) >= 12:
                    q.errand = ("hand", p.id, self.t + 20)
                    break
        elif sound == "hello":
            if around and around[0][0] <= 4 and self.awake(around[0][1]):
                self.say(around[0][1], speech.answer(self, around[0][1], p, "hello"), p.id)
        elif sound == "play":
            q = next((q for k, q in around if k <= 6 and free(q) and self.awake(q) and (3 <= self.age(q) < 14 or q.id in (p.mother, p.father))), None)
            if q and a < 14:
                q.errand = ("play", p.id, self.t + 40)
                tell(q, speech.PLAYYES)
        elif sound == "no" and p.led_by is not None:
            q = self.people[p.led_by]
            self.let_go(q)
            q.until = self.t + 8
            tell(q, speech.WHYNOT)

    def awake(self, p):
        return not (p.rest or p.out or p.collapsed)

    # --- the scripts --------------------------------------------------------------------------------------------------------
    def walk(self, p, goal):
        """One step towards a cell. True when there."""
        if p.c == goal:
            return True
        d = self.g.field(goal)[p.c]
        if d >= 4:
            return True
        p.face = d
        self.stride(p, d)
        return p.c == goal

    def script(self, p):
        p.rest = p.bumped = False
        if p.collapsed or p.out:
            p.rest = True
            return
        if p.errand:
            self.errand(p)
            return
        if p.led_by is not None:
            return
        if p.load == "bread" and (p.n == 1 and p.hunger > 0.15 or p.n and p.hunger > 0.5):
            self.chew(p)
            return
        if p.load == "bread" and p.n > 1 and self.age(p) >= 18:                       # shopping that was broken off (fell asleep, called away): home with it
            p.errand = ("shop", None, self.t + 150, True)
            return
        if self.t >= p.until:
            self.decide(p)
        if p.goal >= 0 and p.c != p.goal:
            self.walk(p, p.goal)
            return
        self.here(p)

    def chew(self, p):
        """Bites the bread in the hand; in a town that eats seen, after holding it for a moment."""
        if self.table == "seen" and p.bite < HOLD - 1:
            p.bite += 1
            return
        p.bite = 0
        self.eat(p)

    def meal_bread(self, p, cell):
        """One bread of the family's for a scripted person, at the table or the cupboard."""
        p.home.food -= 1
        if self.table == "seen" and not p.n:
            self.take(p, "bread")
            p.face = next((d for d in range(4) if p.c + GO[d] == cell), p.face)
            return
        if self.table == "ghost":
            self.shown[cell] = max(self.t, self.shown.get(cell, 0)) + HOLD
        p.hunger = max(0.0, p.hunger - BREAD)
        self.tally(p, "ate_bread")

    def working(self, p):
        h, a = self.h, self.age(p)
        if p.job is None or not 18 <= a < 65 or (self.storm and h < 13) or self.festival or self.carer(p):
            return False
        if p.job == "market":                                                    # somebody always keeps the shop
            if not 8 <= h < 19:
                return False
            k = sorted(q.id for q in self.living if q.job == "market" and q.sick <= 0.5 and not self.carer(q))
            return len(k) < 2 or p.id != k[self.day % len(k)]
        if p.job == "farm":
            return 8 <= h < 17 and (self.dow < 5 or self.stock < 5 * len(self.living)) and self.stock < 30 * len(self.living)
        return self.dow < 5 and 8 <= h < 17 and not (p.job == "school" and h >= 16)

    def carer(self, p):
        """One of the two stays at home while there is a child under three."""
        if not p.partner or not any(self.age(self.people[c]) < 3 and self.people[c].gone is None and self.people[c].home is p.home for c in p.children):
            return False
        q = self.people[p.partner]
        return p.sex == "F" or q.gone is not None

    def spot(self, p, name):
        s = self.g.spots[name]
        return s[p.id % len(s)]

    def decide(self, p):
        h, a, hh, r = self.h, self.age(p), p.home, self.rng
        house = hh.house
        p.until = self.t + 10
        bed = house["beds"][(hh.members.index(p.id) if house is not self.g.lodge else p.id) % len(house["beds"])]
        school_day = self.dow < 5 and not self.storm and not self.festival
        if h >= (20 if a < 12 else 21.7 + (p.id % 5) * 0.1) or h < 6.5 + (p.id % 4) * 0.1:
            p.what, p.goal = "sleep", bed
            p.greeted.clear()
        elif h < 7.6 or 19 <= h < 20 or (12 <= h < 13 and p.what in ("home", "free", "eat")):
            p.what, p.goal = "eat", house["by_table"][p.id % len(house["by_table"])]
        elif p.sick > 0.5 and a >= 12 and 7 <= h < 19:
            p.what, p.goal = "ill", self.spot(p, "waiting")
        elif a < 3:
            p.what, p.goal = "home", r.choice(house["inside"])
        elif a < 18 and school_day and 7.6 <= h < 15:
            if a >= 8 or self.g.place[p.c] == "school":
                p.what, p.goal = "school", self.spot(p, "seats" if a >= 6 else "nursery")
                if 12 <= h < 12.7 and a >= 8 and p.last_meal != self.day:
                    p.goal = self.spot(p, "by_lunch")
                elif a < 6 and r.random() < 0.5:
                    p.goal = r.choice(self.g.spots["nursery"])
            else:
                p.what, p.goal = "home", house["by_table"][0]                  # waits for a hand
        elif self.working(p):
            p.what = "teach" if p.job == "school" else "work"
            p.until = self.t + 20
            if p.job != "farm":
                p.goal = self.spot(p, {"school": "teacher", "clinic": "doctor", "market": "keepers", "workshop": "at_bench", "office": "at_desk"}[p.job])
            elif p.goal not in self.ripe and p.goal not in self.g.spots["customers"]:
                self.farm(p)
        elif a >= 6 and p.hunger > 0.5 and hh.food:                                  # hungry: home
            p.what, p.goal = "home", house["by_table"][p.id % len(house["by_table"])]
        elif self.festival and 10 <= h < 19:
            p.what, p.goal = "free", r.choice(self.g.spots["park"])
        elif self.storm or self.carer(p) or h >= 20:
            p.what = "home"
            if p.goal not in hh.inside or r.random() < 0.3:
                p.goal = r.choice(house["inside"])
        elif p.goal < 0 or p.c == p.goal or p.what not in ("free",):
            p.what, p.until = "free", self.t + r.randint(20, 60)
            x = r.random()
            friends = [f for f, v in p.friends.items() if v > 20 and self.people[f].gone is None and self.people[f].home is not hh]
            if x < 0.4:
                p.goal = r.choice(self.g.spots["park"])
            elif x < 0.55 and friends and a >= 8:
                p.goal = r.choice(self.people[r.choice(friends)].home.house["inside"])
            else:
                p.what, p.goal = "home", r.choice(house["inside"])

    def farm(self, p):
        """Pick what is ripe, carry it to the market, come back."""
        plants = self.g.spots["plants"]
        if p.n >= self.cap(p) - 1 or (p.n and self.h >= 16.3):
            p.goal = self.spot(p, "customers")
            return
        aim = {q.goal for q in self.living if q is not p and q.job == "farm"}                # nobody walks to a plant another one is walking to
        ripe = [c for c in plants if self.ripe[c] <= self.t and c not in aim]
        x, y = p.c % W, p.c // W
        p.goal = min(ripe, key=lambda c: abs(c % W - x) + abs(c // W - y)) if ripe else self.spot(p, "customers") if p.n > 5 else plants[p.id * 37 % len(plants)]

    def here(self, p):
        w = p.what
        if w == "sleep":
            p.rest = True
        elif w == "eat":
            m = self.day * 3 + (0 if self.h < 10 else 1 if self.h < 15 else 2)
            if p.last_meal != m:
                a = self.age(p)
                if a >= 18:
                    while p.home.food and p.hunger > 0.2:                              # eats until full
                        self.meal_bread(p, p.home.house["table"])
                        if p.load == "bread":
                            return                                                     # seen: one after the other, each with the hand
                    if p.home.food > 2 and self.h < 10:
                        p.home.food -= 1
                        p.box = True
                    p.last_meal = m
                elif a >= (4 if self.lessons else 8) and p.home.plates and not p.n and p.hunger > 0.2:
                    p.home.plates -= 1
                    self.take(p, "bread")
                    self.tally(p, "plate")
        elif w in ("work", "teach"):
            if p.box and self.h >= 12.3:
                p.box = False
                if not (self.table == "seen" and not p.n and self.take(p, "bread")):
                    p.hunger = max(0.0, p.hunger - BREAD)
                    self.tally(p, "ate_bread")
            elif p.hunger > 0.5 and p.coins and self.stock:                      # somebody brings bread round from the market, for a coin
                p.coins, self.stock, p.hunger = p.coins - 1, self.stock - 1, p.hunger - BREAD
                self.tally(p, "ate_bread")
            if p.job == "farm":
                if p.hunger > 0.6 and p.load == "crop":
                    self.eat(p)
                if p.c in self.g.spots["customers"] and p.load == "crop":
                    p.face = 2
                    if self.keeper():
                        self.sell(p)
                elif p.c in self.ripe:
                    self.harvest(p, p.c)
                self.farm(p)
            else:
                p.face = 0 if p.job in ("workshop", "office", "market") else 2
                self.labour(p)
        elif w == "school":
            if self.age(p) >= 8 and self.lunch and self.h >= 12 and p.goal in self.g.spots["by_lunch"] and not p.n:
                self.lunch -= 1
                self.take(p, "bread")
                self.tally(p, "lunch")
                p.last_meal, p.until = self.day, self.t
            else:
                p.face = 0
        elif w == "ill":
            p.rest = self.rng.random() < 0.5
            if p.sick < 0.1:
                p.until = self.t
        elif w in ("free", "home") and self.rng.random() < 0.2:
            for b in self.balls:
                if abs(b[0] - p.c) in (0, 1, W) and self.age(p) < 14:
                    b[1], b[2] = self.rng.randrange(4), self.rng.randint(2, 5)
            if self.age(p) < 14 and self.g.place[p.c] == "park":
                p.goal = self.rng.choice(self.balls)[0]                         # after the ball
        if p.hunger > 0.5 and p.home.food and p.c in p.home.inside and self.age(p) >= 6 and w != "sleep":       # hungry at home: to the cupboard
            self.meal_bread(p, p.home.house["cupboard"])
        if self.age(p) < 6 and p.hunger > 0.35 and self.rng.random() < 0.03 and not p.rest:   # small children ask, as children do
            s = self.rng.choice(("mama", "food", "food"))
            self.say(p, [s], None)
            self.heard(p, s)

    def let_go(self, p):
        if p.leading is not None:
            self.people[p.leading].led_by = None
            p.leading = None

    def done(self, p):
        self.let_go(p)
        p.errand, p.until, p.goal = None, self.t, -1

    def errand(self, p):
        """Something somebody does for somebody else."""
        kind, who, end = p.errand[:3]
        if kind == "meal":
            self.lesson(p)
            return
        q = self.people[who] if who is not None else None
        if self.t > end or (q is not None and q.gone is not None):
            self.done(p)
            return
        if kind == "shop":
            if p.n and p.load == "bread" and p.errand[3]:
                if self.walk(p, p.home.house["by_cup"]):
                    p.home.food += p.n
                    p.load, p.n = None, 0
                    self.done(p)
            elif self.walk(p, self.spot(p, "customers")):
                p.face = 2
                if not self.keeper():
                    if self.h >= 19:
                        self.done(p)
                    return
                mate = self.people.get(p.partner)
                if mate and p.coins < 20 and mate.home is p.home:                    # one purse for the two
                    p.coins, mate.coins = p.coins + mate.coins, 0
                if p.load == "crop":
                    self.sell(p)
                self.buy(p, self.cap(p))
                p.what = "shop"
                if p.n:
                    p.errand = ("shop", None, self.t + 150, True)
                else:
                    self.done(p)
            return
        if kind == "cook":                                                       # calls every child to the table by its name
            kids, i = p.errand[3], p.errand[4]
            if not self.walk(p, p.home.house["by_table"][0]) or p.saying:
                return
            if i >= len(kids):
                self.done(p)
                return
            k = self.people[kids[i]]
            if k.gone is None:
                self.say(p, speech.fill(self.pick(speech.MEAL), self, p, k), k.id)
                if self.age(k) >= 8 and p.home.food:
                    n = min(2, p.home.food)
                    p.home.food, p.home.plates = p.home.food - n, p.home.plates + n
                elif p.home.food and k.c in p.home.inside:
                    p.errand = ("give", k.id, self.t + 30, kids, i + 1)
                    return
            p.errand = ("cook", None, end, kids, i + 1)
            return
        close = abs(q.c % W - p.c % W) + abs(q.c // W - p.c // W) <= 1
        if kind in ("give", "hand"):
            if not close:
                self.walk(p, q.c)
                return
            stock = self.lunch if p.what == "teach" else p.home.food
            if kind == "hand":
                if p.n and p.load == "bread" and self.take(q, "bread"):
                    p.n -= 1
                    p.load = "bread" if p.n else None
                    self.tally(q, "given")
            elif stock:
                if self.age(q) < 3:                                              # into the mouth
                    q.hunger = max(0.0, q.hunger - BREAD)
                    self.tally(q, "fed")
                elif self.take(q, "bread"):
                    self.tally(q, "given")
                else:
                    stock = 0
                if stock and p.what == "teach":
                    self.lunch -= 1
                elif stock:
                    p.home.food -= 1
            if not p.saying:
                self.say(p, speech.fill(self.pick(speech.GIVE + speech.FED), self, p, q), q.id)
            if len(p.errand) > 3:
                p.errand = ("cook", None, self.t + 60, p.errand[3], p.errand[4])
            else:
                self.done(p)
        elif kind in ("come", "play"):
            if not close:
                self.walk(p, q.c)
            elif kind == "play":
                p.face = self.rng.randrange(4)
                if self.rng.random() < 0.1:
                    self.balls[-1 if self.g.place[p.c] == "school" else p.id % 3] = [p.c, p.face, 2]     # throws a ball
                if not p.saying and self.rng.random() < 0.1:
                    self.say(p, speech.line(self, p, q), q.id)
            else:
                if self.age(q) < 6 and q.hunger > 0.3 and p.home.food and q.c in p.home.inside and q.home is p.home:
                    p.errand = ("give", q.id, self.t + 20)                          # sees that the child is hungry
                elif not p.saying and self.rng.random() < 0.15:
                    self.say(p, speech.line(self, p, q), q.id)
                    if self.rng.random() < 0.3:
                        self.done(p)
        elif kind in ("lead", "help"):
            goal, where = p.errand[3], p.errand[4]
            if p.leading is None:
                if self.t < p.until:
                    return
                if q.led_by is not None:
                    self.done(p)
                elif close:
                    p.leading, q.led_by = q.id, p.id
                    if not p.saying:
                        self.say(p, speech.fill(self.pick(speech.LEAD[where]), self, p, q), q.id)
                else:
                    self.walk(p, q.c)
                return
            old = p.c
            there = self.walk(p, goal)
            if there:
                q.c = goal
                if kind == "help":
                    q.hunger, q.collapsed = 0.3, False                               # the doctor gives him soup
                self.done(p)
            elif p.c != old:
                q.c = old

    def lesson(self, p):
        """The family table in a town with lessons. A parent lays the plates and calls every child by its name; waits a moment; whoever has not come by itself (and is
        under twelve and at home) is led to the table by the hand, turned towards it and let go; then the parent stays, eats where the child can see it, and waits. Only then
        do the small ones (under eight, as in every town) get their bread from a hand. Nobody moves a child's hand, nobody tells it what bread is."""
        m, hh = p.errand[3], p.home
        house = hh.house
        spots, table = house["by_table"], house["table"]
        kids = [k for k in (self.people[i] for i in m["kids"]) if k.gone is None and k.home is hh]
        if self.t > p.errand[2] or not kids:
            self.done(p)
            return
        if p.load == "bread" and p.n == 1 and p.leading is None:                            # its own bread, seen
            self.chew(p)
            return
        if m["do"] == "call":
            if not self.walk(p, spots[3]) or p.saying:
                return
            if m["i"] < len(kids):
                k = kids[m["i"]]
                m["i"] += 1
                n = min(2 if self.age(k) >= 8 else 1 if self.age(k) >= 3 else 0, hh.food)
                hh.food, hh.plates = hh.food - n, hh.plates + n
                self.say(p, speech.fill(self.pick(speech.MEAL), self, p, k), k.id)
                m["had"][k.id] = k.count.get("plate", 0)
                return
            m["do"], m["i"], m["until"] = "wait", 0, self.t + MOMENT
            m["next"] = "fetch"
        if m["do"] == "fetch":
            if p.leading is not None:
                k = self.people[p.leading]
                old, goal = p.c, m["goal"]
                if self.walk(p, goal):
                    k.c, k.face = goal, next((d for d in range(4) if goal + GO[d] == table), k.face)
                    self.let_go(p)
                    m["i"] += 1
                    if not p.saying and self.lessons is True:
                        self.say(p, speech.fill(self.pick(speech.SHOW), self, p, k), k.id)
                elif p.c != old:
                    k.c = old
                return
            if self.t < p.until:                                                            # it said no: a moment
                return
            while m["i"] < len(kids):
                k = kids[m["i"]]
                a = self.age(k)
                if 1 <= a < 12 and k.c in hh.inside and k.c not in spots and k.led_by is None and not k.collapsed and not k.out and k.errand is None and m["tries"].get(k.id, 0) < 2:
                    if abs(k.c % W - p.c % W) + abs(k.c // W - p.c // W) > 1:
                        self.walk(p, k.c)
                        return
                    m["tries"][k.id] = m["tries"].get(k.id, 0) + 1
                    m["goal"] = spots[m["i"] % 3]
                    p.leading, k.led_by = k.id, p.id
                    self.tally(k, "led_table")
                    if not p.saying:
                        self.say(p, speech.fill(self.pick(speech.MEAL), self, p, k), k.id)
                    return
                m["i"] += 1
            m["do"], m["next"], m["until"] = "wait", "hand", self.t + PATIENCE
        if m["do"] == "wait":
            if self.walk(p, spots[3]):
                p.face = next((d for d in range(4) if p.c + GO[d] == table), p.face)
                if p.hunger > 0.2 and hh.food and not p.n:
                    self.meal_bread(p, table)
                elif not p.saying and self.lessons is True:
                    k = next((k for k in kids if k.count.get("plate", 0) > m["had"].get(k.id, 0) and k.id not in m["praised"]), None)
                    if k is not None:
                        m["praised"].append(k.id)
                        self.say(p, speech.fill(self.pick(speech.FED), self, p, k), k.id)
            if self.t >= m["until"]:
                m["do"], m["i"] = m["next"], 0
            return
        if m["do"] == "hand":
            while m["i"] < len(kids):
                k = kids[m["i"]]
                if self.age(k) < 8 and k.count.get("plate", 0) == m["had"].get(k.id, 0) and k.c in hh.inside and not k.n and not k.collapsed and k.hunger > 0.2 and (hh.plates or hh.food):
                    if abs(k.c % W - p.c % W) + abs(k.c // W - p.c // W) > 1:
                        self.walk(p, k.c)
                        return
                    if hh.plates and (self.age(k) >= 3 or not hh.food):                    # an empty cupboard: from the plates
                        hh.plates -= 1
                    else:
                        hh.food -= 1
                    if self.age(k) < 3:
                        k.hunger = max(0.0, k.hunger - BREAD)
                        self.tally(k, "fed")
                    else:
                        self.take(k, "bread")
                        self.tally(k, "given")
                    if not p.saying:
                        self.say(p, speech.fill(self.pick(speech.GIVE), self, p, k), k.id)
                m["i"] += 1
            self.done(p)

    # --- what a family does for its children ------------------------------------------------------------------------------------
    def family(self, hh):
        h, ppl = self.h, [self.people[i] for i in hh.members]
        kids = [p for p in ppl if self.age(p) < 18 and p.mother is not None]
        grown = [p for p in ppl if self.age(p) >= 18 and p.id not in self.outside]
        idle = [p for p in grown if p.errand is None and not p.collapsed and not p.out]
        inside = [p for p in idle if p.c in hh.inside]
        if kids and (idle or self.lessons):
            for k in kids:
                a = self.age(k)
                if k.led_by is not None or k.collapsed or not idle or any(p.errand and p.errand[1] == k.id for p in grown):
                    continue
                helper = min(idle, key=lambda p: (abs(p.c % W - k.c % W) + abs(p.c // W - k.c // W), p.id))
                home, job = k.c in hh.inside, None
                if a < 3:
                    if not home:
                        job = ("lead", k.id, self.t + 200, hh.house["beds"][2], "home")
                    elif k.hunger > (0.5 if self.night() else 0.3) and hh.food and inside:
                        job, helper = ("give", k.id, self.t + 40), inside[0]
                elif a < 8 and home and inside and k.hunger > 0.45 and hh.food and not self.night() and not k.n:
                    job, helper = ("give", k.id, self.t + 40), inside[0]
                elif k.sick > 0.5 and a < 12 and 8 <= h < 17 and self.g.place[k.c] != "clinic":
                    job = ("lead", k.id, self.t + 250, self.spot(k, "sickbeds"), "clinic")
                elif a < 12 and self.g.place[k.c] == "clinic" and k.sick < 0.1:
                    job = ("lead", k.id, self.t + 250, hh.house["by_table"][0], "home")
                elif a < 8 and self.dow < 5 and not self.storm and not self.festival and 7.7 <= h < 8.5 and home and k.sick <= 0.5:
                    job = ("lead", k.id, self.t + 250, self.spot(k, "seats" if a >= 6 else "nursery"), "school" if a >= 6 else "nursery")
                elif a < 8 and self.g.place[k.c] == "school" and h >= 15:
                    job = ("lead", k.id, self.t + 250, hh.house["by_table"][0], "home")
                elif a < 12 and not home and 18.7 <= h < 22:
                    job = ("lead", k.id, self.t + 250, hh.house["by_table"][0], "home")
                elif a < (12 if self.lessons else 6) and home and 20 <= h < 20.6 and self.g.kind[k.c] != "bed" or self.lessons and a < 12 and home and k.out and self.g.kind[k.c] != "bed":   # or fell asleep on the floor
                    job = ("lead", k.id, self.t + 40, hh.house["beds"][2 + kids.index(k) % 4], "bed")
                if job:
                    helper.errand = job
                    idle.remove(helper)
                    inside = [p for p in inside if p is not helper]
            m = self.day * 3 + (0 if h < 10 else 1 if h < 15 else 2)
            if self.lessons and hh.meal != m and not inside and (7.0 <= h < 7.9 or 19.2 <= h < 20.4 or 12.2 <= h < 13.2 and (self.dow >= 5 or self.storm or self.festival)):
                inside = [p for p in grown if p.c in hh.inside and not p.out and not p.collapsed and p.errand and p.errand[0] in ("play", "come")]      # first the meal, then the play
            if (7.0 <= h < (7.9 if self.lessons else 7.5) or 19.2 <= h < (20.4 if self.lessons else 19.8) or 12.2 <= h < (13.2 if self.lessons else 12.8) and (self.dow >= 5 or self.storm or self.festival)) and hh.meal != m and inside:
                hh.meal, hh.plates = m, 0
                eaters = [k.id for k in kids if self.age(k) >= (1 if self.lessons else 3)]
                if eaters and self.lessons:
                    inside[0].errand = ("meal", None, self.t + 90, {"do": "call", "i": 0, "kids": eaters, "had": {}, "tries": {}, "praised": [], "until": 0, "next": None, "goal": -1})
                    idle = [p for p in idle if p is not inside[0]]
                elif eaters:
                    inside[0].errand = ("cook", None, self.t + 150, eaters, 0)
                    idle.remove(inside[0])
        if hh.food < 5 * len(ppl) and 9 <= h < 18.5 and not any(p.errand and p.errand[0] == "shop" for p in grown):
            free = [p for p in idle if (not self.working(p) or hh.food < 2) and p.what in ("free", "home", "work", "eat") and (p.n == 0 or p.load == "crop")]
            if free and not self.storm:
                free[0].errand = ("shop", None, self.t + 200, False)

    def _school(self):
        """Lunch at school at noon: a plate for everybody who is there; the small ones get it from a hand."""
        s = self.t % DAY
        if s == 12 * HOUR and self.dow < 5:
            here = [p for p in self.living if 3 <= self.age(p) < 18 and self.g.place[p.c] == "school"]
            n = min(len(here), self.stock)
            self.stock, self.lunch = self.stock - n, n
        if s == 14 * HOUR:
            self.stock, self.lunch = self.stock + self.lunch, 0
        if 12 * HOUR < s < 13.7 * HOUR and self.lunch and s % 4 == 0:
            small = [p for p in self.living if 3 <= self.age(p) < 8 and self.g.place[p.c] == "school" and not p.n and p.last_meal != self.day]
            t = next((q for q in self.living if q.what == "teach" and q.errand is None and self.g.place[q.c] == "school" and q.id not in self.outside), None)
            if small and t:
                small[0].last_meal = self.day
                t.errand = ("give", small[0].id, self.t + 30)
        if s % 5 == 0:
            for p in self.living:
                if p.collapsed and p.led_by is None and not any(q.errand and q.errand[0] == "help" and q.errand[1] == p.id for q in self.living):
                    q = next((q for _, q in self.near(p, 200) if self.age(q) >= 16 and q.errand is None and not q.collapsed and not q.out and q.id not in self.outside), None)
                    if q:
                        q.errand = ("help", p.id, self.t + 400, self.spot(p, "sickbeds"), "clinic")

    # --- once a day: birth, growing up, love, work, illness, death; and what the Director brings ------------------------------------
    def story(self, text, tellers=()):
        self.stories.append(text.lower())
        self.chronicle.append((self.t, "world", "story", text))
        for q in tellers:
            q.news.add(len(self.stories) - 1)

    def leave(self, p, why):
        p.gone = (self.t, why)
        self.done(p)
        if p.led_by is not None:
            self.done(self.people[p.led_by])
        self.living.remove(p)
        p.home.members.remove(p.id)

    def move(self, p, hh):
        p.home.members.remove(p.id)
        p.home = hh
        hh.members.append(p.id)

    def _daily(self):
        r = self.rng
        self.said = [s for s in self.said if s[0] >= self.t - DAY]
        self.festival = self.storm = False
        for p in list(self.living):
            a = self.age(p)
            if a >= 60 and r.random() < 0.0108 * 1.1 ** (a - 60) and p.id not in self.outside:
                kin = [self.people[i] for i in [p.partner] + p.children if i and self.people[i].gone is None]
                self.leave(p, "died")
                self.story(f"old {p.name} has died", kin or self.living[:2])
                continue
            if a >= 65:
                p.coins += 5                                                           # the town looks after its old people and its children
            elif a < 18 and p.mother is not None:
                q = next((self.people[i] for i in (p.mother, p.father) if self.people[i].gone is None and self.people[i].home is p.home), None)
                if q:
                    q.coins += 4
            if p.sick <= 0 and r.random() < 0.02:
                p.sick = 0.8
            if a >= 18 and p.role in ("child", "student"):                         # grown: a bed and a shelf of one's own
                hh = self._household(self.g.lodge)
                self.move(p, hh)
                hh.food, p.coins = 10, p.coins + 10
                self.story(f"{p.name} is grown now and lives in the big house", (p,))
        self._jobs()
        one = [p for p in self.living if p.partner is None and 19 <= self.age(p) < 45]
        pairs = [(a.friends.get(b.id, 0) + b.friends.get(a.id, 0), a, b) for a in one if a.sex == "F" for b in one if b.sex == "M" and (a.mother is None or a.mother != b.mother)]
        if pairs and r.random() < 0.3:
            v, a, b = max(pairs, key=lambda x: (x[0], x[1].id, x[2].id))
            if v >= 30:                                                            # they have talked a good deal
                a.partner, b.partner = b.id, a.id
                hh = self._household()
                hh.food = a.home.food + b.home.food if a.home.house is self.g.lodge and b.home.house is self.g.lodge else 5
                self.move(a, hh), self.move(b, hh)
                self.story(f"{a.name} and {b.name} live together now", (a, b))
        for a in list(self.living):
            if a.sex == "F" and a.partner and 20 <= self.age(a) < 42 and self.people[a.partner].gone is None and len(a.children) < 3 and len(a.home.members) < 6:
                last = max((self.people[c].born for c in a.children), default=-10 ** 9)
                if self.t - last > 2 * YEAR and r.random() < 0.05:
                    self.bear(a)
        if self.director:
            self._director()

    def _director(self):
        """The ghost on autopilot: quiet stretches, then something. Everything it does is written into the chronicle."""
        r = self.rng
        self.quiet += 1
        if r.random() > (0.12 if self.quiet < 6 else 0.4):
            return
        ev = r.choice(("festival", "storm", "visit", "moves", "job", "lost", "sick", "harvest"))
        some = r.sample(self.living, 3)
        text = None
        if ev == "festival":
            self.festival, text = True, "today is the festival in the park"
        elif ev == "storm":
            self.storm, text = True, "a storm is over the town stay at home"
        elif ev == "visit":
            text = f"a stranger came to visit {some[0].name}"
        elif ev == "moves" and len(self.living) > 50:
            free = [p for p in self.living if p.home.house is self.g.lodge and p.id not in self.outside]
            if free:
                p = r.choice(free)
                self.leave(p, "moved away")
                text = f"{p.name} has moved away to another town"
        elif ev == "job":
            work = [p for p in self.living if p.job in ("workshop", "office") and p.id not in self.outside]
            if work:
                p = r.choice(work)
                p.job = "office" if p.job == "workshop" else "workshop"
                text = f"{p.name} has new work at the {p.job}"
        elif ev == "lost":
            kids = [p for p in self.living if 3 <= self.age(p) < 12]
            if kids:
                text = f"{r.choice(kids).name} has lost a ball in the park"
        elif ev == "sick":
            some[0].sick = 0.8
            text = f"{some[0].name} is ill with a fever"
        elif ev == "harvest":
            for c in self.ripe:
                self.ripe[c] = min(self.ripe[c], self.t)
            text = "the field gives more food than ever"
        if text:
            self.quiet = 0
            self.story(text, [p for p in some if p.gone is None] + (self.living if ev in ("festival", "storm") else []))
            self.chronicle[-1] = (self.t, "director", ev, text)
