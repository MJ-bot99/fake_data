import sys
import random  # Added for generating random mock data
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QFrame,
    QTableWidget, QTableWidgetItem, QAbstractItemView, QMessageBox,
    QHeaderView  # Import QHeaderView for adaptive columns
)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt, QSize


class DataPreviewApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Dan Ysrael Aguila - Preview")
        # Adjusted window size for a modern desktop preview feel
        self.setGeometry(100, 100, 850, 650)

        # Lists for mock data generation
        self.first_names = ["Jane", "John", "Emma", "Chris", "Lisa", "Dan", "Sarah", "Tom", "Anna", "David", "Sofia",
                            "Oliver"]
        self.last_names = ["Smith", "Williams", "Jones", "Brown", "Miller", "Aguila", "Davis", "Wilson", "Garcia",
                           "Rodriguez"]

        self.setup_ui()
        self.apply_styles()

        # The table will now start empty, requiring user input.

    def setup_ui(self):
        # Main layout (Vertical)
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)  # Remove spacing between header and main content

        # 1. Header Bar
        header_frame = self.create_header_bar()
        main_layout.addWidget(header_frame)

        # Content Area
        content_widget = QWidget()
        content_layout = QVBoxLayout(content_widget)
        # Tweak main content padding for closer match
        content_layout.setContentsMargins(40, 30, 40, 40)
        content_layout.setSpacing(25)

        # 2. Data Generation Input Card
        data_input_card = self.create_data_generation_card()
        content_layout.addWidget(data_input_card)

        # 3. Data Output Table Card
        self.data_table_card = self.create_data_table_card()  # Store reference as instance variable
        content_layout.addWidget(self.data_table_card)

        # Hide the table card initially
        self.data_table_card.hide()

        # Add stretch to push cards up
        content_layout.addStretch(1)

        # Add the content area to the main layout
        main_layout.addWidget(content_widget)

    def create_header_bar(self):
        header_frame = QFrame()
        header_frame.setObjectName("HeaderFrame")
        header_layout = QHBoxLayout(header_frame)
        header_layout.setContentsMargins(40, 18, 40, 18)

        # Left side (Back, Title)
        left_h_box = QHBoxLayout()

        # Back Button: "← Back to Editor"
        back_label = QLabel("← Back to Editor")
        back_label.setObjectName("BackLabel")

        # Title Info: "Dan Ysrael Aguila - Preview"
        title_h_box = QHBoxLayout()
        title_label = QLabel("Dan Ysrael Aguila")
        title_label.setObjectName("TitleLabel")
        preview_label = QLabel("- Preview")
        preview_label.setObjectName("SubtitleLabel")
        title_h_box.addWidget(title_label)
        title_h_box.addWidget(preview_label)
        title_h_box.addStretch(1)  # Stretch to keep title consolidated

        # Add widgets with fine-tuned spacing
        left_h_box.addWidget(back_label, 0)
        left_h_box.addSpacing(30)
        left_h_box.addLayout(title_h_box, 0)
        left_h_box.addStretch(1)

        header_layout.addLayout(left_h_box)

        # Right side (Export Button)
        right_h_box = QHBoxLayout()

        # Export Button (Salmon/Coral background)
        export_button = QPushButton("➜] Export")
        export_button.setObjectName("ExportButton")
        export_button.clicked.connect(self.export_clicked)  # CONNECTED

        right_h_box.addWidget(export_button)

        header_layout.addLayout(right_h_box)

        return header_frame

    def create_data_generation_card(self):
        card_frame = QFrame()
        card_frame.setObjectName("CardFrame")
        card_layout = QVBoxLayout(card_frame)

        # Reduced vertical padding to 3 for minimal thickness
        card_layout.setContentsMargins(30, 3, 30, 3)

        # Reduced spacing between elements from 15 to 10 for a tighter vertical fit
        card_layout.setSpacing(10)

        # Title
        title_label = QLabel("Number of Rows")
        title_label.setObjectName("FieldLabel")
        title_label.setFont(QFont("Segoe UI", 11))  # Slight size increase for emphasis
        card_layout.addWidget(title_label)

        # Form Row (Input Field | Generate Button)
        form_h_box = QHBoxLayout()
        form_h_box.setSpacing(15)

        # Number of Rows Input
        self.row_count_input = QLineEdit()
        # EDITED: Set to 0 as the default value instead of an empty string
        self.row_count_input.setText("0")
        self.row_count_input.setObjectName("FieldInput")
        # Increased width of the input field to match the appearance in the provided images
        self.row_count_input.setFixedWidth(200)

        # Generate Button
        generate_button = QPushButton("↻ Generate Data")
        generate_button.setObjectName("GenerateDataButton")
        generate_button.clicked.connect(self.generate_data_clicked)  # CONNECTED

        # Add the elements to the form row
        form_h_box.addWidget(self.row_count_input)
        form_h_box.addWidget(generate_button)
        form_h_box.addStretch(1)  # Push input/button to the left

        card_layout.addLayout(form_h_box)

        return card_frame

    def create_data_table_card(self):
        card_frame = QFrame()
        card_frame.setObjectName("CardFrame")
        card_layout = QVBoxLayout(card_frame)
        # Added padding inside the card to make the white box look thicker/chunkier
        card_layout.setContentsMargins(20, 15, 20, 20)
        card_layout.setSpacing(0)

        # Table Widget to simulate the data list
        self.data_table = QTableWidget()
        self.data_table.setObjectName("DataTable")
        self.data_table.setColumnCount(2)
        # Header labels will be set dynamically in generate_data_clicked
        self.data_table.setHorizontalHeaderLabels(["#", "Name"])  # Initialize headers for clarity
        self.data_table.verticalHeader().setVisible(False)

        # --- START: Adaptive Table Configuration ---
        # Set the last column (index 1: Name) to stretch to fill remaining space
        self.data_table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        # Keep the first column (index 0: #) fixed or resizeable by content, using Fixed for explicit control
        self.data_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Fixed)

        # --- END: Adaptive Table Configuration ---

        # Ensure the entire row is selected when clicking any cell
        self.data_table.setSelectionBehavior(QAbstractItemView.SelectRows)

        self.data_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.data_table.setShowGrid(False)

        # Setting a minimum height to ensure the table occupies enough vertical space
        self.data_table.setMinimumHeight(350)

        # Adjust column widths (Column 0: #, Column 1: Name) - Initial width for <100 rows
        self.data_table.setColumnWidth(0, 50)

        card_layout.addWidget(self.data_table)

        return card_frame

    # --- Button Functions (Implemented) ---

    def export_clicked(self):
        # Use QMessageBox for simple non-blocking notification
        msg = QMessageBox()
        msg.setWindowTitle("Export Status")
        msg.setText(
            f"Data Export initiated for {self.data_table.rowCount()} rows.\n(In a real application, this would save to a file.)")
        msg.exec_()

    # --- EDITED METHOD START ---
    def generate_data_clicked(self):
        try:
            # Read and validate input
            row_count_text = self.row_count_input.text()

            if not row_count_text.strip():
                # Handle empty input case
                msg = QMessageBox()
                msg.setWindowTitle("Input Required")
                msg.setText("Please enter the number of rows to generate.")
                msg.exec_()
                return

            row_count = int(row_count_text)

            if row_count <= 0 or row_count > 1000:
                # Use a custom message box instead of alert()
                msg = QMessageBox()
                msg.setWindowTitle("Input Error")
                msg.setText("Please enter a positive integer between 1 and 1000.")
                msg.exec_()
                return

        except ValueError:
            msg = QMessageBox()
            msg.setWindowTitle("Input Error")
            msg.setText("Invalid input. Please enter a valid number for rows.")
            msg.exec_()
            return

        # --- Dynamic Width Calculation (New Logic) ---
        # 1. Calculate the required width for the '#' column based on the number of rows.
        # This prevents the column from cramping when the index reaches 100, 1000, etc.

        # Get the number of digits in the maximum index (e.g., 1000 has 4 digits)
        num_digits = len(str(row_count))
        # Base width (for padding/alignment) + ~10 pixels per digit
        required_width = 30 + (num_digits * 10)

        # Ensure a reasonable minimum width (e.g., 50 is the original width for <100 rows)
        final_width = max(50, required_width)

        # Apply the new width to column 0 (#)
        self.data_table.setColumnWidth(0, final_width)
        # --- End Dynamic Width Calculation ---

        # Generate Data
        new_data = []
        for i in range(row_count):
            name = f"{random.choice(self.first_names)} {random.choice(self.last_names)}"
            # Index starts at 1
            new_data.append((str(i + 1), name))

        # Populate Table
        self.data_table.setRowCount(row_count)
        self.data_table.clearContents()

        # Update the column header
        self.data_table.setHorizontalHeaderLabels(["#", "Name (Generated)"])

        for row, (num, name) in enumerate(new_data):
            # Column 0: Index (#)
            item_num = QTableWidgetItem(num)
            item_num.setTextAlignment(Qt.AlignCenter)  # Center alignment for the index column
            self.data_table.setItem(row, 0, item_num)

            # Column 1: Name
            item_name = QTableWidgetItem(name)
            self.data_table.setItem(row, 1, item_name)

        # Show the table card only after data is successfully generated
        if not self.data_table_card.isVisible():
            self.data_table_card.show()

        print(f"Generated {row_count} rows of fake data.")

    # --- EDITED METHOD END ---

    # --- Styling (Refined) ---

    def apply_styles(self):
        # Color Palette based on the image
        CORAL_RED = "#FF7060"
        CORAL_HOVER = "#E56050"
        GREY_TEXT_LIGHT = "#6b7280"
        GREY_TEXT_DARK = "#1f2937"
        LIGHT_GREY_BG = "#FFFFFF"  # Changed from #f9fafb (light gray) to #FFFFFF (white)
        BORDER_GREY = "#e5e7eb"

        style_sheet = f"""
            QWidget {{
                background-color: {LIGHT_GREY_BG};
                font-family: "Inter", "Segoe UI", sans-serif;
                font-size: 10pt;
            }}

            /* --- Header Styling --- */
            #HeaderFrame {{
                background-color: white;
                border: none;
                border-bottom: 1px solid {BORDER_GREY};
            }}

            #BackLabel {{
                color: {GREY_TEXT_LIGHT};
                font-size: 10pt;
            }}
            #BackLabel:hover {{
                color: {GREY_TEXT_DARK};
            }}

            #TitleLabel {{
                font-size: 16pt;
                font-weight: 700;
                color: {GREY_TEXT_DARK};
                padding-left: 10px;
            }}
            #SubtitleLabel {{
                font-size: 16pt; /* Keep size consistent with title */
                font-weight: 500;
                color: {GREY_TEXT_LIGHT};
                padding-left: 5px; /* Subtle space between title parts */
            }}

            #ExportButton {{
                background-color: {CORAL_RED};
                color: white;
                border: none;
                padding: 8px 15px;
                border-radius: 8px;
                font-weight: 600;
                font-size: 10pt;
            }}
            #ExportButton:hover {{
                background-color: {CORAL_HOVER};
            }}

            /* Removed #RegenerateButton styling */

            /* --- Card Styling --- */
            #CardFrame {{
                background-color: white;
                border: 2px solid {BORDER_GREY}; /* Increased border thickness for a chunkier look */
                border-radius: 10px;
            }}

            /* --- Form Element Styling (Input Card) --- */
            #FieldInput {{
                padding: 2px 12px;
                border: 1px solid {BORDER_GREY};
                border-radius: 6px;
                font-size: 11pt;
                min-height: 42px;
                max-height: 42px;
            }}
            #FieldInput:focus {{
                border: 1px solid {CORAL_RED};
            }}
            #FieldLabel {{
                color: {GREY_TEXT_DARK};
                font-weight: 600;
            }}

            #GenerateDataButton {{
                background-color: {CORAL_RED};
                color: white;
                border: none;
                padding: 10px 15px;
                border-radius: 6px;
                font-weight: 600;
                font-size: 11pt;
            }}
            #GenerateDataButton:hover {{
                background-color: {CORAL_HOVER};
            }}

            /* --- Data Table Styling --- */
            #DataTable {{
                border: none;
                outline: none; 
            }}

            /* Table Header */
            #DataTable QHeaderView::section {{
                background-color: white;
                color: {GREY_TEXT_LIGHT};
                font-weight: 500;
                border-top: none;
                border-bottom: 1px solid {BORDER_GREY};
                padding: 8px 15px;
                text-align: left;
            }}

            /* Table Cells (The rows) */
            #DataTable::item {{
                padding: 12px 15px; /* Reduced vertical padding for better data density */
                border-bottom: 1px solid {BORDER_GREY};
            }}

            /* Hover effect for table items */
            #DataTable::item:hover {{
                background-color: #f3f4f6; /* Very light gray for subtle hover */
            }}

            /* Selection/Clicked effect for table items (Row selection is set via QAbstractItemView.SelectRows) */
            #DataTable::item:selected {{
                background-color: #ffe4e6; /* Light pink/coral tint for selection */
                color: {GREY_TEXT_DARK}; /* Ensure text contrast */
                /* FIX: Remove the dotted/thin blue focus border often seen on the selected item itself */
                outline: none; 
            }}

            /* Remove blue focus border (General) */
            #DataTable::item:focus {{
                outline: none;
            }}
        """
        self.setStyleSheet(style_sheet)


if __name__ == '__main__':
    if hasattr(Qt, 'AA_EnableHighDpiScaling'):
        QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    if hasattr(Qt, 'AA_UseHighDpiPixmaps'):
        QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)

    app = QApplication(sys.argv)
    font = QFont("Inter", 10)
    app.setFont(font)

    window = DataPreviewApp()
    window.show()
    sys.exit(app.exec_())