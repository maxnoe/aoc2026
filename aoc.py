from pathlib import Path
import requests
import os
from hashlib import sha256


url = "https://adventofcode.com/{year}/day/{day}/input"


def get_input(day: int, year: int = 2026):
    cookie = os.environ["AOC_SESSION"]
    cookie_hash = sha256(cookie.encode("utf-8")).hexdigest()[:8]

    path = Path(f".inputs/{cookie_hash}/{year}/{day}")
    if path.is_file():
        return path.read_text()

    s = requests.session()
    s.cookies["session"] = cookie
    ret = s.get(url.format(year=year, day=day))
    ret.raise_for_status()

    path.parent.mkdir(exist_ok=True, parents=True)
    path.write_text(ret.text)
    return ret.text

