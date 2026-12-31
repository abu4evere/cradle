"""What the people of the town say: plain English, written beforehand by the assistant and chosen by what really happens (who speaks to whom, where,
doing what, what is missing, what they have heard). No language model. Everything said is a list of words, spoken one word a step.

  line(town, p, q)      what p says to q now, or None
  answer(town, p, q, kind)   what p answers when q has just said something of that kind
Names stand as {q} (the one spoken to) and {p}."""
from __future__ import annotations

HELLO = ("hello {q}", "good morning {q}", "hello {q} how are you", "hi {q} nice to see you", "hello {q} are you well")
FINE = ("i am well thank you {q}", "very well and you", "a little tired but well", "good good thank you", "busy as always {q}")
BYE = ("goodbye {q}", "see you tomorrow {q}", "i have to go now {q}")
BABY = {"warm": ("there you are {q} my little one", "look {q} here is papa and mama", "you are so big already {q}", "mama is here {q}", "good {q} very good", "look {q} what is that", "come to me {q}", "sleep well little {q}"),
        "name": ("look {q} this is the table", "look {q} a bed", "this is food {q}", "that is the door {q}", "look {q} the cupboard", "here is your hand {q}")}
MEAL = ("{q} come eat", "come eat {q} food is ready", "{q} food come and eat", "come {q} eat your food")
GIVE = ("here {q} eat", "eat your food {q}", "food for you {q}", "here is food {q} eat")
FED = ("good {q}", "eat well {q}", "that is good food")
NOFOOD = ("no {q} not now you have eaten", "no food now {q} wait for dinner", "wait a little {q}")
NOTHING = ("there is no food at home {q} i have to buy some", "the cupboard is empty {q}")
SHOW = ("look {q} this is food", "food {q} take it", "this is your food {q}", "take it {q} eat")
THING = {"table": ("this is the table {q}", "look {q} the table"), "bed": ("this is a bed {q}", "look {q} your bed"), "cupboard": ("this is the cupboard {q}", "look {q} the cupboard"),
         "ball": ("a ball {q}", "look {q} a ball"), "food": ("this is food {q}", "look {q} food")}
BED = ("time for bed {q}", "come {q} it is late go to sleep", "good night {q} sleep well")
WAKE = ("good morning {q} wake up", "{q} it is morning come eat")
LEAD = {"school": ("come {q} we go to school", "take my hand {q} school is waiting", "come {q} it is time for school"), "nursery": ("come {q} we go to your friends", "take my hand {q}", "come {q} time to go and play"),
        "home": ("come {q} we go home", "there you are {q} come home", "take my hand {q} we go home"), "bed": BED, "clinic": ("come {q} the doctor will help", "poor {q} we go to the doctor")}
GOSCHOOL = ("{q} go to school now", "school {q} hurry", "have a good day at school {q}")
TEACH = ("this is a book", "look at me children", "one two three four five", "say after me food", "food is what we eat", "we eat at the table", "the farm gives us food", "the market sells food",
         "the doctor helps when you are sick", "one bread and one bread is two", "water is blue", "the tree is green", "good very good", "who can count to five", "we say thank you", "we say please",
         "listen {q}", "sit down {q}", "well done {q}", "{q} what is this", "no {q} not like that", "work brings coins and coins buy food", "in the morning we come to school", "at night we sleep", "help each other")
PUPIL = ("one two three", "it is a book", "food", "i know it", "can we play now", "yes teacher", "thank you teacher", "four and five")
NURSERY = ("come play {q}", "here is the ball {q}", "good {q}", "no {q} be kind", "look {q} a ball", "sing with me", "sit with me {q}", "you play well {q}")
KIDS = ("play with me {q}", "come {q} play", "look at me {q}", "catch me {q}", "my papa works at the {job}", "i am hungry", "do you want to play {q}", "yes yes play", "no i do not want to", "you are my friend {q}", "run {q} run")
SELL = ("good bread today {q}", "one coin one bread {q}", "fresh food from the farm", "thank you {q} come again", "how many do you want {q}")
BUY = ("i need food for the children", "bread please {q}", "thank you {q}", "how much is it today", "food for the family please")
WORK = {"farm": ("the plants are good this year", "help me carry this {q}", "one more round {q}", "the field is big and i am small", "we need rain {q}", "the market is waiting for our food"),
        "workshop": ("hold this for me {q}", "this table will be strong", "careful with your hand {q}", "one more piece and i rest", "good work {q}"),
        "office": ("so many papers {q}", "did you count the coins {q}", "the town has {n} people now", "write it down please {q}", "i will finish this today"),
        "market": SELL, "clinic": ("who is next please", "wash your hands", "drink water and rest"), "school": ("the children are loud today", "they learn fast {q}", "did you see little {kid} today")}
