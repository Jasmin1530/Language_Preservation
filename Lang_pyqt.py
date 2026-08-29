#Lab-3
import sys
import re
from abc import ABC, abstractmethod

from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtWidgets import (
    QApplication, QWidget, QTabWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QFormLayout, QGroupBox, QLabel, QLineEdit, QPushButton, QMessageBox,
    QListWidget, QInputDialog, QTextEdit, QComboBox, QCheckBox
)


class Account:
    users = {}

    @classmethod
    def register_user(cls, name, email, phone, username, password, confirm_password):
        name = re.sub(r"\s+", " ", name.strip())

        if not re.fullmatch(r"[A-Za-z ]+", name):
            raise ValueError("Name should contain only alphabets and spaces.")

        email_pattern = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
        if not email_pattern.fullmatch(email):
            raise ValueError("Invalid Email Address.")

        phone = re.sub(r"\D", "", phone)
        if not re.fullmatch(r"\d{10}", phone):
            raise ValueError("Phone number must contain exactly 10 digits.")

        if username in cls.users:
            raise ValueError("Username already exists.")

        if len(username.strip()) < 4:
            raise ValueError("Username must be at least 4 characters long.")

        if not re.search(r"[A-Z]", password):
            raise ValueError("Password must contain at least one uppercase letter.")

        if not re.search(r"\d", password):
            raise ValueError("Password must contain at least one digit.")

        if len(password) < 6:
            raise ValueError("Password must be at least 6 characters long.")

        if password != confirm_password:
            raise ValueError("Passwords do not match.")

        cls.users[username] = {"password": password, "name": name, "email": email, "phone": phone}
        return True

    @classmethod
    def login(cls, username, password):
        if username not in cls.users:
            raise ValueError("User does not exist.")
        if cls.users[username]["password"] != password:
            raise ValueError("Incorrect Password.")
        return cls.users[username]["name"]


class LanguageEntry:
    def __init__(self, word, meaning, language, audio):
        self.word = word
        self.meaning = meaning
        self.language = language
        self.audio = audio
        self.status = "Pending"

    def display_text(self):
        return (
            f"Word: {self.word}\n"
            f"Meaning: {self.meaning}\n"
            f"Language: {self.language}\n"
            f"Audio File: {self.audio}\n"
            f"Status: {self.status}"
        )


class User(ABC):
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name

    def display_profile_text(self):
        return f"ID: {self.user_id}\nName: {self.name}"

    @abstractmethod
    def perform_action(self):
        pass


class Contributor(User):
    def __init__(self, user_id, name):
        super().__init__(user_id, name)
        self.entries = []

    def add_word(self, word, meaning, language, audio):
        if not re.fullmatch(r"[A-Za-z ]+", word):
            raise ValueError("Word must contain only alphabets.")
        if not meaning.strip():
            raise ValueError("Meaning cannot be empty.")
        if not language.strip():
            raise ValueError("Language cannot be empty.")
        entry = LanguageEntry(word.strip(), meaning.strip(), language.strip(), audio.strip())
        self.entries.append(entry)
        return entry

    def perform_action(self):
        return f"{self.name} is contributing language entries."


class Admin(User):
    def __init__(self, user_id, name):
        super().__init__(user_id, name)

    def view_all_entries(self, contributors):
        output = []
        count = 0
        for contributor in contributors:
            for entry in contributor.entries:
                count += 1
                output.append(
                    f"Entry No: {count}\nContributor: {contributor.name}\n{entry.display_text()}"
                )
        return "\n\n".join(output) if output else "No entries available."

    def get_all_entries(self, contributors):
        all_entries = []
        for contributor in contributors:
            for entry in contributor.entries:
                all_entries.append((contributor, entry))
        return all_entries

    def approve_entry(self, contributors, index):
        all_entries = self.get_all_entries(contributors)
        if index < 0 or index >= len(all_entries):
            raise ValueError("Invalid choice.")
        all_entries[index][1].status = "Approved"
        return True

    def generate_report(self, contributors):
        total_entries = 0
        approved_entries = 0
        for contributor in contributors:
            total_entries += len(contributor.entries)
            for entry in contributor.entries:
                if entry.status == "Approved":
                    approved_entries += 1
        return total_entries, approved_entries, total_entries - approved_entries

    def perform_action(self):
        return f"{self.name} is reviewing and approving entries."


class LanguagePreservationApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Language Preservation Platform")
        self.setGeometry(100, 100, 800, 600)

        self.contributors = []
        self.admin = Admin(1, "System Admin")
        self.current_user = None

        self.tabs = QTabWidget()
        self.login_tab = QWidget()
        self.register_tab = QWidget()
        self.dashboard_tab = QWidget()

        self.tabs.addTab(self.login_tab, "Login")
        self.tabs.addTab(self.register_tab, "Register")
        self.tabs.addTab(self.dashboard_tab, "Dashboard")

        self.build_login_tab()
        self.build_register_tab()
        self.build_dashboard_tab()

        main_layout = QVBoxLayout()
        main_layout.addWidget(self.tabs)
        self.setLayout(main_layout)

        self.refresh_ui()

    def build_login_tab(self):
        outer = QVBoxLayout()

        title = QLabel("Welcome to Language Preservation Platform")
        title.setStyleSheet("""
    font-size:18px;
    font-weight:600;
    color:#2c3e50;
""")
        outer.addWidget(title)

        box = QGroupBox("Login Details")
        grid = QGridLayout()

        self.login_username = QLineEdit()
        self.login_password = QLineEdit()
        self.login_password.setEchoMode(QLineEdit.EchoMode.Password)
        self.login_username.setPlaceholderText("Enter username")
        self.login_password.setPlaceholderText("Enter password")

        grid.addWidget(QLabel("Username:"), 0, 0)
        grid.addWidget(self.login_username, 0, 1)
        grid.addWidget(QLabel("Password:"), 1, 0)
        grid.addWidget(self.login_password, 1, 1)

        box.setLayout(grid)
        outer.addWidget(box)
        outer.setContentsMargins(20, 10, 20, 20)   # left, top, right, bottom
        outer.setSpacing(8)  

        btn_row = QHBoxLayout()
        btn_login = QPushButton("Login")
        btn_clear = QPushButton("Clear")
        btn_exit = QPushButton("Exit")

        btn_login.clicked.connect(self.handle_login)
        btn_clear.clicked.connect(self.clear_login_form)
        btn_exit.clicked.connect(self.confirm_exit)

        btn_row.addWidget(btn_login)
        btn_row.addWidget(btn_clear)
        btn_row.addWidget(btn_exit)

        outer.addLayout(btn_row)
        self.login_tab.setLayout(outer)

    def build_register_tab(self):
        outer = QVBoxLayout()

        title = QLabel("Create New Account")
        title.setStyleSheet("font-size:18px;font-weight:bold;")
        outer.addWidget(title)

        box = QGroupBox("Registration Form")
        form = QFormLayout()

        self.reg_name = QLineEdit()
        self.reg_email = QLineEdit()
        self.reg_phone = QLineEdit()
        self.reg_username = QLineEdit()
        self.reg_password = QLineEdit()
        self.reg_password.setEchoMode(QLineEdit.EchoMode.Password)
        self.reg_confirm = QLineEdit()
        self.reg_confirm.setEchoMode(QLineEdit.EchoMode.Password)

        self.reg_name.setPlaceholderText("Full name")
        self.reg_email.setPlaceholderText("Email address")
        self.reg_phone.setPlaceholderText("10-digit phone number")
        self.reg_username.setPlaceholderText("Username")
        self.reg_password.setPlaceholderText("Password")
        self.reg_confirm.setPlaceholderText("Confirm password")

        form.addRow("Full Name:", self.reg_name)
        form.addRow("Email:", self.reg_email)
        form.addRow("Phone:", self.reg_phone)
        form.addRow("Username:", self.reg_username)
        form.addRow("Password:", self.reg_password)
        form.addRow("Confirm Password:", self.reg_confirm)

        box.setLayout(form)
        outer.addWidget(box)

        btn_row = QHBoxLayout()
        btn_register = QPushButton("Register")
        btn_reset = QPushButton("Reset")
        btn_back = QPushButton("Clear Message")

        btn_register.clicked.connect(self.handle_register)
        btn_reset.clicked.connect(self.clear_register_form)
        btn_back.clicked.connect(self.hide_register_hint)

        btn_row.addWidget(btn_register)
        btn_row.addWidget(btn_reset)
        btn_row.addWidget(btn_back)

        self.register_hint = QLabel("Fill all fields carefully and register.")
        outer.addWidget(self.register_hint)
        outer.addLayout(btn_row)

        self.register_tab.setLayout(outer)

    def build_dashboard_tab(self):
        outer = QVBoxLayout()

        top_box = QGroupBox("User Information")
        top_grid = QGridLayout()

        self.profile_label = QLabel("Profile: Not logged in")
        self.action_label = QLabel("Action: None")
        self.live_status = QLabel("Status: Ready")

        top_grid.addWidget(self.profile_label, 0, 0, 1, 2)
        top_grid.addWidget(self.action_label, 1, 0, 1, 2)
        top_grid.addWidget(self.live_status, 2, 0, 1, 2)

        top_box.setLayout(top_grid)
        outer.addWidget(top_box)

        mid_row = QHBoxLayout()

        left_box = QGroupBox("Contributors / Users")
        left_layout = QVBoxLayout()
        self.user_list = QListWidget()
        left_layout.addWidget(self.user_list)
        left_box.setLayout(left_layout)

        right_box = QGroupBox("Entries")
        right_layout = QVBoxLayout()
        self.entry_list = QListWidget()
        right_layout.addWidget(self.entry_list)
        right_box.setLayout(right_layout)

        mid_row.addWidget(left_box)
        mid_row.addWidget(right_box)
        outer.addLayout(mid_row)

        action_box = QGroupBox("Dashboard Actions")
        action_grid = QGridLayout()

        self.btn_add_word = QPushButton("Add Word")
        self.btn_view_my_entries = QPushButton("View My Entries")
        self.btn_view_all_entries = QPushButton("View All Entries")
        self.btn_approve = QPushButton("Approve Selected Entry")
        self.btn_report = QPushButton("Generate Report")
        self.btn_view_users = QPushButton("View All Users")
        self.btn_clear_dashboard = QPushButton("Clear Dashboard")
        self.btn_exit_dashboard = QPushButton("Exit")

        self.btn_add_word.clicked.connect(self.add_word_dialog)
        self.btn_view_my_entries.clicked.connect(self.view_my_entries)
        self.btn_view_all_entries.clicked.connect(self.view_all_entries)
        self.btn_approve.clicked.connect(self.approve_selected_entry)
        self.btn_report.clicked.connect(self.generate_report)
        self.btn_view_users.clicked.connect(self.view_users)
        self.btn_clear_dashboard.clicked.connect(self.clear_dashboard)
        self.btn_exit_dashboard.clicked.connect(self.confirm_exit)

        action_grid.addWidget(self.btn_add_word, 0, 0)
        action_grid.addWidget(self.btn_view_my_entries, 0, 1)
        action_grid.addWidget(self.btn_view_all_entries, 0, 2)
        action_grid.addWidget(self.btn_approve, 1, 0)
        action_grid.addWidget(self.btn_report, 1, 1)
        action_grid.addWidget(self.btn_view_users, 1, 2)
        action_grid.addWidget(self.btn_clear_dashboard, 2, 0)
        action_grid.addWidget(self.btn_exit_dashboard, 2, 1)

        action_box.setLayout(action_grid)
        outer.addWidget(action_box)

        self.dashboard_note = QLabel("Tip: Press Esc to clear the dashboard selection.")
        outer.addWidget(self.dashboard_note)

        self.dashboard_tab.setLayout(outer)

    def refresh_ui(self):
        self.user_list.clear()
        self.entry_list.clear()

        all_users = [self.admin] + self.contributors
        for user in all_users:
            self.user_list.addItem(f"{user.user_id} - {user.name}")

        if self.current_user:
            self.profile_label.setText(
                f"Profile: ID={self.current_user.user_id}, Name={self.current_user.name}"
            )
            self.action_label.setText(f"Action: {self.current_user.perform_action()}")
        else:
            self.profile_label.setText("Profile: Not logged in")
            self.action_label.setText("Action: None")

    def handle_register(self):
        try:
            Account.register_user(
                self.reg_name.text(),
                self.reg_email.text(),
                self.reg_phone.text(),
                self.reg_username.text(),
                self.reg_password.text(),
                self.reg_confirm.text(),
            )
            QMessageBox.information(self, "Success", "Registration Successful!")
            self.clear_register_form()
            self.register_hint.setText("Registration completed successfully.")
        except ValueError as e:
            QMessageBox.warning(self, "Registration Error", str(e))

    def handle_login(self):
        try:
            Account.login(self.login_username.text(), self.login_password.text())
            QMessageBox.information(self, "Success", "Login Successful!")

            username = self.login_username.text().strip()

            if username.lower() == "admin":
                self.current_user = self.admin
            else:
                found = None
                for contributor in self.contributors:
                    if contributor.name.lower() == username.lower():
                        found = contributor
                        break
                if found is None:
                    found = Contributor(len(self.contributors) + 2, username)
                    self.contributors.append(found)
                self.current_user = found

            self.refresh_ui()
            self.tabs.setCurrentWidget(self.dashboard_tab)
        except ValueError as e:
            QMessageBox.warning(self, "Login Error", str(e))

    def get_active_contributor(self):
        if isinstance(self.current_user, Contributor):
            return self.current_user
        return None

    def add_word_dialog(self):
        contributor = self.get_active_contributor()
        if not contributor:
            QMessageBox.warning(self, "Access Denied", "Only contributors can add words.")
            return

        word, ok = QInputDialog.getText(self, "Add Word", "Enter word:")
        if not ok or not word:
            return
        meaning, ok = QInputDialog.getText(self, "Add Word", "Enter meaning:")
        if not ok or not meaning:
            return
        language, ok = QInputDialog.getText(self, "Add Word", "Enter language:")
        if not ok or not language:
            return
        audio, ok = QInputDialog.getText(self, "Add Word", "Enter audio filename:")
        if not ok or not audio:
            return

        try:
            contributor.add_word(word, meaning, language, audio)
            QMessageBox.information(self, "Success", "Word added successfully!")
            self.refresh_ui()
        except ValueError as e:
            QMessageBox.warning(self, "Error", str(e))

    def view_my_entries(self):
        contributor = self.get_active_contributor()
        self.entry_list.clear()

        if not contributor or len(contributor.entries) == 0:
            self.entry_list.addItem("No entries found.")
            return

        for entry in contributor.entries:
            self.entry_list.addItem(entry.display_text())

    def view_all_entries(self):
        self.entry_list.clear()
        text = self.admin.view_all_entries(self.contributors)
        for block in text.split("\n\n"):
            self.entry_list.addItem(block)

    def approve_selected_entry(self):
        if not isinstance(self.current_user, Admin):
            QMessageBox.warning(self, "Access Denied", "Only admin can approve entries.")
            return

        all_entries = self.admin.get_all_entries(self.contributors)
        if not all_entries:
            QMessageBox.information(self, "Info", "No entries available.")
            return

        items = [
            f"{i+1}. {entry.word} ({entry.language}) - {entry.status} [{contributor.name}]"
            for i, (contributor, entry) in enumerate(all_entries)
        ]

        choice, ok = QInputDialog.getItem(
            self,
            "Approve Entry",
            "Select entry:",
            items,
            0,
            False,
        )

        if not ok or not choice:
            return

        index = items.index(choice)

        try:
            self.admin.approve_entry(self.contributors, index)
            QMessageBox.information(self, "Success", "Entry approved successfully!")
            self.refresh_ui()
        except ValueError as e:
            QMessageBox.warning(self, "Error", str(e))

    def generate_report(self):
        total, approved, pending = self.admin.generate_report(self.contributors)
        QMessageBox.information(
            self,
            "Language Preservation Report",
            f"Total Entries: {total}\nApproved Entries: {approved}\nPending Entries: {pending}",
        )

    def view_users(self):
        self.entry_list.clear()
        for user in [self.admin] + self.contributors:
            self.entry_list.addItem(user.perform_action())

    def clear_login_form(self):
        self.login_username.clear()
        self.login_password.clear()
        QMessageBox.information(self, "Cleared", "Login form cleared.")

    def clear_register_form(self):
        self.reg_name.clear()
        self.reg_email.clear()
        self.reg_phone.clear()
        self.reg_username.clear()
        self.reg_password.clear()
        self.reg_confirm.clear()
        QMessageBox.information(self, "Cleared", "Registration form cleared.")

    def clear_dashboard(self):
        self.entry_list.clear()
        self.live_status.setText("Status: Dashboard cleared")
        QMessageBox.information(self, "Cleared", "Dashboard cleared.")

    def hide_register_hint(self):
        self.register_hint.setText("")

    def confirm_exit(self):
        reply = QMessageBox.question(
            self,
            "Exit",
            "Are you sure you want to exit the application?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            QApplication.instance().quit()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            self.clear_dashboard()
        elif event.key() == Qt.Key.Key_F1:
            QMessageBox.information(
                self, "Help",
                "Use Login/Register tabs first. Then login as admin or contributor."
            )
        else:
            super().keyPressEvent(event)

    def focusInEvent(self, event):
        self.live_status.setText("Status: Window active")
        super().focusInEvent(event)

    def mouseDoubleClickEvent(self, event):
        QMessageBox.information(self, "Tip", "Please fill out the details.")
        super().mouseDoubleClickEvent(event)


def main():
    app = QApplication(sys.argv)
    window = LanguagePreservationApp()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()