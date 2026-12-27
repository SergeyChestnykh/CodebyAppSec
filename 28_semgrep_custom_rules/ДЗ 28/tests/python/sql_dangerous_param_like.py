def safe_search_users(term: str) -> List[Tuple]:
    conn = get_connection()
    cur = conn.cursor()
    # ok: py-sql-string-like
    query = "SELECT id, username, email FROM users WHERE username LIKE ?"
    pattern = "%" + term + "%"
    cur.execute(query, (pattern,))
    rows = cur.fetchall()
    conn.close()
    return rows

def unsafe_search_users(term: str) -> List[Tuple]:
    conn = get_connection()
    cur = conn.cursor()
    # ruleid: py-sql-string-like
    query = "SELECT id, username, email FROM users WHERE username LIKE '%" + term + "%'"
    cur.execute(query)
    rows = cur.fetchall()
    conn.close()
    return rows