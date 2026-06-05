import oracledb
"""
DB config loader.
Place your real credentials in `db_config_local.py` (this file is ignored by git).
Commit only `db_config.example.py` which contains placeholders.
"""

try:
    # Local, private config (create this from db_config.example.py and DO NOT commit it)
    from db_config_local import db_config  # type: ignore
except Exception:
    # Fallback: no credentials configured. db_config will be a dict with None values.
    db_config = {
        'user': None,
        'password': None,
        'dsn': None
    }


def _require_config():
    if not db_config or not all(db_config.get(k) for k in ("user", "password", "dsn")):
        raise RuntimeError(
            "Database credentials not configured. Copy db_config.example.py to db_config_local.py and fill in your credentials."
        )


def get_db_connection():
    _require_config()
    try:
        connection = oracledb.connect(**db_config)
        return connection
    except oracledb.DatabaseError as e:
        raise RuntimeError(f"Oracle connection failed: {e}") from e
    
def add_expense(date, category, amount, note):
    conn = get_db_connection()
    cursor = conn.cursor()

    sql = "INSERT INTO expenses (expense_date, category, amount, note) VALUES (TO_DATE(:1, 'YYYY-MM-DD'), :2, :3, :4)"
    cursor.execute(sql, (date, category, amount, note))
    conn.commit()
    cursor.close()
    conn.close()

def get_all_expenses():
    conn = get_db_connection()
    cursor = conn.cursor()

    sql = "SELECT id, TO_CHAR(expense_date, 'YYYY-MM-DD'), category, amount, note FROM expenses ORDER BY expense_date DESC"
    cursor.execute(sql)
    expenses = cursor.fetchall()
    cursor.close()
    conn.close()
    return expenses

def delete_expense(expense_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM expenses WHERE id = :1", (expense_id,))
    conn.commit()
    cursor.close()
    conn.close()

def update_expense(expense_id, date, category, amount, note):
    conn = get_db_connection()
    cursor = conn.cursor()

    sql = """
        UPDATE expenses
        SET expense_date = TO_DATE(:1, 'YYYY-MM-DD'),
            category = :2,
            amount = :3,
            note = :4
        WHERE id = :5
    """
    cursor.execute(sql, (date, category, amount, note, expense_id))
    conn.commit()
    cursor.close()
    conn.close()