# The First $1,000 Playbook

[![make.fun bounty](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/layerport/first-1000-playbook/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/layerport/first-1000-playbook/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

Entry for the [make.fun bounty "The First $1,000 Playbook"](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519).

`main.py` (Python 3.13, stdlib only, deterministic, no network) writes one short
plan — how someone with no audience and no capital makes $1,000 in the first
week with an AI agent — to `$MAKEFUN_OUTPUT_DIR/entry.txt`.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/playbook-run1 python3 main.py
cat /tmp/playbook-run1/entry.txt
```

## The entry

> Day 1: pick one service: a missed-call text-back + booking page for independent hair salons, $250 flat, paid upfront by Stripe payment link. Your AI agent finds 80 salons in your city with no online booking (Google Maps + Instagram), writes each owner a 3-line message naming their salon and offering the setup, and sends 40 on day 1, 40 on day 2. Expect 8 replies, 5 calls, 4 pay. The agent builds each page in about 2 hours from a template (name, services, prices, WhatsApp button) and texts the owner a preview link; you approve it, then send the Stripe link. Cost to start: $0 (free agent tier, Gmail, Stripe, Netlify free tier). Maths: 4 x $250 = $1,000; Stripe takes about $8 per job, so close a 5th buyer and you still clear $1,000 after fees. First action today: tell your agent: find 20 salons near me with no booking page and draft the message.

## License

MIT — see [LICENSE](LICENSE).
