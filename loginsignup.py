import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QLineEdit, QPushButton, QLabel, QFrame, QGraphicsDropShadowEffect, QMessageBox
)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont, QColor

# --- Mocked Authentication Constants ---
MOCK_USER_ID = "local_demo_user_001"
MOCK_EMAIL = "test@app.com"
MOCK_PASSWORD = "password"
# ---------------------------------------

# --- STYLESHEET (PRIMARY COLOR: #F47963) ---
STYLESHEET = """
QMainWindow {
    background-color: #F8F8F8; 
}

#authCard {
    background-color: white;
    border-radius: 14px;
    border: 1px solid #D9D9D9;
}

QLabel {
    font-family: "Arial";
    font-size: 14px; 
    font-weight: 500; 
    color: #374151;
}

#statusMessage {
    font-weight: 600;
    font-size: 14px;
    padding: 8px 0;
}

#mainTitle {
    font-size: 34px; 
    font-weight: bold;
    color: black;
}

#mainSubtitle, #subtitleLabel {
    font-size: 14px; 
    font-weight: normal; 
    color: #6B7280;
}

/* Old style for the overall application logo/title removed */

/* New style for the icon/logo label */
#logoIcon {
    margin-bottom: 10px; /* Space below the icon */
    color: #F47963; 
}

#authInput {
    border: 1px solid #DCDEE5;
    border-radius: 12px;
    padding: 10px 15px;
    background-color: #e8eaed;
    color: #374151;
    font-size: 16px; 
}

#authInput:focus {
    border: 2px solid #F47963;
    background-color: #e8eaed;
}

#primaryButton {
    background-color: #F47963;
    color: white;
    border-radius: 14px;
    border: none;
    font-size: 16px; 
    font-weight: bold;
    padding: 10px;
}

#primaryButton:hover {
    background-color: #E36A55;
}

#primaryButton:pressed {
    background-color: #D05A45;
}
"""


class HoverLabel(QLabel):
    """Custom QLabel with hover effect for underline links. The use of lambda in the
    calling function ensures the connected slot receives zero arguments."""

    def __init__(self, text_before, link_text, link_callback, font_size=14):
        super().__init__()
        self.text_before = text_before
        self.link_text = link_text
        self.link_callback = link_callback
        self.setTextInteractionFlags(Qt.TextBrowserInteraction)
        self.setCursor(Qt.PointingHandCursor)
        self.setAlignment(Qt.AlignCenter)
        self.setTextFormat(Qt.RichText)
        self.setOpenExternalLinks(False)
        self.update_text(underline=False)
        # The link_callback must be a lambda that correctly handles the argument (e.g., lambda url: self.target_function())
        self.linkActivated.connect(self.link_callback)
        self.font_size = font_size

    def update_text(self, underline=False):
        deco = "underline" if underline else "none"
        self.setText(
            f"{self.text_before} <a href='#' style='text-decoration:{deco}; color:#F47963;'>{self.link_text}</a>"
        )

    def enterEvent(self, event):
        self.update_text(underline=True)
        super().enterEvent(event)

    def leaveEvent(self, event):
        self.update_text(underline=False)
        super().leaveEvent(event)


class ShadowButton(QPushButton):
    """Custom QPushButton that toggles shadow on mouse events."""

    def __init__(self, *args, parent_app, **kwargs):
        super().__init__(*args, **kwargs)
        self.parent_app = parent_app
        self.parent_app.apply_button_shadow(self)

    def enterEvent(self, event):
        if self.isEnabled():
            self.parent_app.apply_button_shadow(self)
        super().enterEvent(event)

    def leaveEvent(self, event):
        if self.isEnabled():
            self.parent_app.remove_button_shadow(self)
        super().leaveEvent(event)

    def setEnabled(self, enabled):
        super().setEnabled(enabled)
        if enabled:
            self.parent_app.apply_button_shadow(self)
        else:
            self.parent_app.remove_button_shadow(self)


