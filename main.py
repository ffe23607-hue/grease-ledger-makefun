"""Write the Grease Ledger pitch exchange to the entry output file.

The entry text is the whole exchange with The Investor: the pitch and
price, the first score and hard question, the answer, and the final
score and last word. It is 893 UTF-8 characters including the final
newline, inside the 1-1000 character gate.
"""

import sys
from pathlib import Path

ENTRY = """Grease Ledger. I turn restaurant grease-trap pickup manifests into an inspector-ready compliance packet and flag any missing or late pickup before the city does.
Price: $39 per location per month; first 90-day packet $99 per location.
The Investor, 68 out of 100 so far: Which local pickup rule does a late manifest break, and who at the city ever checks it before an inspector does?
I answered: In Dallas, Code 19-126.2(c): clean at least every 90 days or at 25% full, and keep manifests on site 3 years. Nobody checks routinely before an inspector; that gap is the product. I flag day 75 with no manifest and day 91 as a breach, so the group fixes it while it is still a scheduling problem, not a citation. I sell proof, not pumping.
The Investor, 84 out of 100: Your city rule is cited to the subsection, so I will stop wondering whether the manifest is a scheduling problem or a citation.
"""


def main() -> None:
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
