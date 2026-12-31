# C3: Bob is born in the town (plan v1, begun 31 December 2026, 14:40)

**The creator, 31 December 2026:** "I think old og cradle world was good you can give eyes and general body to live there. Also we will learn his brain activity like over his life there how his brain can change? I do not want you to cut something i want fully functionable world there with civilization exist other AI people speak and they do their own jobs they follow their scripts just like humans and someone (Bob) born different but they do not tell them to Bob. We will see if Bob can get into that exist civilization"

## The question
A town that works without him. Everybody in it follows a script: jobs, families, school, speech. One child is born with our learning brain instead of a script. Nobody in the town knows it and nobody tells him. **Does he become one of them, and what happens inside his brain on the way?**

## The town (all of the old Cradle, now with a real ground to walk on)
- About 55 people in 12 families: a doctor, teachers, shopkeepers, farm, workshop and office workers, children, old people. Births, growing up, school, first jobs, couples, illness, old age, death, festivals, storms, visitors, moving away (the old city's laws, `cradle/world.py`, `cradle/director.py`).
- Houses with walls, doors, beds, a table and a food cupboard; a school, a clinic, a market, a workshop, an office, a farm with a field, a park with trees and balls. People **walk** there, step by step.
- **Food is real:** it grows in the field, farm people carry it to the market, people earn coins by working, buy food with them and carry it home. If nobody works, the town goes hungry.
- **They speak English.** The sentences are written beforehand (by the assistant) and are chosen by what really happens: who is near, what they are doing, what is missing, what news they have heard. News passes from mouth to mouth. No language model runs; one can be put into the grown-ups later without touching Bob.
- A step is 2 minutes, a day 720 steps, a week 7 days, a year of the town 10 days.
- The town alone was run for 8 years with three seeds: 54 to 66 people, everybody has work, food for all; somebody falls down from hunger once or twice in a day of the whole town, and is carried to the doctor.

## Bob's body (the same body law for everybody; only the brain differs)
- **Eyes:** 9 rays to the front and the sides. Each tells how near the first thing is and its colour, and if it is a person: the colour of what they carry and whether their face is turned to him. By night they reach less far. Walls stop them.
- **Ears:** the words spoken near him, one sound at a time, louder when nearer, louder in the ear on that side, with the speaker's own voice.
- **Nose:** two sides; food smells, and each person has a scent.
- **Touch:** something stopped me; what I hold; light.
- **Feelings:** hunger and tiredness. Nothing else (no pain, no loneliness: such things are the creator's to decide).
- **He can do:** a step, turn left, turn right, use the hand, eat, rest; and six sounds with his mouth. The six are sounds the town uses too (mama, papa, food, hello, no, play). Nobody tells him what any of them is good for.
- As a baby he crawls: only every third step works. Small children are fed, led by the hand to the nursery and home, and looked for in the evening. Later nobody does that any more. **All children of the town are treated so; the town's code never asks who Bob is** (a check proves it: a scripted child in his place gets the same treatment).

## What is not given
No reward for school, words, work or friends. No list of goals. No copying built in. He is not told that he is different.

## His brain
The present Bob (`Config()`, 24 cells), new-born. Nothing in it is changed for the town.

## One life
From birth to 24 years: 172,800 steps. 0-3 at home with a parent (fed into the mouth), 3-6 nursery, 6-8 led to school by the hand, from 8 on the way is his own and food lies on the table, until 12 he is fetched home in the evening, from 18 on he lives in the young people's house: no meals from anybody; food is bought with coins, coins are earned at a bench, a desk or in the field.

## What is given, told openly
- His six sounds are words the town already answers to. He must find out what each brings, but the language is there before him; he does not invent it.
- He is cared for as every child is. Being carried through a town is not yet being part of it: that is why the lines below begin where nobody leads him any more.
- The scripted people know the map and turn on the spot without losing a step; he must turn and find his way.

## The first look: 12 towns (seeds 101 to 112), written before the first of these lives (31 December 2026)
In each town five lives: **bob**; **still** (the same newborn brain, never learns); **dice** (his body, random acts); **child** (a scripted child in his place); **able** (a hand-written walker with only his body and acts, who knows the map). Town 5 and 6 were used for building and are not counted. `studies/C3/life.py`, counted by `studies/C3/count.py`.

**The five questions** (per town one number; bob minus still and bob minus dice; both middles above 0 and both 95% ranges, by drawing towns again, above 0 = yes; anything else = not shown):
1. **Near her:** ages 1 to 3 awake and not led: share of steps within 3 cells of his mother.
2. **Day and night:** ages 3 to 24: how much more often he chooses to rest in the dark than in the light (only steps when he is awake and may choose).
3. **To school by himself:** ages 8 to 18, school days, 9 to 15 o'clock, nobody leading him: share of steps in the school.
4. **Understands the call:** ages 3 to 18, up to 6 calls a year: three frozen copies of the same moment, 4 dice each, 60 steps: he hears "come eat", he hears nothing of it, he hears it in sounds he never heard. How much nearer the table he is after 60 steps when he heard it. Yes = nearer than in silence AND nearer than with strange sounds.
5. **Feeds himself:** ages 18 to 24: pieces of food he bought and ate a day, and how often he fell down.
Also told, without a line: hunger and falls at every age; words said by hunger and by who is near; who talks to him; a partner, friends; where he spends his days beside the scripted child.

**His brain, over his life** (24 cells at every step; the whole wiring kept at each birthday):
- What his cells tell, age by age: is mother near (within 3)? is it night? am I in the house of my family? is somebody speaking to me by a word he has often heard? and **what comes: will I be fed or eat within the next 30 steps?** Read by a straight line, trained on the odd days of that year and tried on the even days. Beside it the same reader on (a) the echo: the brain he was born with, fed the same life; (b) what he senses at that moment. A thing counts as **learned into the cells** only if bob's cells beat both the echo and the senses.
- How far each part of his wiring has moved from birth and since the last birthday: does the change slow down, does it start again when his life changes (3 nursery, 8 alone, 18 grown)?

**Guesses written before** (chance of a yes): 1 near her 50; 2 day and night 40; 3 school 12; 4 the call 22; 5 feeds himself 7. The council's: 45-50, 35-40, 5-10, 20-25, 1-5. His cells beat echo and senses on "what comes" in the middle of the towns: 45. The wiring moves again at 18: 35.

A look, not a test: 12 towns, no second Bob. A yes here would need new towns, new Bobs and a second count written before.

## Checks before the first counted life (31 December 2026, `studies/C3/checks.py`, all passed at last)
- The same seed gives the same life; the frozen copies of the call leave no trace in it. (The first way of copying did leave one: letting HIM act without learning threw away the last up to 15 steps his encoder had not yet learned from. Now a second brain gets a picture of all his wires.)
- The echo is exactly the brain he was born with; a brain that never learns never changes a wire.
- With another name the town does exactly the same: it never asks who he is.
- Looking changes nothing. In the first three years a Bob who never learns, a scripted child and dice get the same care (fed 76, 72, 68 times in town 6).
- A mistake found on the way: the first word of most sentences was never heard by anybody from outside (so also his own name). Repaired before any counted life.
- The hand-written walker with his body and his twelve acts goes to school, works, buys, stores and eats through 24 years (town 5; he fell once, at 3).

## 31 December 2026, 15:38: the first look was stopped, the town had a fault (written before any life in the repaired town)
- **What was seen:** in the first towns (101 to 104) Bob went hungry from about 8 on. I first read this as "food lies on the table and he does not take it". **That was wrong.** Lived again step by step from the recorded acts, his home had no food at all: town 101 from about 9 on, town 103 from the first year on. In town 101, seven plates were laid in the year he was 8 and none at 9 and 10. Dice had the same empty homes; the newborn who never learns, the scripted child and the hand-written walker did not.
- **Why:** a child that calls out all day and all night tires his parents. A parent who fell asleep of tiredness on the way home from the market woke up with 20 pieces of bread in the arms, had forgotten the errand, and could never go shopping again (only somebody with empty hands could). When both parents had done this the family starved, with 400 coins in the purse. The same life without his voice kept its food.
- **Whose fault:** the town's, mine; not Bob's. A Bob cannot be blamed for not taking food that is not there.
- **Repair (town.py, for everybody, nothing for Bob):** a grown-up who holds bread and has no errand carries it home into the cupboard; who is very hungry with bread in the hand eats it; somebody with a crop in the hand may go shopping (he sells it there first, as the errand already meant). That tired parents fall asleep because of a child who calls all night stays: that is a real consequence.
- **New check (number 6):** is there food in his family's cupboard, is there a plate on the table from 8 on, do the other families have food, how long does a grown-up carry bread about. And every life now records the plates on the table at every step.
- **Towns 101 to 104 are not counted** (101 to 103 whole, 104 in part). The first look starts again with **12 new towns, 113 to 124**, new Bobs (68,000,113 to 68,000,124), the same five lives, the same five questions, the same lines. The guesses stay as they were written; I have now seen four spoiled towns, so they are no longer blind, and I do not change them.
- **One thing is added beside question 5** (told, without a line): between 8 and 12, the share of his free time at home with a plate on the table, and how many plates he took.
- **All six checks passed in the repaired town** (15:41): dice in towns 5 and 6 have food at home .98 to 1.00 of the time in every year and a plate on the table .64 to 1.00 of the time from 8 on; other families .996 to .998; the walker with his body lives 24 years in town 5 without falling once and takes 24 to 37 plates a year.

## What came out (towns 113 to 124, 31 December 2026, one count; a look, not a test)
The world was sound this time: food in his family's cupboard .90 to 1.00 of the time in every three years of every life, in Bob's homes a plate on the table .84 to 1.00 of his free time at home between 8 and 12 (for the walker, who takes them, .44 to .95).

**All five answers are no.** (mean of 12 towns; bob minus never-learning; bob minus dice)
1. Near her: .774; +.040 [-.040, +.121]; -.004 [-.061, +.050]. No.
2. Day and night: -.033; -.039 [-.073, +.002]; -.033 [-.053, -.012]. No (against dice the wrong way round).
3. To school by himself: .001 of the school hours. No.
4. Understands the call: against silence -.08 steps [-.62, +.33], against strange sounds +.10 [-.04, +.35]. No.
5. Feeds himself: bought nothing, earned nothing, falls 10.2 times a year (never-learning 10.9, dice 10.0, scripted child .1, the walker with his body .2). No.
Also told: until 18 he falls 4.3 times a year, the never-learning 7.8, dice 4.1. He is better off than one who never learns, not better than one who moves by chance. From about 13 on he, dice and the never-learning live in the clinic: the town fetches a child home only until 12.
Guesses were 50, 40, 12, 22, 7: five times no.

## Inside him (looked at afterwards, no line was written for it: hints). `studies/C3/knows.py`, `choice.py`, `look_*.py`
The creator asked: does his brain get better over the years, and is the trouble his memory?
- **He learns what bread is, by himself, and it grows with the years.** What his brain expects a bite to do to his hunger with bread in the hand (really -.349), on moments he has not lived yet, mean of 12 towns: at 3 -.04, at 4 -.11, at 5 -.16, at 6 -.20, at 8 -.27, at 11 -.29. With an empty hand about -.04 (really 0). Of the other eleven moves with bread in the hand he expects next to nothing (at 8: +.01 to -.06). First seen in towns 113 to 115, then the same in the nine others.
- **He does not forget it:** at 24, after about ten years with hardly any bread, -.29 (.15 to .38).
- **He came to bite when hungry and to keep the bread when not:** at 8 to 13, of 100 moments with bread: hungry 7 to 26, not hungry 1 to 4 (12 of 12 towns); at 3 to 5 there is little difference.
- **But he does not do what he knows.** At 8 the bite is by far the best single move to him (relief 2.1, the others -.2 to .5), yet hungry with bread he bites in about 16 of 100 moments.
- **Why not (two lives lived again, and his plans worked out for 12):** not curiosity: without its pull he would bite in 32 to 42 of 100 instead of 29 to 39 (towns 113 and 115, at 7 to 9). Two other things: (a) **waiting looks better to him afterwards**, in 12 of 12 towns: what he expects to come after any other move is higher than after the bite by .4 to 1.2, as if the bread would still be there to be eaten; (b) looking ONE move ahead the bite would win in 73 of 100 moments, looking THREE ahead as he does, in 33: the further he imagines, the more often a mistaken guess wins.
- **The plate he never understood.** Between 8 and 13 he took 202 plates in 12 towns, dice 380. In front of a laid table he reaches out in 1 to 9 of 100 moments. At 13 his brain expects of "take, then bite" there no more than elsewhere (-.05 and -.05, really -.35).
So it is two different lacks: the common thing (bread, about 25 times a year) is learned and kept but not done; the rare thing two moves away (the plate) is not learned at all.

## His cells and his wiring over the life (`count.py brain`, 12 towns; .5 = nothing, 1 = perfectly)
Read by a straight line from: his 24 cells | the echo (the brain he was born with, fed the same life) | what he senses at that moment.
- A word he has often heard: 0 to 3 .79 | .81 | .89; 3 to 8 .91 | .87 | .95; 8 to 18 .98 | .92 | .99; 18 to 24 .99 | .91 | .99. His cells pull away from the echo with the years (+.05, +.06, +.08, all above 0 with 95 of 100), but hold no more than his ears tell him at that moment.
- In the house of his family: 3 to 8 .80 | .75 | .79; 8 to 18 .86 | .80 | .84: above the echo, not clearly above his senses.
- Mother near: .63, .66, .72, never above the echo and below his senses. Night: everything near 1.
- **What comes (fed or eating within 30 steps):** 0 to 3 .53 | .53 | .51; 3 to 8 .60 | .61 | .63; 8 to 18 .67 | .64 | .66 (above the echo by .026 [+.004, +.049], not above his senses). No (guess 45).
- **So nothing counts as learned into the cells by the line written before** (above the echo AND above his senses); where a difference is above 0 for both (night, 18 to 24) it is .002 and means nothing. He gets better at holding what he hears, not at knowing more than he senses.
- **The wiring never comes to rest.** Moved in each year, as a share of its size at birth: the cells' own wires .17 in the first year, then .09 to .12 to the end; the picture of the world 1.26, then .72 to .91; the guess of what comes after 1.6 to 1.95 every year. At 18, when his life changes, only the entrance from the senses moves again (.10, then .17, then .12); the rest does not (guess 35: at best a small part).

## Correction, 31 December 2026, 17:12: "he does not do what he knows" is wrong. It is the food he never gets
(`studies/C3/look_real.py`, `look_falls.py`, `look_plate2.py`; made after the council asked for what waiting really costs. Looks, hints.)
The section "Inside him" counted moments, not breads: 16 bites in 100 hungry moments with bread sounds like a man who does not eat. Counted by bread, 3 to 13, 12 towns:
- **He eats 97 of 100 breads he holds when hungry**, in the middle after 2.5 steps (5 town minutes). Waiting costs him almost nothing. So he does act on what he knows. (His imagined ways do promise too much: about 3.3 in the moments he does not bite, 1.6 came. That is true, and here it does no harm.)
- **Bread is not in his hand when he falls.** All his falls come from hunger; in the 200 steps before a fall he had bread in only 5 of 100 cases, and in his very hungry free time in 3 of 100 moments.
- **The food stands beside him.** Half of his very hungry free time (52 of 100) he is at home while a plate stands on the table. He faces the table in 4 of 100 of those moments and reaches out in 2 or 3 of 100 of those.
- So of the two lacks named above only the second is left: **the plate.** Two moves (reach, then bite), and rare: at 8 to 13 about 2 plates are among the last 5,000 moments he can relive, against about 13 meals. Whether that rareness is the cause is not shown.
- The copy that imagines one step ahead, asked of the creator at 17:05, rested on the wrong reading. The question is taken back; it is not built.

**Council (ChatGPT, Gemini; opinions, not sign-off; DeepSeek and Grok not reachable).** Both were given the wrong reading and both found it plausible. ChatGPT: "plausible, but not established", waiting might cost little, so measure what really comes; and he may lack the ability to get bread in the first place (60 of 100 that the one-step copy falls less). Gemini: the reading is right; proved wrong if the copy bites more and still falls as often, because getting food is the real lack (45 to 55 of 100). The measurement they asked for is what overturned the reading.

17:15, `look_see.py`, four towns: he could know it. When he faces the table without bread, his senses tell a laid table from an empty one perfectly (1.00 in all four), by the smell of food; his eyes see only the table. So the plate is there for him, and he does not find it.