DOCTOR = ("where does it hurt {q}", "rest a little {q}", "you will be well soon {q}", "eat and sleep {q} that helps", "say ah {q}")
SICK = ("i do not feel well", "my head hurts", "help me please", "thank you doctor")
TALK = {"warm and patient": ("tell me about your day {q}", "you look tired {q} sit down", "i made too much bread take some"), "cheerful and talkative": ("what a day {q}", "did i tell you about my mother {q}", "let us sing tonight"),
        "quiet and thoughtful": ("the evening is quiet", "i was thinking about the old days", "listen the birds"), "practical and busy": ("i have so much to do", "first the work then the talk {q}", "the roof needs repair"),
        "anxious but caring": ("is everything all right {q}", "i worry about the winter", "have you eaten today {q}"), "playful and teasing": ("you again {q}", "i bet i am faster than you {q}", "your hat is funny {q}"),
        "strict but fair": ("work first {q}", "be on time tomorrow {q}", "that is not right {q}"), "gentle and shy": ("hello", "it is nice here", "i like the park")}
HOMELY = ("how was work {q}", "the children grow so fast", "is there enough food at home", "i will go to the market tomorrow", "come sit with me {q}", "how was school {q}", "tell me what you learned {q}", "i love you {q}", "did you eat {q}")
OLD = ("when i was young there was no school here", "my knees hurt when it rains", "you walk too fast {q}", "come sit with an old friend {q}")
NIGHTY = ("good night {q}", "sleep well {q}", "it is late {q}")
STORM = ("what a storm", "stay inside {q}", "do you hear the wind {q}")
FEST = ("happy day {q}", "dance with me {q}", "look at all the people", "the whole town is here")
YES = ("yes {q}", "i am here {q}", "what is it {q}", "i am coming {q}")
PLAYYES = ("yes let us play {q}", "here is the ball {q}", "come {q} play")
WHYNOT = ("no {q} we have to go", "why not {q}", "come on {q} it is not far")
THANKS = ("thank you {q}", "you are kind {q}")
PAY = ("one coin please {q}", "no coin no bread {q} there is work at the farm", "work brings coins {q}")
NEWHOME = ("you are grown now {q} this is your new home", "{q} here is your own bed and your own shelf")
FETCH = ("where are you {q}", "{q} it is late come home")


def fill(text, town, p, q):
    kids = [k.name for k in town.living if 3 <= town.age(k) < 12]
    return text.format(q=q.name.lower() if q else "you", p=p.name.lower(), job=(town.parent_job(p) or "farm"), n=len(town.living), kid=(town.pick(kids) if kids else "one").lower()).split()


def line(town, p, q):
    """What p says to q now, by what is going on."""
    r, a, aq = town.rng, town.age(p), town.age(q)
    if a < 1.5:
        return None
    if a < 4:
        return [r.choice(("mama", "papa", "food", "play", "no", "ball", "hello"))]
    own = q.mother == p.id or q.father == p.id
    pick = lambda s: fill(r.choice(s), town, p, q)                                      # noqa: E731
    if town.festival and r.random() < 0.6:
        return pick(FEST)
    if town.storm and r.random() < 0.4:
        return pick(STORM)
    if p.what == "ill":
        return pick(SICK)
    if p.role == "doctor" and p.what == "work":
        return pick(DOCTOR if q.sick > 0.2 else WORK["clinic"])
    if town.lessons is True and own and aq < 8 and r.random() < 0.6:                              # names what the child has before its eyes, or in its hand
        thing = town.before(q)
        if thing:
            return pick(THING[thing])
    if a >= 12 and aq < 3:
        return pick(BABY["name"] if r.random() < 0.4 else BABY["warm"])
    if p.what == "teach":
        return pick(NURSERY if aq < 6 else TEACH)
    if p.what == "school":
        return pick(PUPIL if a >= 6 else KIDS)
    if a >= 10 and r.random() < 0.35:                                                 # news passes from mouth to mouth
        new = [n for n in p.news if n not in q.news]
        if new:
            n = max(new)
            q.news.add(n)
            return town.stories[n].split()
    if p.what == "work" and p.job in WORK:
        return pick(WORK[p.job])
    if p.what == "shop":
        return pick(SELL if p.job == "market" and p.what == "work" else BUY)
    if town.night() and r.random() < 0.5:
        return pick(NIGHTY)
    if a < 14:
        return pick(KIDS if aq < 14 else ("i learned to count to five", "can i play now {q}", "i am hungry {q}", "look what i can do {q}"))
    if own or q.home == p.home:
        return pick(HOMELY)
    if a >= 65 and r.random() < 0.5:
        return pick(OLD)
    if q.id not in p.greeted:
        p.greeted.add(q.id)
        return pick(HELLO)
    return pick(TALK[p.temper])


def answer(town, p, q, kind):
    s = {"hello": HELLO if q.id not in p.greeted else FINE, "talk": FINE + YES}.get(kind)
    return fill(town.rng.choice(s), town, p, q) if s else None
