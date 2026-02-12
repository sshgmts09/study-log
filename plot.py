import matplotlib.pyplot as plt
from db import get_conn, init_db
from study import aggregate_daily_all, aggregate_weekly_all

def plot_weekly_all(weekly, out_prefix="weekly_all"):
    weeks = [r["week"] for r in weekly]
    total_time = [r["total_time"]for r in weekly]
    avg_depth = [r["avg_depth"]for r in weekly]

    #グラフ1：週ごとの合計時間
    plt.figure()
    plt.plot(weeks, total_time, marker="o")
    plt.xlabel("week (monday)")
    plt.ylabel("total time (min)")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(f"{out_prefix}_time.png")
    plt.close()

    #グラフ2：週ごとの平均深度
    plt.figure()
    plt.plot(weeks, avg_depth, marker="o")
    plt.xlabel("week (monday)")
    plt.ylabel("avg depth (0-100)")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(f"{out_prefix}_depth.png")
    plt.close()

#日次グラフを作る関数
def plot_daily_all(daily, out_prefix="daily_all"):
    dates = [r["date"] for r in daily]
    total_time = [r["total_time"] for r in daily]
    avg_depth = [r["avg_depth"] for r in daily]

    #グラフ3：日ごとの合計時間
    plt.figure()
    plt.plot(dates, total_time, marker="o")
    plt.xlabel("date")
    plt.ylabel("total time (min)")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(f"{out_prefix}_time.png")
    plt.close()

    #グラフ4：日ごとの平均深度
    plt.figure()
    plt.plot(dates, avg_depth, marker="o")
    plt.xlabel("date")
    plt.ylabel("avg depth (0-100)")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(f"{out_prefix}_depth.png")
    plt.close()

#main関数 
def main():
    conn = get_conn()
    init_db(conn)

    daily = aggregate_daily_all(conn)
    weekly = aggregate_weekly_all(conn)

    plot_daily_all(daily)
    plot_weekly_all(weekly)

    print("Saved: daily_all_time.png, daily_all_depth.png, weekly_all_time.png, weekly_all_depth.png")

#実行される条件
if __name__ == "__main__":
    main()