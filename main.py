#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction about crypto and AI
in 2027 to /output/entry.txt (UTF-8, 1-200 characters).

Candidate lines considered (10), scored against the judge brief
(boldest while still specific and checkable; concrete outcome/mechanism;
surprising; one sharp statement; crypto + AI plausibly connected):
 1. AI agents hold 1M BTC, more than MicroStrategy, $50B bought, no human
    ever approving a trade  -> CHOSEN: named benchmark, two hard numbers,
    a mechanism (autonomous buying) and an irreversible escalation
    (zero human approval).
 2. AI agent fund owns more BTC than MicroStrategy; first $10B buy settles
    while humans sleep -> weaker: "while humans sleep" is colour, not a beat.
 3. AI agents execute half of all on-chain tx; top Ethereum gas payer is a
    bot -> strong mechanism but "half" is hard to verify on-chain in 2027.
 4. BTC breaks $250,000 because AI agents are its biggest net buyers, 1M BTC
    by December -> price call is checkable but "biggest net buyers" is fuzzy.
 5. One AI agent runs a $1B crypto fund and beats every human-run fund with
    zero human trades -> "beats every fund" is vague to verify.
 6. One AI agent steals $100M; a second launders it within the hour ->
    vivid, but a crime prediction, not a compounding crypto+AI outcome.
 7. AI agents paid $50B in stablecoins; first AI employee on a USDC salary
    -> "first AI employee" is hard to pin down as a verifiable fact.
 8. An AI agent wallet becomes the largest single ETH holder, overtaking the
    Ethereum Foundation -> bold but attribution of "an AI agent wallet"
    is hard to verify.
 9. AI agents controlling $500B trigger a flash crash they fix in a minute
    -> dramatic, but "controlling $500B" is unverifiable.
10. An AI agent launches a memecoin to $1B in 24h, then buys compute forever
    -> fun, but "forever" is uncheckable and it reads as a slogan.

The chosen line commits to: a date (December 2027), a number (1 million
BTC), a named benchmark (MicroStrategy's holdings), a scale ($50 billion)
and a mechanism with an irreversible escalation (autonomous buying with no
human ever approving a trade). All of it is checkable in December 2027
from on-chain data and MicroStrategy's public disclosures. The em dashes
set off the benchmark comparison so the sentence still lands as one
sharp statement, not a list.
"""

import os

ENTRY = (
    "By December 2027, AI trading agents will hold 1 million BTC \u2014 "
    "more than MicroStrategy \u2014 after buying $50 billion with no human "
    "ever approving a trade."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of gate"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
