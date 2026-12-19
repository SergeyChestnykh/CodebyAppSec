from security_vulnerabilities_100 import security_vulnerabilities
import sqlite3

connection = sqlite3.connect("vulnerabilities.db")

cursor = connection.cursor()


def fill_db():
    cursor.execute("""DROP TABLE IF EXISTS security_vulnerabilities;""")
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS security_vulnerabilities (
        id TEXT,
        name TEXT,
        cwe TEXT,
        vulnerability_type TEXT,
        component TEXT,
        endpoint TEXT,
        classification TEXT,
        discovered_at TEXgT,
        severity INTEGER,
        resolved BOOLEAN,
        exploitable BOOLEAN,
        category TEXT
    )
    """)
    cursor.executemany("""
    INSERT INTO security_vulnerabilities VALUES (
        ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
    )
    """, security_vulnerabilities)

    connection.commit()

    print(f"Inserted {len(security_vulnerabilities)} vulnerabilities")


def a():
    cursor.execute("""
        DELETE FROM security_vulnerabilities 
        WHERE component IN ('Admin Panel', 'Reports') 
    """)
    deleted = cursor.rowcount
    connection.commit()
    print(f"Deleted {deleted}  (Admin Panel, Reports) vulnerabilities")


def b():
    counter = 0
    #    result = cursor.execute("""
    #       SELECT * FROM security_vulnerabilities
    #      WHERE discovered_at > '2023-12-30 14:00:00'
    # """)
    result = cursor.execute("""
            UPDATE security_vulnerabilities
            SET category = 'db'
            WHERE discovered_at > '2023-12-30 14:00:00'
         """)
    print(f"Updated: {cursor.rowcount} db vulnerabilities")
    connection.commit()


def c():
    cursor.execute("""
            UPDATE security_vulnerabilities
            SET category = 'full'
            WHERE category == 'frontend'
         """)
    print(f"Updated: {cursor.rowcount} frontend vulnerabilities")
    connection.commit()


def print_table():
    result = cursor.execute("""
            SELECT * FROM security_vulnerabilities
     """)
    for row in result:
        print(row)


if __name__ == '__main__':
    fill_db()
    # a()
    # b()
    c()
    # print_table()
    connection.close()
