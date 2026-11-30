# Advent of Code 2026

My solutions for [Advent of Code 2026](https://adventofcode.com/2026), plus a small runner
that scaffolds each day and fetches my puzzle input automatically.

## How it works

`main.py` does two things when you run it:

1. **Scaffolds and downloads.** For every day that has unlocked so far it creates a
   `dayN/` directory containing:
   - `solution.py` — a stub with a docstring (your name, the day, a timestamp) and an
     empty `main()`.
   - `data.txt` — your personal puzzle input, downloaded from
     `adventofcode.com/2026/day/N/input` using your session cookie.

   Existing files are never overwritten, so your solutions and inputs are safe to re-run
   against.
2. **Runs a day.** It prompts for a day number, imports `dayN.solution` and calls its
   `main()`.

Unlock logic lives in `available_day_count()`: during December 2026 it uses the current
day in `America/New_York` (the puzzle release timezone), capped at 25. Outside that month
it assumes all 25 days are available.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Copy the env template and fill it in:

```bash
cp template_env .env
```

```ini
username=Your Name
cookie=<your adventofcode.com session cookie>
```

To get the cookie: sign in at adventofcode.com, open your browser devtools →
Application/Storage → Cookies → `adventofcode.com`, and copy the value of `session`.
The runner accepts it as either `AOC_SESSION` or `cookie`.

`.env` is gitignored — don't commit it. The session cookie is as good as your password for
that site.

## Usage

```bash
python main.py
```

```
Enter the day number (1-25): 3
```

Then write your solution in `day3/solution.py`, reading from `day3/data.txt`.

## Layout

```
.
├── main.py            # scaffolder, input downloader, day runner
├── requirements.txt
├── template_env       # copy to .env
├── day1/
│   ├── solution.py
│   └── data.txt       # puzzle input (not committed)
└── day2/
    └── ...
```

## Requirements

- Python 3.12+ (`main.py` uses nested same-quote f-strings); developed on 3.14
- `requests` and `python-dotenv`

## Note on puzzle inputs

Advent of Code asks that puzzle inputs not be republished, so `data.txt` files are meant
to stay local. See the `.gitignore` caveat below.

## Known rough edges

- `.gitignore` lists `.txt`, which only matches a file literally named `.txt`. It does
  **not** ignore `day*/data.txt`, so downloaded inputs will be staged by `git add .`.
  `*.txt` (or `day*/data.txt`) is what's wanted — but note `*.txt` would also ignore
  `requirements.txt`, which is already tracked.
- `requirements.txt` omits `requests`, which `main.py` imports. A fresh install from the
  file alone won't run.
- `download_inputs()` calls `os.touch(...)`, which doesn't exist in the standard library —
  it raises `AttributeError` before the stub is written. The following `open(..., "w")`
  already creates the file, so the call can just be removed.
