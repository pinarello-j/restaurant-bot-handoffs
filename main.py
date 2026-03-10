import sys
from pathlib import Path

SRC_PATH = Path(__file__).resolve().parent / "src"
sys.path.insert(0, str(SRC_PATH))

from restaurant_bot.chat import run  # noqa: E402

if __name__ == "__main__":
    run()
