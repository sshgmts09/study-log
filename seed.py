from db import get_conn, init_db, upsert_log
def main():
    conn = get_conn()
    init_db(conn)

    sample = [
        ("2026-02-10", "Math", 90, 80, 70),
        ("2026-02-10", "CS", 60, 70, 75),
        ("2026-02-11", "Math", 120, 85, 70),
        ("2026-02-10", "CS", 45, 60, 65),
        ("2026-02-12", "TOEIC", 30, 70, 60),
    ]
    
    for d, sub, t, a, u in sample:
        upsert_log(conn, d, sub, t, a, u)

    print("Seeded sample logs.")

if __name__ == "__main__":
    main()