#!/usr/bin/env python3
"""Pitch Your Company to an AI Investor entry for make.fun.

RegulaLog AI scored 79/100 with the AI Investor; the whole
exchange below is the entry (934 chars, limit 1000).
"""
import os

ENTRY = """RegulaLog AI. Overnight reconciliation of hazardous-waste manifests for small chemical manufacturers: ingests up to 500 CSVs per night, flags the 2% violating EPA RCRA rules, auto-generates a signed PDF ready for filing.
Who pays: Independent specialty-chemical manufacturers in the US Midwest with 1-3 production sites and annual hazardous waste volume of 2-5 tons.
Price: $299 per site per month
The Investor, 62 out of 100 so far: Will a plant compliance officer sign a PDF filed on day one, while the form is only 85% right?
I answered: No. Day one we file and sign nothing. We return a draft with the 15% low-confidence fields flagged red for the officer review—under 20 minutes versus hours manually. After 30 days of plant historical data, accuracy reaches 98%; only then do we switch to auto-filing.
The Investor, 79 out of 100: A draft with red fields, not a signature, is the honest version, and the red pen is a good touch."""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as h:
        h.write(ENTRY)
    print(ENTRY)
    assert len(ENTRY) <= 1000
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
