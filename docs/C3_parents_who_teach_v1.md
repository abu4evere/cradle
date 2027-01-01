# C3, second look: parents who teach, and a town that eats where one can see it
Written 31 December 2026 before the first counted life. The creator's yes to visible eating ("Yes") and their wish: "at beginning their parents should take [care] of Bob with everything i mean they should try to teach Bob some certain things". How to do it was left to the assistant. The main Bob is not changed; everything lives in Cradle.

## Why
First look (towns 113 to 124): Bob falls from hunger as often as a body moved by dice, because he never finds out that the table feeds him. He eats 97 of 100 breads he holds, but at home, very hungry, beside a laid table, he almost never reaches. There was nothing to watch: grown-ups ate straight out of the cupboard, unseen. The council (`council_watching_others_2026-12-31.md`): watching alone will hardly do it.

## What changes in the town (for everybody; Bob's brain, senses and body are the same)
**Seen** (`table="seen"`): whoever eats takes the bread into the hand, holds it for 3 steps (6 minutes) and bites.
**Taught** (`lessons=True`, and eating is seen): parents teach their children, all children alike.
1. *The family table.* Morning, evening, and at noon when there is no school, a parent lays the plates (from age 3, not 8) and calls each child by its name. It waits 10 steps. Whoever is between 1 and 12, at home and has not come by itself is led to the table by the hand, turned towards it and let go. The parent stays, eats there if it is hungry, waits 12 steps, says "good" to a child that took its bread. Only then do those under 8 get bread from a hand, as in every town. A child that comes by itself is not led: the help ends by itself, and at 12 for all.
2. *The bed.* Until 12 (not 6) a child that is not in bed at 20:00 is led there; one that fell asleep on the floor is carried.
3. *The names of things.* A parent talking to a child under 8 names what the child holds or has before its eyes (table, bed, cupboard, ball, food).
4. The meal comes before play, and nobody plays at night.
**Nobody moves his hand, nothing tells him what bread is, no praise is felt, nothing in the town knows who he is.** Words are sounds to him.

