import sys
import os
from PyQt6 import QtWidgets, uic, QtCore, QtGui # <--- Added QtCore
import database

APP_ICON_FILE = "app_icon.ico"


def resource_path(relative_path: str) -> str:
    # PyInstaller extracts bundled files into _MEIPASS at runtime.
    base_path = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)

class MoneyTracker(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        # 1. Load the UI file
        uic.loadUi(resource_path('main_window.ui'), self)

        # Optional window icon (safe fallback if icon file is not present yet).
        icon_path = resource_path(APP_ICON_FILE)
        if os.path.exists(icon_path):
            self.setWindowIcon(QtGui.QIcon(icon_path))
        
        # Apply global stylesheet to make dialogs more visible
        app = QtWidgets.QApplication.instance()
        app.setStyle("Fusion")
        app_stylesheet = """
        QMessageBox QAbstractButton {
            min-width: 40px;
            min-height: 15px;
            font-weight: bold;
            font-size: 10px;
            border-radius: 6px;
            background-color: #3498db;
            color: white;
            border: none;
            padding: 2px;
        }
        QMessageBox QAbstractButton:hover {
            background-color: #2980b9;
        }
        QMessageBox QAbstractButton:pressed {
            background-color: #1f618d;
        }
        """
        app.setStyleSheet(app_stylesheet)
        
        self.verticalLayout.setContentsMargins(18, 14, 18, 14)
        self.verticalLayout.setSpacing(12)

        header = self.tbl_expenses.horizontalHeader()
        header.setSectionResizeMode(0, QtWidgets.QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(1, QtWidgets.QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(2, QtWidgets.QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(3, QtWidgets.QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(4, QtWidgets.QHeaderView.ResizeMode.Stretch)

        self.tbl_expenses.setColumnWidth(0, 56)   # ID (hidden from users, kept for update/delete)
        self.tbl_expenses.setColumnWidth(1, 120)  # Date (small fixed)
        self.tbl_expenses.setColumnWidth(2, 140)  # Category
        self.tbl_expenses.setColumnWidth(3, 110)  # Amount
        self.tbl_expenses.setColumnHidden(0, True)
        self.tbl_expenses.setAlternatingRowColors(True)
        self.tbl_expenses.verticalHeader().setVisible(False)
        self.tbl_expenses.setStyleSheet(
            self.tbl_expenses.styleSheet()
            + """
            QTableWidget {
                gridline-color: #e5e7eb;
                border: 1px solid #d1d5db;
                border-radius: 10px;
                background: #ffffff;
                alternate-background-color: #f8fafc;
            }
            QHeaderView::section {
                background: #f1f5f9;
                color: #0f172a;
                font-weight: 700;
                border: 0;
                border-bottom: 1px solid #cbd5e1;
                padding: 8px;
            }
            """
        )

        # Enforce label bold via code because stylesheet/theme can override Designer font weight.
        for name in [
            "lb_date", "lb_category", "lb_amount", "lb_note", "lb_filter_month", "lb_spent"
        ]:
            label = getattr(self, name, None)
            if label is not None:
                font = label.font()
                font.setBold(True)
                font.setWeight(700)
                label.setFont(font)

        # 🚀 ADD THIS: Fill the categories!
        self.combo_category.addItems(["Food", "Drink", "Transport", "Sport", "Shopping", "Other"])
        self.category_colors = {
            "Food": "#ecfeff",
            "Drink": "#f0fdf4",
            "Transport": "#eff6ff",
            "Sport": "#f5f3ff",
            "Shopping": "#fff7ed",
            "Other": "#f8fafc",
        }
        self.category_text_colors = {
            "Food": "#0f766e",
            "Drink": "#15803d",
            "Transport": "#1d4ed8",
            "Sport": "#7c3aed",
            "Shopping": "#c2410c",
            "Other": "#334155",
        }
        self.month_map = {
            "All": None,
            "January": "01",
            "February": "02",
            "March": "03",
            "April": "04",
            "May": "05",
            "June": "06",
            "July": "07",
            "August": "08",
            "September": "09",
            "October": "10",
            "November": "11",
            "December": "12",
        }
        self.combo_filter_month.clear()
        self.combo_filter_month.addItems(list(self.month_map.keys()))
        current_month_name = QtCore.QDate.currentDate().toString("MMMM")
        self.combo_filter_month.setCurrentText(current_month_name)

        # 2. Set Default Date to Today (FIXED LOGIC)
        self.date_input.setDateTime(QtCore.QDateTime.currentDateTime())
        self.date_input.setDisplayFormat("dd/MM/yy")

        # 3. Connect Buttons to Functions
        self.btn_add.clicked.connect(self.handle_add_expense)
        self.btn_update.clicked.connect(self.handle_update_expense)
        self.btn_delete.clicked.connect(self.handle_delete_expense)
        self.btn_clear.clicked.connect(self.clear_inputs)
        self.combo_filter_month.currentTextChanged.connect(self.apply_month_filter)
        self.tbl_expenses.itemSelectionChanged.connect(self.load_selected_expense_to_inputs)

        # 4. Load Expenses into Table
        self.all_expenses = []
        self.sort_column = 1
        self.sort_ascending = False
        self.search_text = ""
        self.tbl_expenses.horizontalHeader().sectionClicked.connect(self.handle_column_sort)
        
        self.create_search_and_stats_widgets()
        self.load_table()
        self.show()

    def create_search_and_stats_widgets(self):
        search_layout = QtWidgets.QHBoxLayout()
        search_label = QtWidgets.QLabel("🔍 Search:")
        search_label.setFont(QtGui.QFont("Comic Sans MS", 10, QtGui.QFont.Weight.Bold))
        self.search_input = QtWidgets.QLineEdit()
        self.search_input.setPlaceholderText("Search by note or category...")
        self.search_input.textChanged.connect(self.on_search_changed)
        search_layout.addWidget(search_label)
        search_layout.addWidget(self.search_input)

        stats_layout = QtWidgets.QHBoxLayout()
        self.lb_count = QtWidgets.QLabel("Count: 0")
        self.lb_highest = QtWidgets.QLabel("Highest: $ 0.00")
        self.lb_average = QtWidgets.QLabel("Avg: $ 0.00")
        self.lb_category_breakdown = QtWidgets.QLabel("Categories: —")
        self.lb_category_breakdown.setTextFormat(QtCore.Qt.TextFormat.RichText)
        self.lb_category_breakdown.setWordWrap(True)

        for lb in [self.lb_count, self.lb_highest, self.lb_average, self.lb_category_breakdown]:
            font = QtGui.QFont("Comic Sans MS", 9)
            font.setBold(True)
            lb.setFont(font)
            lb.setStyleSheet("color: #0f172a; padding: 4px;")
            stats_layout.addWidget(lb)

        self.verticalLayout.insertLayout(1, search_layout)
        self.verticalLayout.insertLayout(2, stats_layout)

    def on_search_changed(self, text):
        self.search_text = text.lower()
        self.apply_month_filter()

    def handle_column_sort(self, column):
        if column == 0:
            return
        if self.sort_column == column:
            self.sort_ascending = not self.sort_ascending
        else:
            self.sort_column = column
            self.sort_ascending = False
        self.apply_month_filter()

    def load_table(self):
        try:
            self.all_expenses = database.get_all_expenses()
            self.apply_month_filter()
            self.statusBar().showMessage(f"Loaded {len(self.all_expenses)} expenses", 2000)
        except Exception as e:
            self.all_expenses = []
            self.apply_month_filter()
            self.statusBar().showMessage("Database load failed", 4000)
            QtWidgets.QMessageBox.critical(
                self,
                "Database Error",
                f"Could not load expenses from Oracle.\n\n{str(e)}"
            )

    def apply_month_filter(self):
        selected_name = self.combo_filter_month.currentText()
        selected_month = self.month_map.get(selected_name)

        if selected_month is None:
            filtered_expenses = self.all_expenses
        else:
            filtered_expenses = [
                expense for expense in self.all_expenses
                if str(expense[1])[5:7] == selected_month
            ]

        if self.search_text:
            filtered_expenses = [
                expense for expense in filtered_expenses
                if self.search_text in str(expense[2]).lower() or self.search_text in str(expense[4]).lower()
            ]

        filtered_expenses = self.sort_expenses(filtered_expenses)

        self.render_table(filtered_expenses)
        self.update_total_spent(filtered_expenses)
        self.update_stats(filtered_expenses)

    def sort_expenses(self, expenses):
        if not expenses:
            return expenses
        reverse = not self.sort_ascending
        if self.sort_column == 1:
            return sorted(expenses, key=lambda x: str(x[1]), reverse=reverse)
        elif self.sort_column == 2:
            return sorted(expenses, key=lambda x: str(x[2]), reverse=reverse)
        elif self.sort_column == 3:
            return sorted(expenses, key=lambda x: float(x[3]), reverse=reverse)
        elif self.sort_column == 4:
            return sorted(expenses, key=lambda x: str(x[4]), reverse=reverse)
        return expenses

    def update_stats(self, expenses):
        if not expenses:
            self.lb_count.setText("Count: 0")
            self.lb_highest.setText("Highest: $ 0.00")
            self.lb_average.setText("Avg: $ 0.00")
            self.lb_category_breakdown.setText("Categories: —")
            return

        count = len(expenses)
        amounts = [float(exp[3]) for exp in expenses]
        highest = max(amounts)
        average = sum(amounts) / count

        category_totals = {}
        for expense in expenses:
            cat = str(expense[2])
            category_totals[cat] = category_totals.get(cat, 0) + float(expense[3])

        parts = []
        for cat, val in sorted(category_totals.items()):
            title_color = self.category_text_colors.get(cat, "#334155")
            parts.append(
                f"<span style='color:{title_color}; font-weight:700;'>{cat}</span>"
                f": <span style='color:#0f172a;'>${val:.2f}</span>"
            )
        breakdown = " | ".join(parts)

        self.lb_count.setText(f"Count: {count}")
        self.lb_highest.setText(f"Highest: $ {highest:.2f}")
        self.lb_average.setText(f"Avg: $ {average:.2f}")
        self.lb_category_breakdown.setText(
            f"<span style='color:#0f172a; font-weight:700;'>Categories:</span> {breakdown}"
        )

    def render_table(self, expenses):
        self.tbl_expenses.setRowCount(0)

        for row_num, expense in enumerate(expenses):
            self.tbl_expenses.insertRow(row_num)
            for col_num, data in enumerate(expense):
                if col_num == 1:
                    date_obj = QtCore.QDate.fromString(str(data), "yyyy-MM-dd")
                    formatted_date = date_obj.toString("dd/MM/yyyy") if date_obj.isValid() else str(data)
                    item = QtWidgets.QTableWidgetItem(formatted_date)
                    item.setTextAlignment(
                        QtCore.Qt.AlignmentFlag.AlignCenter
                    )
                elif col_num == 3:
                    item = QtWidgets.QTableWidgetItem(f"${float(data):.2f}")
                    item.setTextAlignment(
                        QtCore.Qt.AlignmentFlag.AlignCenter
                    )
                else:
                    item = QtWidgets.QTableWidgetItem(str(data))
                self.tbl_expenses.setItem(row_num, col_num, item)

            category_text = str(expense[2])
            category_item = self.tbl_expenses.item(row_num, 2)
            if category_item is not None:
                category_item.setBackground(QtGui.QColor(self.category_colors.get(category_text, "#f8fafc")))
                category_item.setForeground(QtGui.QColor("#0f172a"))
                category_item.setTextAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)

    def update_total_spent(self, expenses):
        total = sum(float(expense[3]) for expense in expenses)
        self.lb_total_spent.setText(f"$ {total:.2f}")

        if total < 200:
            color = "#16a34a"
        elif total < 600:
            color = "#f59e0b"
        else:
            color = "#dc2626"
        self.lb_total_spent.setStyleSheet(f"color: {color}; font-weight: 800;")

    def load_selected_expense_to_inputs(self):
        current_row = self.tbl_expenses.currentRow()
        if current_row < 0:
            return

        date_str = self.tbl_expenses.item(current_row, 1).text()
        category = self.tbl_expenses.item(current_row, 2).text()
        amount = self.tbl_expenses.item(current_row, 3).text().replace("$", "").strip()
        note = self.tbl_expenses.item(current_row, 4).text()

        selected_date = QtCore.QDate.fromString(date_str, "dd/MM/yyyy")
        if not selected_date.isValid():
            selected_date = QtCore.QDate.fromString(date_str, "yyyy-MM-dd")
        self.date_input.setDate(selected_date)
        category_index = self.combo_category.findText(category)
        if category_index >= 0:
            self.combo_category.setCurrentIndex(category_index)
        self.line_amount.setText(str(amount))
        self.line_note.setText(note)
    
    def handle_add_expense(self):
        # Grab Data from UI
        date = self.date_input.date().toString("yyyy-MM-dd")
        category = self.combo_category.currentText()
        amount = self.line_amount.text() # Using .text() for QLineEdit
        note = self.line_note.text()
        self.statusBar().showMessage("Adding expense...", 2000)

        if not amount: 
            self.statusBar().showMessage("Amount is required!", 2000)
            QtWidgets.QMessageBox.warning(self, "Input Error", "⚠️ Please enter an amount")
            return 

        # Send to database
        try:
            database.add_expense(date, category, float(amount), note)
            self.clear_inputs()
            self.load_table()
            self.statusBar().showMessage("Expense added successfully!", 2000)
            QtWidgets.QMessageBox.information(self, "Success", f"✅ Added {category}: ${amount}")
        except Exception as e:
            self.statusBar().showMessage("Error saving expense!", 2000)
            QtWidgets.QMessageBox.critical(self, "Error", f"❌ Failed to save: {str(e)}")
            print(f"Error saving: {e}")

    def handle_delete_expense(self):
        current_row = self.tbl_expenses.currentRow()
        if current_row < 0: 
            self.statusBar().showMessage("Select a row to delete first 🗑️", 2000)
            QtWidgets.QMessageBox.warning(self, "Selection Error", "⚠️ Please select a row to delete")
            return 

        expense_id = self.tbl_expenses.item(current_row, 0).text()
        
        # Confirm before delete
        reply = QtWidgets.QMessageBox.question(
            self,
            "Confirm Delete",
            f"Are you sure you want to delete expense ID {expense_id}?",
            QtWidgets.QMessageBox.StandardButton.Yes | QtWidgets.QMessageBox.StandardButton.No
        )
        
        if reply == QtWidgets.QMessageBox.StandardButton.Yes:
            database.delete_expense(expense_id)
            self.load_table()
            self.statusBar().showMessage(f"Deleted ID {expense_id} 🗑️", 2000)
            QtWidgets.QMessageBox.information(self, "Deleted", f"🗑️ Expense ID {expense_id} deleted")
        else:
            self.statusBar().showMessage("Delete cancelled", 2000)

    def handle_update_expense(self):
        current_row = self.tbl_expenses.currentRow()
        if current_row < 0:
            self.statusBar().showMessage("Select a row to update first ✏️", 2000)
            QtWidgets.QMessageBox.warning(self, "Selection Error", "⚠️ Please select a row to update")
            return

        expense_id = self.tbl_expenses.item(current_row, 0).text()
        date = self.date_input.date().toString("yyyy-MM-dd")
        category = self.combo_category.currentText()
        amount = self.line_amount.text()
        note = self.line_note.text()

        if not amount:
            self.statusBar().showMessage("Amount is required!", 2000)
            QtWidgets.QMessageBox.warning(self, "Input Error", "⚠️ Please enter an amount")
            return

        try:
            database.update_expense(expense_id, date, category, float(amount), note)
            self.load_table()
            self.statusBar().showMessage(f"Updated ID {expense_id} ✅", 2000)
            QtWidgets.QMessageBox.information(self, "Success", f"✏️ Updated ID {expense_id}")
        except Exception as e:
            self.statusBar().showMessage("Error updating expense!", 2000)
            QtWidgets.QMessageBox.critical(self, "Error", f"❌ Failed to update: {str(e)}")
            print(f"Error updating: {e}")

    def clear_inputs(self):
        self.line_amount.clear()
        self.line_note.clear()
        # FIXED LOGIC
        self.date_input.setDateTime(QtCore.QDateTime.currentDateTime())
        
if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MoneyTracker()
    sys.exit(app.exec())