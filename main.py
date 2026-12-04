import importlib
import os
import requests
from datetime import datetime
from dotenv import load_dotenv
from zoneinfo import ZoneInfo

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))
year = "2026"


def login():
    session = os.environ.get("AOC_SESSION") or os.environ.get("cookie")

    if not session:
        raise SystemExit(
            "AOC session cookie is missing. Set AOC_SESSION or cookie in .env."
        )

    return session


def available_day_count(now=None):
    now = now or datetime.now(ZoneInfo("America/New_York"))
    if now.year != int(year) or now.month != 12:
        return 25
    return min(now.day, 25)


def download_inputs(session):
    for day in range(1, available_day_count() + 1):
        os.makedirs(f"day{day}", exist_ok=True)
        if not os.path.exists(f"day{day}/solution.py"):
            with open(f"day{day}/solution.py", "w") as f:
                f.write(
                    '"""\n'
                    f"Solution for Day {day} of Advent of Code {year}.\n"
                    f"Made by {os.environ.get('username', "Anonymous")} on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}.\n"
                    '"""\n\n'
                    f'with open("day{day}/data.txt") as f:\n'
                    "    data = f.read().strip()\n\n"
                    "def main_part1():\n    pass\n\n"
                    "def main_part2():\n    pass\n\n"
                    "def main():\n    main_part1()\n    main_part2()\n\n"
                    'if __name__ == "__main__":\n'
                    "    main()\n"
                )
        if not os.path.exists(f"day{day}/data.txt"):
            url = f"https://adventofcode.com/{year}/day/{day}/input"
            response = requests.get(
                url,
                cookies={"session": session},
                timeout=30,
            )
            response.raise_for_status()
            with open(f"day{day}/data.txt", "w") as f:
                f.write(response.text)


if __name__ == "__main__":
    session = login()
    try:
        download_inputs(session)
    except requests.exceptions.RequestException as e:
        print(f"Error downloading inputs: {e}")
    try:
        day = 4  # int(input("Enter the day number (1-25): "))
    except ValueError:
        raise SystemExit("Enter a whole number from 1 to 25.")

    if not 1 <= day <= 25:
        raise SystemExit("Day must be between 1 and 25.")

    solution = importlib.import_module(f"day{day}.solution")
    solution.main()
