import sqlite3


def simulate(keys, replies):
    conn = sqlite3.connect(":memory:")
    conn.execute("create table cache(k text primary key,v integer)")
    offsets = {}
    values = []
    try:
        for key in keys:
            row = conn.execute("select v from cache where k=?", (key,)).fetchone()
            if row is not None:
                values.append(row[0])
                continue
            i = offsets.get(key, 0)
            offsets[key] = i + 1
            options = replies.get(key, [])
            status, value = options[i] if i < len(options) else (404, None)
            if status == 200:
                conn.execute("insert into cache values (?,?)", (key, value))
            values.append(value if status == 200 else None)
        return values, sum(offsets.values()), dict(conn.execute("select * from cache"))
    finally:
        conn.close()


def readings(keys, replies):
    return simulate(keys, replies)[0]


def fetch_count(keys, replies):
    return simulate(keys, replies)[1]


def cached(keys, replies):
    return simulate(keys, replies)[2]


if __name__ == "__main__":
    print(readings(*[["a", "a"], {"a": [[200, 0]]}]))
