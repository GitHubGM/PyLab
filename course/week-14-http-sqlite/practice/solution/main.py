def query_string(site):
    import requests

    request = requests.Request(
        "GET", "https://example.invalid/readings", params={"site": site}
    )
    return request.prepare().url.partition("?")[2]


def payload(status, body):
    return body if status == 200 else None


def at_least(rows, threshold):
    import sqlite3

    conn = sqlite3.connect(":memory:")
    try:
        conn.execute("create table r(name text, v integer)")
        conn.executemany("insert into r values (?,?)", rows)
        return [
            r[0]
            for r in conn.execute(
                "select name from r where v >= ? order by name", (threshold,)
            )
        ]
    finally:
        conn.close()


def station_totals(rows):
    import sqlite3

    conn = sqlite3.connect(":memory:")
    try:
        conn.execute("create table r(k text,v integer)")
        conn.executemany("insert into r values (?,?)", rows)
        return dict(conn.execute("select k,sum(v) from r group by k"))
    finally:
        conn.close()


if __name__ == "__main__":
    print(query_string(*["North Hall"]))
