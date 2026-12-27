def unsafe_get_orders_for_user(user_id: str) -> List[Tuple]:
    conn = get_connection()
    cur = conn.cursor()
    # ruleid: py-sql-fstring-concat
    query = f"SELECT id, total FROM orders WHERE user_id = {user_id}"
    cur.execute(query)
    rows = cur.fetchall()
    conn.close()
    return rows
