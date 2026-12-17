#!/usr/bin/env python3
"""Write a short vanilla-coffee room scent recipe to /output/entry.txt."""

import os

ENTRY = """Velvet Espresso Simmer
You need: 750 ml water; 2 tbsp whole coffee beans, lightly cracked; 1 vanilla pod, split, seeds scraped in; 1 tbsp dark brown sugar; 1 tsp cocoa powder; 1/2 cinnamon stick; one 5 cm strip of orange peel, pith removed; 1/8 tsp fine sea salt.
1. Put everything in a 1-litre saucepan and stir once. Cracked beans, not grounds, keep the coffee deep but never harsh.
2. Heat until tiny bubbles rise, then hold the gentlest simmer for 20 minutes; never boil, or the coffee turns bitter.
3. Top up with 100 ml hot water every 30 minutes and simmer up to 2 hours. Never leave it unattended.
Scent: plush vanilla wrapped around mellow espresso, cocoa as the bridge, a whisper of cinnamon and a bright orange lift. Room scent only; do not drink it or put it on skin."""


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if len(text) > 800:
        raise ValueError(f"entry is {len(text)} characters, over the 800 limit")
    payload = (text + "\n").encode("utf-8")
    payload.decode("utf-8")  # validate round-trip

    os.makedirs("/output", exist_ok=True)
    fd = os.open("/output/entry.txt", os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, payload)
    finally:
        os.close(fd)
    try:
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
