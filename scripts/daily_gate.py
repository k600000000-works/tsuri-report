"""日次更新をするかどうかを判定する。

これから釣行日を迎えるターゲット（config/targets.json の date / dates が今日より後）があれば
「ACTIVE <魚種> <釣行日> あとN日」、なければ「INACTIVE」を表示する。

使い方: python scripts/daily_gate.py YYYY-MM-DD
"""
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def target_dates(t):
    """ターゲットの釣行日の一覧（日付なし・文字列だけのターゲットは空）。"""
    if not isinstance(t, dict):
        return []
    ds = ([t["date"]] if t.get("date") else []) + t.get("dates", [])
    return sorted(dt.date.fromisoformat(d) for d in ds)


def main():
    today = dt.date.fromisoformat(sys.argv[1])
    p = ROOT / "config" / "targets.json"
    targets = json.loads(p.read_text(encoding="utf-8")).get("targets", []) if p.exists() else []
    active = False
    for t in targets:
        coming = [d for d in target_dates(t) if d > today]
        if coming:
            active = True
            print(f"ACTIVE {t['fish']} {coming[0].isoformat()} あと{(coming[0] - today).days}日")
    if not active:
        print("INACTIVE")


if __name__ == "__main__":
    main()
