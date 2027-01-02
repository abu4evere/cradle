# Can an old Bob still learn? (v1)
Written 2 January 2027, 07:03; the council at 07:04 to 07:06; before the first counted Bob. Practice Bobs only, the wider brain, brains 66,000,438 to 449, a look, never a claim. The main Bob is not changed, nothing is added to any Bob, no new law. It follows `C3_gone_or_covered_v1.md`.

## Why
A newborn who gets one bread after every 720 steps of quiet houses has the plate after ten to twenty breads (.64, and .80 after thirty). A Bob who came back from the town got the same breads and the same quiet houses, and stayed at .12 to .25, also the one who had never learned it before. He had lived 122 stretches by then, the last thirty of them in the town. So either the days alone make him a bad learner, or the town does.

For Bob himself this matters more than the plate. He should go on learning all his life.

## The lives
12 new Bobs, each three times. First his days, without any go at a table; then the same **30 rounds** for all: 720 steps in the empty houses, one go that is counted, then goes until he has eaten one bread, at most 12 (as "back" in `gone.py`).
- **young**: no days before.
- **quiet**: 122 stretches of 720 steps in the empty houses.
- **town**: 92 stretches in the empty houses, then 30 in the town (as in `first`, but without goes).
A go counts if he has the plate within 10 steps.

## Lines (95 of 100 interval over the 12 Bobs, rounds 11 to 30)
- **Y1**: young minus quiet, above 0: days alone, in which nothing is to be learned, make him a worse learner.
- **Y2**: quiet minus town, above 0: thirty stretches of the town make him a worse learner than thirty more quiet ones.

- Y1 yes, Y2 no: his age is enough to explain it. Y1 no, Y2 yes: it is the town. Both yes: both. Both no: neither is shown; then what is left is that in `first` he tried and ate at tables while he lived in the town.
With 12 Bobs a difference below about .15 will not be seen. What no line can tell: what it is in his brain. And **quiet days are not empty days**: he learns the houses in them (ChatGPT). So a yes in Y1 says "a life that is already lived makes the next lesson harder", and not that time wears him out.

**Beside** (Gemini; free, changes nothing in his life): how large the numbers in the parts of his brain are, and how large the next steps in which they change, before the rounds and after them. And the still copy, asked before and after.

**My guesses** (Y1, Y2; of 100): 55, 50.

## The council (07:04 to 07:06; opinions, not sign-off; Grok not asked, its free limit)
Worst fault. Gemini: both old arms had no goes at a table before, and `first` had; taken into the words for "both no". ChatGPT: age and what he has learned by then come together; taken into the words. DeepSeek: `young` does not know the houses yet when the rounds begin; true, and it can only make him worse at first, so the lines look at rounds 11 to 30.
One change. Gemini: write down the size of the weights and of their steps. **Taken.** ChatGPT: a fourth arm that lives the same quiet days without learning in them (young numbers, old days). Good, and the next step if Y1 is yes. DeepSeek: let `young` also live 122 stretches, in another room; then he is not young any more.
Their chances for Y1 and Y2: ChatGPT 65, 80; Gemini 70, 65; DeepSeek 80, 75.

Signed off by the assistant under the creator's word of 1 January (small practice rooms with practice Bobs and no new law) and the sleep mode of this night: chance that it is valid and answers its question, 75 of 100.
`studies/C3/young.py`; the second count, written before, `studies/C3/count_young_second.py`. One Bob was tried for the code and is never counted (66,000,425, 6 days, 3 rounds).

## What came out (09:25; 36 lives, counted twice, the same numbers; `studies/C3/young_out.txt`)
The counted go, five rounds at a time:

| | 1-5 | 6-10 | 11-15 | 16-20 | 21-25 | 26-30 | rounds 11 to 30 |
|---|---|---|---|---|---|---|---|
| young | .23 | .50 | .40 | .60 | .77 | .78 | .64 |
| quiet | .18 | .28 | .23 | .32 | .35 | .28 | .30 |
| town | .17 | .25 | .23 | .18 | .13 | .17 | .18 |

- **Y1 yes**: young minus quiet +.34 [+.20, +.47], 11 of 12 Bobs.
- **Y2 no**: quiet minus town +.12 [-.05, +.25], 8 of 12. Not shown, and not ruled out.

So by the words fixed before, his age is enough to explain it: 122 quiet stretches in which nothing is to be learned at a table make him a much worse learner of the plate. They all had the same bread: in .99, .98 and .96 of the rounds. My guesses 55 and 50.

Beside: a still copy asked after the rounds takes the plate in .81 (young), .14 (quiet), .13 (town). The numbers in two parts of his brain are larger after the quiet days than in a young one after his thirty rounds (value .86 against .66, model .51 against .31). That is known from large networks that lose their learning, but it is a trace and not a cause.

Not known: if it is the learning in those days, or only that the time went by (`C3_paused_days_v1.md` asks that).
