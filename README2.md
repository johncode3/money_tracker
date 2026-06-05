# Money Tracker (Desktop EXE Guide)

This guide is for running and rebuilding the packaged desktop app (`.exe`).

## Run the App

Open:

- `dist/MoneyTracker/MoneyTracker.exe`

## Rebuild EXE After Code Changes

From project folder:

```powershell
& "c:/Users/HP/Desktop/Money Tracker/.venv/Scripts/python.exe" -m PyInstaller --noconfirm --clean --windowed --name MoneyTracker --icon app_icon.ico --add-data "main_window.ui;." --add-data "app_icon.ico;." --collect-all cryptography main.py
```

After build, run:

- `dist/MoneyTracker/MoneyTracker.exe`

## Requirements for EXE Build

- `app_icon.ico` exists in project root (optional but recommended)
- `main_window.ui` exists in project root
- Python package `cryptography` installed in venv

Install missing package if needed:

```powershell
pip install cryptography
```

## Common Problems

### EXE still shows old version

- You are opening an old shortcut or old EXE copy.
- Open only:
  - `dist/MoneyTracker/MoneyTracker.exe`
- Delete old desktop/taskbar shortcuts and create a new one from the latest EXE.

### Oracle error in EXE: `DPY-3016` / `No module named 'cryptography'`

- Rebuild with:
  - `--collect-all cryptography`

### UI file not found

- Rebuild with:
  - `--add-data "main_window.ui;."`

### Icon not updating in folder

- Windows icon cache can be stale.
- Recreate shortcut from latest EXE.
- Press `F5` in File Explorer or restart Explorer.

## Notes

- Edit only source files (`main.py`, `database.py`, `main_window.ui`).
- Do not edit files inside `dist` or `build`.
- Every source change requires a fresh rebuild for EXE.
