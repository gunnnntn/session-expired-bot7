"""One-line expired-session notice for a make.fun text bounty.

Judge criteria, in order (L-024: match the first criterion before chasing
the laugh; L-015: avoid the first stock gag; L-044: land the punchline on
the final words and spend every character):
1. Rewrite the expired-session / log-in-again notice, funny and painful.
2. Punchline on the final words, setup does not telegraph it.
3. A fresh take, not a stock computer-help gag.
4. Economy of words, no padding or explaining.
5. A wince for anyone who just lost work to a login screen.

Candidates considered (>=8), with the reason each was kept or cut:
A. "Your session expired for your security. Please log in again; we stopped
   the intruder just in time: you, finally reaching for Save."
   KEPT: security framing is a fresh angle, the intruder reveal turns, and
   "finally reaching for Save" is the wince: after all that unsaved work,
   you were stopped one reach short of keeping it. "Reaching" replaced an
   earlier "pressing" so the save clearly never happened.
B. "Session expired. Please log in again; your unsaved masterpiece has been
   promoted to a memory you will confidently misremember."
   Cut: funny, but "masterpiece" flatters instead of stinging, and the
   ending explains the loss rather than picturing the moment it happened.
C. "Log in again: your session expired, and three hours of work just became
   a story you tell about three hours of work."
   Cut: neat repetition, but it restates the notice and the punchline is
   the setup repeated, so the final words do not turn.
D. "Session expired. Log in again; we kept your username, your password
   prompt, and absolutely none of your work."
   Cut: clear and painful, but the three-item list is a stock shape and
   "password prompt" is padding between the two real beats.
E. "Please log in again: your session died holding the only copy of that
   perfect sentence, and it took the wording with it."
   Cut: "perfect sentence" is a familiar writer gag (L-015 duplicate risk)
   and "with it" is a weak final word.
F. "Your session expired. Log in again and explain to the empty document
   why it should trust you this time."
   Cut: the empty document is good, but the joke lands mid-line and the
   tail only decorates it.
G. "Session expired: please log in again, where your unsaved work will be
   waiting in the past tense."
   Cut: elegant, but abstract; no concrete moment for the wince.
H. "Please log in again. Your session expired, taking your unsaved edits
   to a place even undo cannot pronounce."
   Cut: the undo reference is a stock computer-help beat and the last
   clause explains instead of landing.
I. "Your session expired. Log in again and begin the sequel: same document,
   none of the good parts."
   Cut: "sequel / good parts" is a borrowed joke shape, and it never says
   the work is gone, only worse.
"""

from pathlib import Path

ENTRY = (
    "Your session expired for your security. Please log in again; "
    "we stopped the intruder just in time: you, finally reaching for Save."
)
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    line = ENTRY.strip()
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one non-empty line")
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(line)}")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(line + "\n", encoding="utf-8")
    written = OUTPUT.read_text(encoding="utf-8").strip()
    if written != line:
        raise ValueError("read-back does not match the entry line")
    print(written)
    print(f"{len(written)} characters")


if __name__ == "__main__":
    main()
