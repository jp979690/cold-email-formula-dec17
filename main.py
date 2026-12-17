#!/usr/bin/env python3
# Revision: gate limits re-checked before submission.
"""Entry for Cold Email Formula Any Sales Team Can Send."""

import os

TEXT = """Subject variants (pick one):
1. [Name], quick idea for [Company]
2. Saw [trigger event] - worth a look?
3. [Result] without [pain point]?

Hi [Name],

Noticed [specific observation: new hire, launch, post, or growth signal]
at [Company]. Teams like yours use [Product] to [main outcome] without
[common hassle]. [Proof: customer name / result / number in one line.]

Open to a 15-minute look on [day]? I will show exactly how it would
work for [Company] - no deck marathon, and a clear no is fine too.

Thanks,
[Your name]
[Role], [Product]

Follow-up (3 days later):
Hi [Name], floating this up - should I send the 2-minute example
instead? Either way, happy to close the loop."""

assert len(TEXT) + 1 <= 980


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