## The lives
Towns 125 to 136, to 14 years, brains 68,000,000 + town. Bob in five towns: **today**, **seen**, **ghost** (eaten unseen, but the same bread shows on the table for as long and is gone, in nobody's hand; people stand at the table as today), **placed** (added after the council, 3 of 3 asked for it: every child is led, turned and waited for exactly as in taught, but the parent eats unseen, names nothing and says no "good"), **taught**. Dice in today and taught (dice live the same in all towns that only look different). The frozen futures of THE CALL are left out.
**The exam:** at 3, 5, 8, 10, 12, 14 a frozen copy, alone in a strange house (and, apart, alone in his own), afternoon, hunger .5, empty hands, three plates on the table, 100 steps, 20 tries: does he get a plate into his hand? The walker who knows the way: 20 of 20, in at most 10 steps.

## Lines (95 of 100 interval over the 12 towns, pairs of the same town)
A. **He learns when he is taught:** exam in the strange house, mean of 12 and 14 years, taught minus today above 0 AND taught minus dice above 0.
B. **He learns by watching:** the same, seen minus today above 0 (and above dice); only then, seen minus ghost above 0 = from people and not from the bread.
C. **It carries his life:** from 12 to 14, when nobody leads him any more: falls a year, taught minus today below 0, AND below dice in the taught town.
D. **Is it more than being placed there?** Only if A is a yes: taught minus placed, same exam, above 0 = showing and naming add something; not above 0 = what helps is being brought to the table and tried by himself, and that is all we may say.
Also told, no line: exams at all ages and at home; plates he takes without having been led in the 30 steps before; how often bread is seen in a hand; school, night, nearness.
One look, new towns only. A yes is a hint until new towns repeat it. A no in A means: chances alone are not enough, even many.
Guesses (of 100): A 55, B 12, C 40, D 15. Council (18:43, opinions, not sign-off): ChatGPT 65, 20, 35; Gemini 55 to 65, 10 to 15, 35 to 45; DeepSeek 40, 10, 30.

## What this cannot say
A yes in A is learning by himself with help that arranges the chances (scaffolding), not learning by imitation. Taught differs from seen in several things at once (table, bed, names): a yes says the bundle works, not which part.

## The council on this design (31 December, 18:43; ChatGPT, Gemini, DeepSeek)
No meaning is written and Bob is not scripted (3 of 3); ChatGPT: call it teaching, not finding out unaided. All three: a yes in A could be only more practice from being placed at the table, so a placed-only town was added. DeepSeek: "good" said to a child that took its bread is a sign tied to reaching, take it out: it stays in taught (that is what parents do; a word relieves nothing in Bob) and is absent in placed.

## Checks before the first life (`checks_teach.py`, towns 5 and 6, never counted), all passed
a. Without the new laws the town is still the town of the first look, 5 years step by step. b. The exam leaves no trace: same life, same wires. c. The taught town does the same for a child of another name. d. Five towns, a body moved by dice: food at home .93 to 1.00; falls of the other children .10 to .17 a year, grown-ups .17 to .23 in all of them; bread comes into sight in somebody's hand 12 times a year today, 34 where eating is seen, 25 to 40 taught; bread in nobody's hand is there 51 to 54 steps a year in ghost only; plates taken by dice by 8: 15 and 41 today, 53 and 117 taught, 87 placed: being brought to the table helps even dice, so dice in the taught town are in every line. e. The walker passes every exam (20 of 20, at most 10 steps).
Families do not cook at every meal: parents are away, or asleep from tiredness; in the taught town in about two of three.
`count_teach.py` was written before the first life.

## Correction, 31 December, 19:54: a fault in the lessons, found before anything was counted
Four lives stopped with an error (Bob placed 127, 128, 129; dice taught 129). Cause: at the family table a child under 3 was fed from the cupboard even when it was empty and only plates were left, so the cupboard went below zero, and in the town's code a family below zero never runs out of bread. In check town 2 this happened to 3 families, in 2,234 steps of 14 years. Repaired: an empty cupboard means the small child is fed from the plates. New check f (`checks_teach.py`): no family below zero in 14 years, taught and placed (towns 2, 4, 5, 6); the old town is still unchanged (check a).
All lives in towns with lessons (Bob taught, Bob placed, dice taught) are lived again in the same towns, also the 23 that had finished, because other families in them may have had bread without end. The 23 are kept in `out_teach/before_fix_2026-12-31/`; no exam, fall or plate of any life had been looked at. Today, seen and ghost do not use the lessons and stay. Lines and guesses are the same.

## What came out (31 December 2026, 20:54; 84 lives, towns 125 to 136, none left out)
| | Bob today | Bob seen | Bob ghost | Bob placed | Bob taught | dice today | dice taught |
|---|---|---|---|---|---|---|---|
| exam in a strange house, 12 and 14 (plates of 1) | .000 | .004 | .002 | .002 | .002 | .196 | .196 |
| falls a year, 12 to 14 | 8.25 | 8.42 | 8.54 | 8.92 | 7.75 | 7.79 | 7.46 |
| plates a year taken without being led, 3 to 8 | .70 | .48 | .67 | 3.18 | 2.47 | 1.30 | 3.75 |
| the same, 12 to 14 | .96 | .88 | .25 | .71 | 1.38 | 1.29 | 1.42 |

- **A: no.** Taught minus today +.002 [.000, +.006]; taught minus dice -.194 [-.227, -.158].
- **B: no.** Seen minus today +.004 [.000, +.010]; seen minus dice -.192 [-.227, -.156]; seen minus ghost +.002 [-.004, +.008].
- **C: no.** Falls 12 to 14: taught minus today -.50 [-2.21, +1.25]; taught minus dice in the taught town +.29 [-1.25, +2.00].
- **D** is not asked, because A is a no.
- Second count, from the lists of tries and the step-by-step record instead of the yearly sums: the same exam shares and the same falls in all seven towns.

**What may be said.** Being brought to the table about ten times a year for nine years, shown, named and waited for gave him many more plates while he was led; when the help ended nothing of it was left that we can measure. While he was led he fell less often than today's Bob (.53 a year against .88 from 3 to 8, 2.19 against 3.52 from 8 to 12; no line was written for this), but dice fell less often too: the help fed the body.
**A limit of the exam.** The copy in the exam is frozen and nothing pulls him (no curiosity), so he can do worse than dice by repeating one move; the zeros say that his own plan does not lead him to a plate, not that he is worse than chance in life. In life itself (line C), with everything on, he is not different from dice.
Why, is looked at next (`look_exam.py`, a look afterwards, no line).