class AuthApp(QMainWindow):

    def apply_button_shadow(self, button):
        shadow = QGraphicsDropShadowEffect(button)
        shadow.setBlurRadius(25)
        shadow.setOffset(0, 3)
        shadow.setColor(QColor(244, 121, 99, 120))
        button.setGraphicsEffect(shadow)

    def remove_button_shadow(self, button):
        button.setGraphicsEffect(None)

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Mock Auth Demo")
        self.resize(1440, 1024)
        self.setStyleSheet(STYLESHEET)

        self.user_id = None

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        self.main_layout = QVBoxLayout(central_widget)
        self.main_layout.setAlignment(Qt.AlignHCenter)

        # Initial stretch to push the card down from the top
        self.main_layout.addStretch(1)

        # Removed the self.app_logo_title section here

        self.main_title = QLabel()
        self.main_subtitle = QLabel()

        self.status_label = None

        self.auth_card = QFrame()
        self.auth_card.setObjectName("authCard")
        self.auth_card.setFixedWidth(448)

        card_shadow = QGraphicsDropShadowEffect()
        card_shadow.setBlurRadius(20)
        card_shadow.setOffset(0, 4)
        card_shadow.setColor(QColor(0, 0, 0, 50))
        self.auth_card.setGraphicsEffect(card_shadow)

        self.card_layout = QVBoxLayout(self.auth_card)
        self.card_layout.setContentsMargins(40, 40, 40, 40)
        self.card_layout.setSpacing(15)

        self.main_layout.addWidget(self.auth_card, 0, Qt.AlignHCenter)
        # Stretch below the card to center it vertically
        self.main_layout.addStretch(1)

        self.create_login_form()

    def set_status_message(self, message, is_success):
        if self.status_label:
            color = "#F47963" if is_success else "#EF4444"
            self.status_label.setText(message)
            self.status_label.setStyleSheet(f"QLabel#statusMessage {{ color: {color}; }}")
            self.status_label.show()

    def login_success(self, email):
        """Mocked success action: displays a message box and logs the user in (locally)."""
        self.user_id = MOCK_USER_ID
        QMessageBox.information(
            self,
            "Login Success (Mocked)",
            f"Successfully logged in as: {email}.\n\n(User ID: {self.user_id})",
            QMessageBox.Ok
        )
        self.create_login_form(initial_message="Logged in successfully!", is_success=True)

    def clear_card_layout(self):
        while self.card_layout.count():
            item = self.card_layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

    def create_input_field(self, placeholder, is_password=False):
        field = QLineEdit()
        field.setPlaceholderText(placeholder)
        field.setFont(QFont("Arial", 14))
        field.setMinimumHeight(48)
        field.setObjectName("authInput")
        if is_password:
            field.setEchoMode(QLineEdit.Password)
        return field

    def setup_header_inside_card(self, title_text, subtitle_text):
        """Helper to place the icon, title, and subtitle inside the card."""
        icon_label = QLabel("🗃️")
        icon_label.setObjectName("logoIcon")
        icon_label.setFont(QFont("Arial", 48))
        icon_label.setAlignment(Qt.AlignCenter)
        self.card_layout.addWidget(icon_label)

        self.main_title.setText(title_text)
        self.main_title.setObjectName("mainTitle")
        self.main_title.setAlignment(Qt.AlignCenter)
        self.main_title.setFont(QFont("Arial", 28, QFont.Bold))
        self.card_layout.addWidget(self.main_title)

        self.main_subtitle.setText(subtitle_text)
        self.main_subtitle.setObjectName("mainSubtitle")
        self.main_subtitle.setAlignment(Qt.AlignCenter)
        self.card_layout.addWidget(self.main_subtitle)

        self.card_layout.addSpacing(15)

    def create_login_form(self, initial_message=None, is_success=False):
        self.clear_card_layout()
        self.setup_header_inside_card("Welcome Back", "Sign in to your account")

        self.status_label = QLabel("Status Message Placeholder")
        self.status_label.setObjectName("statusMessage")
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.hide()
        self.card_layout.addWidget(self.status_label)

        if initial_message:
            self.set_status_message(initial_message, is_success)

        self.card_layout.addWidget(QLabel("Email"))
        email_input = self.create_input_field(MOCK_EMAIL)
        self.card_layout.addWidget(email_input)

        self.card_layout.addSpacing(16)

        self.card_layout.addWidget(QLabel("Password"))
        pw_input = self.create_input_field("Enter your password", True)
        self.card_layout.addWidget(pw_input)

        self.card_layout.addSpacing(14)

        login_btn = ShadowButton("Sign In", parent_app=self)
        login_btn.setMinimumHeight(48)
        login_btn.setObjectName("primaryButton")
        login_btn.clicked.connect(lambda: self.validate_login(email_input.text(), pw_input.text()))

        self.card_layout.addWidget(login_btn)

        self.card_layout.addSpacing(15)

        # Using lambda for safe slot connection
        switch_label = HoverLabel(
            "Don't have an account?",
            "Sign up",
            lambda url: self.create_signup_form(),
            font_size=14
        )
        self.card_layout.addWidget(switch_label)
        self.auth_card.adjustSize()

    def validate_login(self, email, password):
        """Mocked authentication logic."""
        if not email or not password:
            self.set_status_message("Email and Password are required.", False)
            return

        self.set_status_message("Validating credentials...", True)

        # Simulate network delay for better user experience
        QTimer.singleShot(500, lambda: self._complete_mock_login(email, password))

    def _complete_mock_login(self, email, password):
        """Completes the mocked login check after a small delay."""
        if email == MOCK_EMAIL and password == MOCK_PASSWORD:
            self.set_status_message("Mock login successful! Welcome.", True)
            self.login_success(email)
        else:
            self.set_status_message(
                f"Mock login failed. Use {MOCK_EMAIL}/{MOCK_PASSWORD}.",
                False
            )

    def create_signup_form(self):
        self.clear_card_layout()
        self.setup_header_inside_card("Create Account", "Sign up to get started")

        self.status_label = QLabel("Status Message Placeholder")
        self.status_label.setObjectName("statusMessage")
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.hide()
        self.card_layout.addWidget(self.status_label)

        self.card_layout.addWidget(QLabel("Email"))
        email_input = self.create_input_field("your.new@example.com")
        self.card_layout.addWidget(email_input)

        self.card_layout.addSpacing(16)

        self.card_layout.addWidget(QLabel("Password"))
        pw_input = self.create_input_field("********", True)
        self.card_layout.addWidget(pw_input)

        self.card_layout.addSpacing(16)

        self.card_layout.addWidget(QLabel("Confirm Password"))
        cpw_input = self.create_input_field("********", True)
        self.card_layout.addWidget(cpw_input)

        self.card_layout.addSpacing(14)

        create_btn = ShadowButton("Create Account", parent_app=self)
        create_btn.setMinimumHeight(48)
        create_btn.setObjectName("primaryButton")
        create_btn.clicked.connect(lambda: self.validate_signup(email_input.text(), pw_input.text(), cpw_input.text()))

        self.card_layout.addWidget(create_btn)

        self.card_layout.addSpacing(15)

        # Using lambda for safe slot connection
        switch_label = HoverLabel(
            "Already have an account?",
            "Back to Login",
            lambda url: self.create_login_form(),
            font_size=14
        )
        self.card_layout.addWidget(switch_label)
        self.auth_card.adjustSize()

    def validate_signup(self, email, password, confirm_password):
        """Mocked signup logic."""
        if not email or not password or not confirm_password:
            self.set_status_message("All fields are required.", False)
            return
        elif password != confirm_password:
            self.set_status_message("Passwords do not match.", False)
            return
        elif len(password) < 6:
            self.set_status_message("Password must be at least 6 characters.", False)
            return

        self.set_status_message("Simulating account creation...", True)

        # Simulate successful account creation after a short delay
        QTimer.singleShot(500, lambda: self._complete_mock_signup())

    def _complete_mock_signup(self):
        """Completes the mocked signup action after a small delay."""
        success_message = "Mock account created! Please log in."
        self.create_login_form(initial_message=success_message, is_success=True)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AuthApp()
    window.show()
    sys.exit(app.exec_())