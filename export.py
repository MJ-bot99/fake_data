import sys
from PyQt5.QtWidgets import (
    QApplication, QDialog, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QSpacerItem, QSizePolicy,
    QFrame
)
from PyQt5.QtGui import QFont, QColor
from PyQt5.QtCore import Qt, QSize


# --- Custom Widget for Export Options ---

class ExportOptionWidget(QWidget):
    """A custom widget to represent a single clickable export format option."""

    def __init__(self, icon_char, title, subtitle, format_key, parent=None):
        super().__init__(parent)
        self.format_key = format_key
        self.setCursor(Qt.PointingHandCursor)
        self.setObjectName(f"ExportOption_{format_key}")

        # Main horizontal layout
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(15, 15, 15, 15)
        main_layout.setSpacing(15)

        # 1. Left Icon Container
        icon_label = QLabel(icon_char)
        # Assign a unique object name to the icon based on the format key for specific QSS styling
        icon_label.setObjectName(f"OptionIcon_{format_key}")
        icon_label.setFixedSize(QSize(30, 30))
        main_layout.addWidget(icon_label)

        # 2. Text Container (Title and Subtitle)
        text_layout = QVBoxLayout()
        text_layout.setContentsMargins(0, 0, 0, 0)
        text_layout.setSpacing(2)

        title_label = QLabel(title)
        title_label.setObjectName("TitleLabel")

        subtitle_label = QLabel(subtitle)
        subtitle_label.setObjectName("SubtitleLabel")

        text_layout.addWidget(title_label)
        text_layout.addWidget(subtitle_label)

        main_layout.addLayout(text_layout)

        # 3. Spacer to push download icon to the right
        main_layout.addItem(QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum))

        # 4. Download Icon (right side)
        # Using a bolder Unicode arrow (&#x21D3; or \u21D3) to resemble the download icon
        download_icon = QLabel('\u21D3')
        # Unique name for interactive styling, allowing us to target it in the hover style
        download_icon.setObjectName("DownloadIcon_Interactive")
        download_icon.setFixedSize(QSize(20, 20))
        main_layout.addWidget(download_icon)

    def mousePressEvent(self, event):
        """Handle click events on the custom widget."""
        if event.button() == Qt.LeftButton:
            print(f"Exporting data in {self.format_key} format...")

    def enterEvent(self, event):
        """Handle mouse hover to trigger the hover style."""
        self.setStyleSheet(self._get_hover_style())

    def leaveEvent(self, event):
        """Handle mouse leave to revert to the normal style."""
        # Setting the stylesheet to empty allows the global QSS (defined on the main dialog) to take over,
        # applying the default non-hover styles correctly.
        self.setStyleSheet("")

    def _get_hover_style(self):
        """Returns the hover QSS for the widget, including sub-elements."""
        # Base hover for the container
        hover_style = f"""
        #{self.objectName()} {{
            background-color: #f9fafb; /* Very light gray background on hover */
            border: 1px solid #c0c0c0; /* Subtle border change on hover for all */
        }}
        """

        # Overwrite to maintain the orange border and subtle background for the JSON option
        if self.format_key == "JSON":
            hover_style += f"""
            #{self.objectName()} {{
                border: 1px solid #f97316; 
                /* Lighter orange-ish background on hover for selected JSON */
                background-color: #fff7ed; 
            }}
            """

        # Style change for the download icon (making it darker/more prominent)
        # We use the parent ID to target the child element in the widget's local stylesheet
        hover_style += f"""
        #{self.objectName()} QLabel[objectName="DownloadIcon_Interactive"] {{
            color: #1f2937; /* Darker color on hover */
        }}
        """

        return hover_style


# --- Main Dialog Window ---

