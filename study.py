from collections import defaultdict
from datetime import datetime, timedelta
from db import list_log, calc_depth

#日次集計（全教科）
def aggregate_daily_all(conn):
    rows = list_log(conn)

    daily = defaultdict(lambda: {
        "total_time": 0,
        "depth_sum": 0,
        "count": 0,
    })

    for r in rows:
        d = r["date"]
        daily[d]["total_time"] += r["time_min"]
        daily[d]["depth_sum"] += calc_depth(r)
        daily[d]["count"] += 1
    

    #整形（欠損日は存在しない）
    result = []
    for d in sorted(daily.keys()):
        result.append({
            "date": d,
            "total_time": daily[d]["total_time"],
            "avg_depth":(
                daily[d]["depth_sum"] / daily[d]["count"]
                if daily[d]["count"] > 0 else 0.0
            )
        })
    return result

#補助関数（週のキーを作成）
def week_key(date_str: str) -> str:
    d = datetime.strptime(date_str, "%Y-%m-%d")
    monday = d - timedelta(days = d.weekday())
    return monday.strftime("%Y-%m-%d")


#週次集計（全教科）
def aggregate_weekly_all(conn):
    rows = list_log(conn)

    weekly = defaultdict(lambda: {
        "total_time": 0,
        "depth_sum": 0,
        "count": 0,
    })
    dates = []

    for r in rows:
        w = week_key(r["date"])
        weekly[w]["total_time"] += r["time_min"]
        weekly[w]["depth_sum"] += calc_depth(r)
        weekly[w]["count"] += 1
        dates.append(datetime.strptime(r["date"], "%Y-%m-%d"))

    if not dates:
        return []
    
    #全集レンジを作る(欠損週0埋めのため)

    start = min(dates) - timedelta(days=min(dates).weekday())
    end = max(dates) - timedelta(days=max(dates).weekday())
    
    result = []
    cur = start
    while cur <= end:
        key = cur.strftime("%Y-%m-%d")
        data = weekly.get(key)

        if data is None:
            result.append({
                "week": key,
                "total_time": 0,
                "avg_depth": 0.0,
            })
        else:
            result.append({
                "week": key,
                "total_time": data["total_time"],
                "avg_depth": (
                    data["depth_sum"] / data["count"]
                    if data["count"] > 0 else 0.0
                )
            })
        cur += timedelta(days=7)
    
    return result

#週次集計（教科別）
def aggregate_weekly_by_subject(conn, subject: str):
    rows = list_log(conn, subject=subject)

    weekly = defaultdict(lambda: {
        "total_time": 0,
        "depth_sum": 0,
        "count": 0,
    })
    dates = []

    for r in rows:
        w = week_key(r["date"])
        weekly[w]["total_time"] += r["time_min"]
        weekly[w]["depth_sum"] += calc_depth(r)
        weekly[w]["count"] += 1
        dates.append(datetime.strptime(r["date"], "%Y-%m-%d"))

    if not dates:
        return []
    

    #全集レンジを作る(欠損週0の埋め)
    start = min(dates) - timedelta(days=min(dates).weekday())
    end = max(dates) - timedelta(days=max(dates).weekday())

    result = []
    cur = start
    while cur <= end:
        key = cur.strftime("%Y-%m-%d")
        data = weekly.get(key)

        if data is None:
            result.append({
                "week": key,
                "total_time": 0,
                "avg_depth": 0.0,
            })
        else:
            result.append({
                "week": key,
                "total_time": data["total_time"],
                "avg_depth": (data["depth_sum"] / data["count"])
                if data["count"] > 0 else 0.0,
            })
        
        cur += timedelta(days=7)
    return result