"""`python -m bots` runs both teammate bots (Testing Bot & Full Stack Dev Bot) and prints their reports."""

from bots.dev_bot import run_dev_bot
from bots.test_bot import run_test_bot
from bots.verifier_bot import run_verifier_bot

if __name__ == "__main__":
    reports = [
        run_test_bot(),
        run_verifier_bot(programs=100, seed=1),
        run_dev_bot(),
    ]
    for item in reports:
        print(item.to_text())
        print("\n" + "=" * 70 + "\n")
    raise SystemExit(0 if all(item.all_passed for item in reports) else 1)
