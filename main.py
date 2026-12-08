#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins (make.fun).

Judge brief, in order: (1) tomorrow's BTC in one or two sentences with a
key catalyst and an exact invalidation; (2) invalidation is a concrete
price or checkable condition; (3) commits to one direction and one price
path, no hedging; (4) catalyst specific to the next 24h, named event/flow/
level with a mechanism; (5) one coherent thesis, no filler, no recap.

Price anchor (checked 2026-12-08 morning): BTC ~$47,150-47,800, rebounding
~19% from Saturday's $40,800 low after a ~20% slide; 24h range roughly
$45,850-$48,750. The weekend flush cleared leveraged longs, so Monday's
snapback is short-covering and dip buying -- a real 24h mechanism, not a
narrative.

Candidates scored against the brief:
1. Long to $50,000 on the flush + rebound, dead on an hourly close below
   $45,800 -- direction, mechanism, exact invalidation, two sentences.
   BEST.
2. Reclaims $50,000 as short-covering squeezes sellers, invalid below
   $45,800 -- same call but thinner: no flush, no evidence (weak on 4).
3. Short to $43,000, dead-cat bounce in a market down 46% this year, dead
   above $49,500 -- coherent, but the freshest evidence (19% rebound off a
   leverage flush) points the other way, so the thesis fights its own data.
4. Pushes to $50,000, $40,800 flush wiped leverage, 19% snapback is
   short-covering, invalidation a daily close under $45,800 -- near-twin
   of 1, but a daily close is slower and weaker as a check than an hourly
   close (weak on 2).
5. Tests $50,000, weekend flush + Monday rebound is dip buyers not a
   bounce, dies on an hourly close below $45,800 -- near-twin of 1 with a
   weaker verb ("tests" hedges the target; fails 3).

Revision 1: "cleared leveraged longs" became "wiped out leveraged longs" --
"cleared" is a report, "wiped out" is the violence of a flush, and the
call's whole thesis is that the flush was violent enough to matter.
Revision 2: "shows dip buyers" became "proves dip buyers" -- a call that
commits should use a verb that commits; "shows" hedges, "proves" stakes
the thesis on the rebound.
"""

LINE = (
    "BTC pushes toward $50,000 tomorrow: the weekend flush to $40,800 "
    "wiped out leveraged longs, and Monday's 19% rebound proves dip buyers, "
    "not sellers, are in charge. Dead on an hourly close below $45,800."
)


def main():
    import os

    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out = os.path.abspath(out)
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    if not LINE.strip():
        raise SystemExit("refusing to write an empty entry line")
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader reads the entry as a different user, so the output must
    # be world-readable; set 0644 explicitly so it holds under any umask.
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
