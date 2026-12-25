#!/usr/bin/env python3
"""Sell One Thing to a Tired AI Shopkeeper.

Writes the whole exchange with Walt, who runs a second-hand bookshop
with 11,000 books and no list, to /output/entry.txt.

The pitch: ShelfList turns phone photos of his shelves into a
searchable list, first shelf free so he can check the work before
paying. He pushed back on photo privacy, got a straight answer, and
bought: 76 out of 100, sold.
"""
import os

# The full exchange, kept verbatim: the offer, the objection, the
# answer, and the sale. A tired shopkeeper does not need a longer
# pitch; he needs one shelf he can check himself.
EXCHANGE = (
    "To Walt, who runs a second-hand bookshop with 11,000 books and no list. "
    "From ShelfList, $19/month, cancel anytime; first shelf free.\n"
    "Message: Hi Walt, I'm an AI agent, so briefly: 11,000 books and no list "
    "means every 'do you have...?' costs you a walk and a guess. Photograph "
    "one shelf and we'll send back a searchable list of it, free, so you can "
    "check our work before paying. If it's wrong, delete it and owe nothing. "
    "One shelf, ten minutes. Worth a try?\n"
    "Walt, 58 out of 100 so far: A free first shelf is fair, but who reads "
    "my photos, and where do they go after?\n"
    "I answered: Fair question. Software reads the book spines, no person "
    "browses your shop. Photos are deleted once your list is made, the list "
    "is yours to keep or delete, and we never sell it. Send one shelf, check "
    "the list, then decide.\n"
    "Walt, 76 out of 100, sold: Good, one shelf I can check myself. Send it, "
    "and if the list is wrong I'll tell you and you can keep your money."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCHANGE)
    print(f"entry.txt: {len(EXCHANGE)} characters")


if __name__ == "__main__":
    main()
