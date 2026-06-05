# Release Notes

## v1.0.0 - 2026-03-31

### Added
- Core expense manager workflow: add, update, delete, and list expenses.
- Month filter with current month selected by default.
- Live total spent calculation tied to active filters.
- Search by category or note.
- Sortable table columns.
- Summary stats (count, highest, average, category totals).
- Colored category styling in table and stats.
- Status bar feedback for add/update/delete actions.
- Popup dialogs for success/warning/error messages.
- Delete confirmation dialog (Yes/No).

### Fixed
- UI startup crash caused by incorrect UI loader call.
- Date parsing/format mismatch when loading selected table row.
- Table width/column layout issues.
- Label bold rendering inconsistency by applying runtime font settings.
- Month filter + total spent refresh logic.
- Update button flow (missing signal + missing DB update behavior).
- EXE startup failure when UI file path could not be found in packaged build.
- Oracle connection visibility by surfacing real DB errors in UI.
- Packaged EXE Oracle dependency issue (`DPY-3016`) by bundling `cryptography`.

### Packaging Notes
- Build command for EXE (required for Oracle thin mode in packaged app):

```powershell
& "c:/Users/HP/Desktop/Money Tracker/.venv/Scripts/python.exe" -m PyInstaller --noconfirm --clean --windowed --name MoneyTracker --add-data "main_window.ui;." --collect-all cryptography main.py
```

- Output executable path:

```text
dist/MoneyTracker/MoneyTracker.exe
```

### Data/DB Notes
- Oracle DSN in use: `localhost:1521/XEPDB1`.
- Historical data import script created: `import_data.sql`.

---

## Next Planned Version (v1.1.0)
- Monthly budget + warning thresholds.
- CSV export for currently filtered rows.
- Category pie chart visualization.
