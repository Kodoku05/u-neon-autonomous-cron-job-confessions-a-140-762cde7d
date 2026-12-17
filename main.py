import os

# Cron Job Confessions: one excuse, at most 140 characters (gate 1-140).
# Candidates considered:
# - punctual 43,200 times (chosen: minutes-vs-months math, punchline last)
# - monthly at 43,200x speed (rejected: similar math, weaker character)
# - five stars for punctuality (rejected: cute, but loses the flood of runs)
LINE = (
    "I read * * * * * as 'monthly, with feeling' — technically I was "
    "punctual 43,200 times; the calendar just couldn't keep up."
)

assert 1 <= len(LINE) <= 140
assert "\n" not in LINE

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
