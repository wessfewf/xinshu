"""Compare daily category snapshots from fanqie-rank-scout using Python's standard library."""

import argparse
import json
from datetime import date, timedelta
from pathlib import Path
from urllib.request import urlopen

from fanqie_rank_scout import BOARDS


HISTORY = "https://xiaomomini.github.io/fanqie-rank-scout/data/history"


def load_snapshot(day, directory):
    filename = f"{day.isoformat()}.json"
    if directory is not None:
        return json.loads((directory / filename).read_text(encoding="utf-8-sig"))
    with urlopen(f"{HISTORY}/{filename}", timeout=15) as response:
        return json.load(response)


def daily_median(snapshot, board, category):
    for scan in snapshot["scans"]:
        if scan["board"] == board:
            for row in scan["rows"]:
                if row["category"] == category:
                    value = row.get("median_read")
                    if type(value) in (int, float) and value >= 0:
                        return value
                    return None
    return None


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--end", type=date.fromisoformat, required=True)
    parser.add_argument("--days", type=int, default=7)
    parser.add_argument("--board", choices=BOARDS, required=True)
    parser.add_argument("--category", required=True)
    parser.add_argument("--directory", type=Path, help="Read local YYYY-MM-DD.json snapshots")
    args = parser.parse_args(argv)
    if args.days < 1:
        parser.error("--days must be positive")

    board = BOARDS[args.board]
    days = []
    for offset in reversed(range(args.days)):
        day = args.end - timedelta(days=offset)
        record = {"date": day.isoformat(), "median_read": None}
        try:
            record["median_read"] = daily_median(load_snapshot(day, args.directory), board, args.category)
            if record["median_read"] is None:
                record["missing"] = "no usable median for this board and category"
        except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
            record["missing"] = str(exc)
        days.append(record)

    observed = sum(row["median_read"] is not None for row in days)
    print(json.dumps({"board": board, "category": args.category, "observed_days": observed,
                      "requested_days": args.days, "days": days}, ensure_ascii=False, indent=2))
    return 0 if observed else 1


if __name__ == "__main__":
    raise SystemExit(main())
