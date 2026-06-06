# Money Tracker (Source Version)

Money Tracker is a Python app built with PyQt6 and Oracle.
This README is for the source-code workflow (run with Python).

## Features

- Add, update, delete expenses
- Month filter (defaults to current month)
- Search by category/note
- Sortable table columns
- Live totals and summary stats
- Category breakdown with colors
- Status bar and popup feedback
- Delete confirmation dialog

## Project Structure

- `main.py`: UI logic and behavior
- `database.py`: Oracle connection and SQL operations
- `main_window.ui`: Qt Designer file
- `import_data.sql`: sample/historical import script
- `docs/RELEASE_NOTES.md`: release history

## Requirements

- Python 3.13+
- Oracle database running
- Packages: `PyQt6`, `oracledb`, `cryptography`

Install packages:

```powershell
pip install PyQt6 oracledb cryptography
```

## Run App (Source)

```powershell
py main.py
```

Or with venv interpreter:

```powershell
& "c:/Users/HP/Desktop/Money Tracker/.venv/Scripts/python.exe" main.py
```

## Oracle Setup

Configure in `database.py`:

```python
db_config = {
    'user': 'your_username_here',
    'password': 'your_password_here',
    'dsn': 'your_host:your_port/your_service_name'
}
```

Checklist:

1. Oracle listener/service is running.
2. Username/password are valid.
3. Service name is correct (`XEPDB1` or `XE`).
4. `expenses` table exists.

## Troubleshooting

### Database load failed

- Verify Oracle service is running.
- Verify `db_config` values.
- Test same credentials in SQL Developer.

### Table shows no rows

- Confirm data exists in `expenses` table.
- Import sample data from `import_data.sql`.

### Date format confusion

- Input date format: `dd/MM/yy`
- Table date format: `dd/MM/yyyy`

## Other Docs

- EXE/Desktop guide: `README2.md`
- Release notes: `docs/RELEASE_NOTES.md`