class ExportDataDialog(QDialog):
    """The main modal dialog, styled to look identical to the image."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Export Data")
        self.setFixedSize(500, 480)

        # Set window flags for a frameless, modal-like window with a transparent background
        self.setWindowFlags(Qt.Window | Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)

        # Main VBox layout
        main_vbox = QVBoxLayout(self)
        main_vbox.setContentsMargins(0, 0, 0, 0)

        # Use a QFrame for the main content to apply the rounded, elevated style
        self.main_content = QFrame(self)
        self.main_content.setObjectName("MainContentFrame")

        # Inner layout for the frame content
        inner_vbox = QVBoxLayout(self.main_content)
        inner_vbox.setContentsMargins(30, 30, 30, 20)
        inner_vbox.setSpacing(20)

        # 1. Title and Close Button (Header)
        header_layout = QHBoxLayout()
        header_layout.setContentsMargins(0, 0, 0, 0)

        title_label = QLabel("Export Data")
        title_label.setObjectName("DialogTitle")

        close_button = QPushButton("x")
        close_button.setObjectName("CloseButton")
        close_button.clicked.connect(self.close)

        header_layout.addWidget(title_label)
        header_layout.addItem(QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum))
        header_layout.addWidget(close_button)

        # 2. Instruction Subtitle
        subtitle_label = QLabel("Choose a format to export your generated data")
        subtitle_label.setObjectName("DialogSubtitle")

        # 3. Export Options List
        options_layout = QVBoxLayout()
        options_layout.setContentsMargins(0, 10, 0, 10)
        options_layout.setSpacing(10)

        # Custom Widgets for Options (using specific Unicode characters for better visual match)
        # \U0001F4C4: Page with a curl (Generic file)
        # \U0001F5D2: Note pad (Spreadsheet/CSV)
        # 🗃️: File cabinet (Database/SQL)
        json_option = ExportOptionWidget("\U0001F4C4", "JSON Format", "Export as structured JSON file", "JSON",
                                         parent=self.main_content)
        csv_option = ExportOptionWidget("\U0001F5D2", "CSV Format", "Export as comma-separated values", "CSV",
                                        parent=self.main_content)
        sql_option = ExportOptionWidget("🗃️", "SQL Format", "Export as SQL insert statements", "SQL",
                                        parent=self.main_content)

        options_layout.addWidget(json_option)
        options_layout.addWidget(csv_option)
        options_layout.addWidget(sql_option)

        # Spacer to push the 'Close' button to the bottom
        options_layout.addItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))

        # 4. Footer Button (Close)
        footer_layout = QHBoxLayout()
        footer_layout.setContentsMargins(0, 20, 0, 0)

        # Spacer to push the button to the right
        footer_layout.addItem(QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum))

        close_action_button = QPushButton("Close")
        close_action_button.setObjectName("CloseActionButton")
        close_action_button.clicked.connect(self.close)

        footer_layout.addWidget(close_action_button)

        # Add all sections to the inner VBox
        inner_vbox.addLayout(header_layout)
        inner_vbox.addWidget(subtitle_label)
        inner_vbox.addLayout(options_layout)
        inner_vbox.addLayout(footer_layout)

        # Add the main content frame to the dialog's layout
        main_vbox.addWidget(self.main_content)

        # Apply the QSS
        self.setStyleSheet(self._get_qss())

    def _get_qss(self):
        """Returns the comprehensive QSS string to style the dialog."""

        # Define a consistent font and palette
        qss = """
        * {
            font-family: "Inter", "Segoe UI", "Helvetica", sans-serif;
            color: #333333;
        }

        /* --- Main Dialog and Frame Styling (Elevated Card) --- */

        #MainContentFrame {
            background-color: white;
            border-radius: 12px;
            /* Simulating a soft box shadow */
            border: 1px solid #e0e0e0;
        }

        /* --- Header/Title Styling --- */
        #DialogTitle {
            font-size: 20px;
            font-weight: 600; /* Bolder */
            color: #1f2937; 
        }

        #DialogSubtitle {
            font-size: 14px;
            color: #6b7280; 
            margin-bottom: 5px;
        }

        #CloseButton {
            background: none;
            border: none;
            font-size: 20px;
            font-weight: lighter;
            color: #9ca3af;
            padding: 0;
            width: 24px;
            height: 24px;
        }
        #CloseButton:hover {
            color: #374151;
        }

        /* --- Export Option Styling (Cards) --- */

        /* Base style for all export option widgets (default non-hover) */
        .ExportOptionWidget {
            background-color: white;
            border: 1px solid #d1d5db; /* Light gray border */
            border-radius: 8px;
        }

        /* JSON Option (Highlighted with orange border) */
        #ExportOption_JSON {
            border: 1px solid #f97316; /* Orange accent color */
        }

        /* Generic Text Labels */
        #TitleLabel {
            font-size: 16px;
            font-weight: 500;
            color: #1f2937;
        }

        #SubtitleLabel {
            font-size: 12px;
            color: #9ca3af;
        }

        /* --- Icon Styling (Specific Colors) --- */

        /* Base style for all icons */
        .QLabel[objectName^="OptionIcon"] {
            font-size: 24px;
            padding: 2px;
            text-align: center;
        }

        /* JSON Icon Color (Orange) */
        #OptionIcon_JSON {
            color: #f97316; 
        }

        /* CSV Icon Color (Red) */
        #OptionIcon_CSV {
            color: #ef4444; 
        }

        /* SQL Icon Color (Indigo/Purple) */
        #OptionIcon_SQL {
            color: #4f46e5; 
        }

        /* Download Icon Styling (Non-hover state, applied globally) */
        #DownloadIcon_Interactive {
            font-size: 20px;
            color: #6b7280; /* Gray color */
            text-align: center;
        }

        /* --- Footer/Action Button Styling (Close) --- */
        #CloseActionButton {
            background-color: white;
            border: 1px solid #d1d5db;
            border-radius: 6px;
            padding: 8px 16px;
            font-size: 14px;
            font-weight: 500;
            min-width: 80px;
        }

        #CloseActionButton:hover {
            background-color: #f3f4f6;
            border-color: #9ca3af;
        }
        """
        return qss


if __name__ == '__main__':
    app = QApplication(sys.argv)

    # Increase default font size for better visibility
    font = QFont()
    font.setPointSize(10)
    app.setFont(font)

    dialog = ExportDataDialog()
    dialog.exec_()
    sys.exit(app.exec_())