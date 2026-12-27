def unsafe_get_user_by_id(user_id: str):
    conn = get_connection()
    cur = conn.cursor()

    # ruleid: py-sql-string-concat
    query = "SELECT id, username FROM users WHERE id = " + user_id

    cur.execute(query)
    return cur.fetchone()

def unsafe_login(username: str, password: str) -> bool:
    conn = get_connection()
    cur = conn.cursor()
    # ruleid: py-sql-string-concat
    query = (
            "SELECT id FROM users WHERE username = '"
            + username
            + "' AND password = '"
            + password
            + "'"
    )
    cur.execute(query)
    row = cur.fetchone()
    conn.close()
    return row is not None

def safe_get_user_by_id(user_id: str):
    conn = get_connection()
    cur = conn.cursor()

    # ok: py-sql-string-concat
    query = "SELECT id, username FROM users WHERE id = ?"

    cur.execute(query, (user_id,))
    return cur.fetchone()

def no_sql_concat(user_id: str):

    # ok: py-sql-string-concat
    string = "Hello " + user_id

    return string