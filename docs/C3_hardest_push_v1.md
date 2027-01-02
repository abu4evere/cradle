# He learns less when nothing is new: does an old Bob stay a good learner? (v1)
Written 2 January 2027, 12:27, before the first counted life, with the creator's yes of this morning ("Yes you can": first the emptied memory, then a Bob who learns less when nothing is new; practice Bobs only). The main Bob and his engine are not touched. It follows `C3_empty_store_v1.md`: his store **and** the numbers of his brain make an old Bob a worse learner. This is about the numbers; the store is left alone.

## What is changed, and why this
In his code every push on a number is divided by how strong the pushes on it have been **lately**. So in quiet days, when his errors are tiny, the tiny pushes are blown up to steps of the usual size. His numbers never rest, although there is nothing to learn.

The change is one line: every push is divided by the strongest it has **ever** been in his life (known since 2018 as AMSGrad, Reddi and others; not ours). Small errors then make small steps, by themselves. Nobody tells him what is new, there is no threshold, and strength 0 is the Bob of today, number for number (checked).

It is not a claim of an invention: that this way of measuring pushes plays a part in learners that grow stiff has been said by others (Lyle and others 2023; Dohare and others 2024).

## The lives
24 new practice Bobs (66,000,451 to 474), each lives the same life three times: 122 stretches of 720 steps in the empty houses, learning all the time, then the 30 rounds of the bread lesson, as in `quiet`.
- **today**: as he is
- **hard**: with the change, from birth
- **slow**: as he is, but all his learning is slower all his life, by one fixed factor for each of three parts: his senses and recurrent core .759, his picture of what comes next .549, his scorer .049. So his numbers move as much in the quiet days as those of `hard`. The factors are measured on two trial Bobs who are never counted (66,000,450 and 66,000,475; `hard_trial_*.json`, `hard_rate.json`).

## Lines (95 of 100 interval over the 24 Bobs, rounds 11 to 30)
- **H1**: hard minus today, above 0: the change helps an old Bob to learn.
- **H2**: hard minus slow, above 0: and it is more than learning slowly all his life.
- H1 no: this cure does not work here, and it ends; no other strength is tried on these Bobs.
- H1 yes, H2 no: it may be nothing but slowness. Then that is what is said.

**Only if H1 is yes**, a second part with its own plan and 48 new Bobs asks for the price: does a young one learn as well with it, and does he keep as much of an old lesson? Without that it is not a cure, whatever H1 says.

**My guesses** (H1, H2; of 100): 65, 50. Because his store still fills with quiet days, I do not expect him to reach a young one (.64).

## The council (12:20 to 12:25; opinions, not sign-off)
Asked: this, or a gate that turns all his learning down by his surprise of the moment. ChatGPT, Gemini and DeepSeek all chose this one: the gate hangs on one largest surprise and can silence a change that matters. H1: 65, 65, 65. All three named the same false success: everything is only slower. That is why there is the arm `slow`. All three: 24 Bobs are too few to say "not worse by more than .10", take 48; taken for the second part. All three: leave the store alone in this test.
Our hand in it, they say: one very strong push early in his life makes a number careful for ever. True. It is a rule about how he learns, and it says nothing about what anything means. If it helps, birth and death should choose its strength, with 0 among the choices.
Grok was asked twice; its free limit was reached.

Signed off by the assistant under the creator's yes of this morning. Chance that it is valid and answers its question: 82 of 100.
`studies/C3/hard.py run`, `hard.py count`; the second count, written before: `studies/C3/count_hard_second.py`. The engine: `studies/C3/engine_hard/core.cpp` (what differs from the engine of Bob himself: `diff` shows it, about a dozen lines).

## Changed at 12:48, still before the first counted life
At first `slow` had one factor for the whole brain. The two trial Bobs showed that the change does not slow all parts alike: the scorer moves 20 times less, the picture of what comes next about half as much, the recurrent core three quarters as much. With one factor for all, `hard` and `slow` would have differed in which part is slow, and H2 would have said little. So each part has its own factor now. The lines and the guesses stay.

Seen in the two trial Bobs (a hint, two Bobs, not counted): with the change he is also a little less wrong about the next moment in the quiet houses (.0031 and .0023 in the last fifth of the days, against .0044 and .0029), although he moves his numbers less. And in all four lives this error grows during the quiet days. Nobody has looked into why.
