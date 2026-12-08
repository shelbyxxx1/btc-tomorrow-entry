import os
from pathlib import Path


# The invalidation level is the exact price where the call is dead.
ENTRY_TEXT = "Tomorrow BTC slides toward $44,000 as the Fed's expected quarter-point hike to 4.00-4.25% and a hawkish 2027 dot plot at 2 p.m. ET puncture the relief bounce off $40,844, with last week's $1.8B spot-ETF outflow resuming. The call dies if BTC trades above $50,000."


def main() -> None:
    output_path = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")
    print(f"Wrote entry.txt: {len(ENTRY_TEXT)} characters")


if __name__ == "__main__":
    main()
