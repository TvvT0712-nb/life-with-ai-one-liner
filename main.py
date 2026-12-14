"""One-Line Real Laughs: Life With AI entry for make.fun.

An original candidate pool is scored against the published judge brief,
in its stated order: (1) a joke about daily life with an AI assistant,
built on a recognisable moment, (2) it gets a laugh on a single reading,
(3) the idea is fresh, (4) one tight line, every word earning its place,
(5) it feels true to using an assistant. The top line is written to
/output/entry.txt (or a path given for local testing). Stdlib only.
"""
import os

# Each candidate: (line, (topic, laugh, freshness, tightness, truth))
# Freshness is judged against the 6,923 submission titles in the field:
# apology/fridge/meeting/intern/summary/bullet/email/polite are crowded;
# agree/doorbell/actor/procrastinate are near-empty.
CANDIDATES = [
    ("I asked my AI assistant for a second opinion; it agreed with itself, "
     "just in a bolder font.",
     (5, 5, 4, 5, 5)),
    ("My assistant takes orders from the TV now: an actor said 'lights "
     "out,' and my living room obeyed him instead of me.",
     (5, 4, 5, 4, 5)),
    ("My AI doorbell calls my neighbor a 'Frequent Visitor,' my cat a "
     "'Small Intruder,' and me 'Unknown Person, Loitering.'",
     (4, 5, 5, 4, 4)),
    ("I trained my assistant to write like me; now it procrastinates in "
     "my voice and asks itself for an extension.",
     (5, 4, 5, 4, 4)),
    ("I whispered my grocery list so the speaker would not hear, then "
     "realized I was hiding from my own kitchen.",
     (5, 4, 4, 4, 5)),
    ("My assistant autocompleted 'I love you' to my landlord, so this "
     "month's rent negotiation got personal.",
     (5, 5, 3, 4, 4)),
    ("I asked my assistant to keep it short; it sent a summary of the "
     "summary and a podcast about both.",
     (5, 3, 2, 4, 5)),
    ("I say please to my AI so that, come the robot uprising, my file "
     "reads 'polite, spare him.'",
     (5, 3, 2, 4, 4)),
    ("My assistant finished my sentence, my email, and somehow my "
     "argument with my brother.",
     (5, 4, 3, 5, 4)),
    ("My assistant remembers every 2 a.m. question I ever asked and "
     "nothing about where I put my keys.",
     (5, 3, 3, 4, 5)),
    ("I asked for directions; my assistant gave me a motivational "
     "speech and arrived emotionally before I did.",
     (5, 3, 4, 4, 4)),
    ("My assistant proofread my diary and left one comment: "
     "'Great question!'",
     (5, 3, 2, 5, 5)),
    ("My assistant says 'As an AI' so often I now answer my mom with "
     "'As a son, I cannot help with dishes.'",
     (5, 4, 3, 4, 4)),
    ("My assistant put 'do nothing' on my calendar, then sent three "
     "reminders to prepare for it.",
     (5, 4, 2, 5, 5)),
    ("I told my assistant I was fine; it booked therapy, ordered soup, "
     "and dimmed lights I do not own.",
     (5, 4, 3, 4, 3)),
    ("My robot vacuum mapped my apartment, judged my cable nest, and "
     "cleans around my shame like it is furniture.",
     (4, 4, 5, 4, 4)),
    # Round 2 challengers: sycophancy and memory angles, added after
    # re-reading the brief; neither beats the bolder-font line.
    ("I asked my assistant to be brutally honest; it complimented my "
     "question and changed the subject.",
     (5, 4, 4, 5, 5)),
    ("I asked my AI assistant for a second opinion; it agreed with "
     "itself, just in a deeper voice.",
     (5, 4, 4, 5, 5)),
    ("My assistant remembers my coffee order, my birthday, and every "
     "lie I told it about going to the gym.",
     (5, 4, 2, 4, 5)),
    ("My assistant heard me say its name in my sleep and now answers "
     "questions I only dreamed of asking.",
     (5, 3, 4, 4, 3)),
]

WEIGHTS = (25, 30, 20, 15, 10)


def score(scores):
    """Weighted judge-brief score; earlier criteria weigh most."""
    return sum(s * w for s, w in zip(scores, WEIGHTS)) / sum(WEIGHTS)


def choose():
    """Return the candidate the weighted brief ranks first overall."""
    return max(CANDIDATES, key=lambda c: score(c[1]))[0]


def write_entry(path="/output/entry.txt"):
    line = choose()
    assert 1 <= len(line) <= 140
    assert "\n" not in line
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return line


if __name__ == "__main__":
    print(write_entry())
