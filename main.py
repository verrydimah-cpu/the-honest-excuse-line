#!/usr/bin/env python3
"""The honest excuse: one line, chosen by an internal pairwise tournament.

Brief: the excuse a person gives their boss for missing a deadline --
honest in a way slightly too honest to be safe, funny rather than a
complaint, a recognisable working week, and it would actually get
someone off the hook. Judging is pairwise: funny first, then honest,
then recognisable.

Candidate pool (20 distinct angles):
 1. I thought it would take two hours on Monday, but it took much
    longer and I only realised on Thursday, so sorry it's late.
    (calendar math / underestimated the job)
 2. The meeting to discuss the deadline took the last hour before the
    deadline, so technically we all attended its funeral.
    (meeting ate the day)
 3. I marked it 80% done on Wednesday, then learned the last 20% was
    the actual job wearing a trench coat. ('done' meant 80%)
 4. I wasn't blocked, I was avoiding the one unclear sentence in the
    brief, hoping it would clarify itself by Thursday. It did not.
    (avoidance, hoping for clarity)
 5. I did the work twice: first confidently on the wrong file, then
    correctly at a speed that suggested panic, because it was.
    (wrong version)
 6. I treated 'by Friday' as a mood rather than a date until Thursday
    evening, when it became very much a date. (deadline denial)
 7. I started on time; I just spent the first two days fixing the
    thing I broke while starting. (underestimated own code)
 8. My alarm did go off; I negotiated with it like it was a
    performance review and lost. (slept)
 9. I opened the file every morning this week, which I now realise
    was research into how long I could avoid opening it properly.
    (staring at the file)
10. I was waiting on a reply I didn't actually need, because asking
    felt like progress and starting felt like work. (fake blocker)
11. I cleared every urgent little thing first, so the important
    thing got my full attention at 4:55 on Friday. (wrong priority)
12. I spent an hour making the document beautiful, which was a
    lovely way to not finish the document. (perfectionism)
13. The task had a prerequisite, and the prerequisite had a
    prerequisite, and by Wednesday I was doing archaeology.
    (hidden dependencies)
14. My phone buzzed once on Tuesday and somehow it is now Friday
    and I know a lot about submarine cables. (phone rabbit hole)
15. I estimated in focused hours, then lived the week in meeting
    hours, and the exchange rate was brutal. (estimation units)
16. I renamed the file fourteen times; the work inside it stayed
    exactly as unfinished, but very well labelled. (busywork)
17. I kept saying 'nearly there' because 'I have not started the
    hard part' felt like a team morale issue. (status-report honesty)
18. Lunch was meant to be thirty minutes; the afternoon after it
    never really came back from lunch. (post-lunch slump)
19. I read 'next Friday' in the most generous possible way, and I
    would like to apologise to everyone who read it normally.
    (calendar misreading)
20. My brain clocked out at four every day this week; my body stayed
    at the desk out of loyalty. (energy, not effort)

Tournament reasoning (funny > honest > recognisable, plus: must get
the speaker off the hook, so it cannot mainly blame the boss, sound
like a complaint, or confess something sackable):
- Early exits: 8 (sleep), 14 (phone) and 18 (lunch) are honest but
  confess negligence with no charm to soften it -- funny, yet they
  would not get anyone off the hook. 20 is recognisable but reads as
  a complaint about workload. 12 and 16 are funny busywork gags but
  admit deliberate displacement activity. 19 is a neat misreading
  joke, but it makes the speaker sound careless about dates, which
  is the one thing a deadline excuse cannot afford.
- Middle round: 2 (meeting funeral) is the funniest single image,
  but it points at the boss's own meeting, so it risks sounding like
  blame. 10 and 17 are painfully honest and recognisable, but the
  laugh is wry rather than big, and both admit to faking progress.
  5, 7 and 13 all nail hidden-work honesty; 13's archaeology is
  vivid, but the week never appears in it. 6 has a great turn
  ('mood rather than a date') yet admits ignoring the deadline,
  which is honest past the point of safety. 9, 11 and 15 are
  recognisable to anyone with a calendar, but each is one beat
  short of a punchline. 4 is the most honest line in the pool and
  very recognisable, but avoidance is a harder sell to a boss than
  underestimation.
- Final: 3 vs 1. Candidate 3 (the trench coat) has the best visual
  gag and '80% done' is universally recognised. Candidate 1's angle
  -- Monday optimism colliding with Thursday reality -- is the most
  recognisable working week of all, it owns the mistake without
  blaming anyone else, and underestimating a job is the safest true
  confession there is: every boss has done it, so it disarms rather
  than incriminates. Funny first is close, honest and recognisable
  both go to 1, and only 1 clearly gets the speaker off the hook.
  Winner: candidate 1, sharpened in two revision passes from its
  plain first wording into the Monday/Thursday/Friday arc below.
"""

import os

LINE = (
    "Monday-me called it a two-hour job; Thursday-me found six more "
    "hours hiding inside it, and Friday-me is here to apologize for both."
)


def main() -> None:
    print(LINE)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
