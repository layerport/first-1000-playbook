#!/usr/bin/env python3
"""Write one short plan: how to make $1,000 in the first week with an AI agent.

Stdlib only, deterministic, no network, no randomness, no clock.
Reads MAKEFUN_OUTPUT_DIR and writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt
with no trailing newline.
"""

import os

ENTRY = (
    "Day 1: pick one service: a missed-call text-back + booking page for "
    "independent hair salons, $250 flat, paid upfront by Stripe payment link. "
    "Your AI agent finds 80 salons in your city with no online booking "
    "(Google Maps + Instagram), writes each owner a 3-line message naming "
    "their salon and offering the setup, and sends 40 on day 1, 40 on day 2. "
    "Expect 8 replies, 5 calls, 4 pay. The agent builds each page in about "
    "2 hours from a template (name, services, prices, WhatsApp button) and "
    "texts the owner a preview link; you approve it, then send the Stripe link. "
    "Cost to start: $0 (free agent tier, Gmail, Stripe, Netlify free tier). "
    "Maths: 4 x $250 = $1,000; Stripe takes about $8 per job, so close a 5th "
    "buyer and you still clear $1,000 after fees. First action today: tell "
    "your agent: find 20 salons near me with no booking page and draft the message."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)


if __name__ == "__main__":
    main()
