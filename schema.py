import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QComboBox, QPushButton, QFrame,
    QSizePolicy, QSpacerItem
)
from PyQt5.QtGui import QIcon, QFont
from PyQt5.QtCore import Qt, QSize


class SchemaEditorApp(QWidget):
    def __init__(self):
        super().__init__()
        # 1. Initialize state variables
        self.schema_fields = []
        self.fields_list_layout = None  # Will store the layout for dynamic fields
        self.fields_count_label = None  # Will store the label displaying the field count

        self.setWindowTitle("Schema Field Editor")
        # Adjusted window size to 700x550 for a more compact, image-like appearance
        self.setGeometry(100, 100, 700, 550)
        self.setup_ui()
        self.apply_styles()

    def setup_ui(self):
        # Main layout (Vertical)
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(10)

        # 1. Header Bar
        header_frame = self.create_header_bar()
        main_layout.addWidget(header_frame)

        # Content Area
        content_widget = QWidget()
        content_layout = QVBoxLayout(content_widget)
        # Tweak main content padding for closer match
        content_layout.setContentsMargins(40, 30, 40, 40)
        content_layout.setSpacing(25)  # Increase spacing between cards

        # 2. Add Field Card
        add_field_card = self.create_add_field_card()
        content_layout.addWidget(add_field_card)

        # 3. Schema Fields Card
        schema_fields_card = self.create_schema_fields_card()
        content_layout.addWidget(schema_fields_card)

        # Add stretch to push cards up
        content_layout.addStretch(1)

        # Add the content area to the main layout
        main_layout.addWidget(content_widget)

    def create_header_bar(self):
        header_frame = QFrame()
        header_frame.setObjectName("HeaderFrame")
        header_layout = QHBoxLayout(header_frame)
        # Tweak header padding for closer match
        header_layout.setContentsMargins(40, 18, 40, 18)

        # Left side (Back, Icon, Title)
        left_h_box = QHBoxLayout()

        # Back Button: Changed to single arrow "← Back" for higher fidelity
        back_label = QLabel("← Back")
        back_label.setObjectName("BackLabel")
        back_label.mousePressEvent = lambda event: self.back_clicked()

        # Database Icon Placeholder
        db_icon = QLabel("📦")  # Using a more fitting box/package icon
        db_icon.setFont(QFont("Segoe UI Emoji", 16))

        # User/Title Info
        info_v_box = QVBoxLayout()
        info_v_box.setSpacing(0)
        title_label = QLabel("Dan Ysrael Aguila")
        title_label.setObjectName("TitleLabel")
        subtitle_label = QLabel("gegegg")
        subtitle_label.setObjectName("SubtitleLabel")
        info_v_box.addWidget(title_label)
        info_v_box.addWidget(subtitle_label)

        # Add widgets with fine-tuned spacing
        left_h_box.addWidget(back_label, 0)
        left_h_box.addSpacing(25)
        left_h_box.addWidget(db_icon, 0)
        left_h_box.addLayout(info_v_box, 0)
        left_h_box.addStretch(1)

        header_layout.addLayout(left_h_box)

        # Right side (Preview Data Button): Removed the eye icon
        preview_button = QPushButton("Preview Data")
        preview_button.setObjectName("PreviewButton")
        preview_button.clicked.connect(self.preview_data_clicked)
        header_layout.addWidget(preview_button)

        return header_frame

    def create_add_field_card(self):
        card_frame = QFrame()
        card_frame.setObjectName("CardFrame")
        card_layout = QVBoxLayout(card_frame)
        card_layout.setContentsMargins(30, 30, 30, 30)
        card_layout.setSpacing(20)

        # Card Title
        title_label = QLabel("Add Field")
        title_label.setObjectName("CardTitle")
        card_layout.addWidget(title_label)

        # Form Row (Field Name | Field Type | Add Button)
        form_h_box = QHBoxLayout()
        form_h_box.setSpacing(15)

        # Field Name Group
        name_v_box = QVBoxLayout()
        name_label = QLabel("Field Name")
        name_label.setObjectName("FieldLabel")
        self.field_name_input = QLineEdit()
        self.field_name_input.setPlaceholderText("e.g., firstName, email")
        self.field_name_input.setObjectName("FieldInput")
        name_v_box.addWidget(name_label)
        name_v_box.addWidget(self.field_name_input)

        # Field Type Group (with ComboBox/Dropdown)
        type_v_box = QVBoxLayout()
        type_label = QLabel("Field Type")
        type_label.setObjectName("FieldLabel")

        # ComboBox for Field Type (The dropdown method)
        self.field_type_combo = QComboBox()
        self.field_type_combo.setObjectName("FieldTypeCombo")
        self.field_type_combo.addItems(["Name", "Email", "Address", "Date", "Number", "Boolean"])
        self.field_type_combo.setCurrentText("Name")

        type_v_box.addWidget(type_label)
        type_v_box.addWidget(self.field_type_combo)

        # Add Button
        add_button = QPushButton("+ Add")
        add_button.setObjectName("AddButton")
        add_button.clicked.connect(self.add_field_clicked)

        # Adjust vertical alignment for the button to align with the inputs
        button_v_box = QVBoxLayout()

        # INCREASED Spacer to push the button down relative to the input fields/labels.
        # Adjusted from 15 to 20 to align the top edge of the button with the top of the text input box.
        button_v_box.addSpacerItem(QSpacerItem(0, 20, QSizePolicy.Minimum, QSizePolicy.Fixed))

        add_button.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Preferred)
        button_v_box.addWidget(add_button)
        button_v_box.addStretch(1)  # Stretch below to push to top of its available space

        # Add the elements to the form row with desired stretch factors
        # CHANGED: Both Field Name and Field Type now have a stretch factor of 2 for equal width.
        form_h_box.addLayout(name_v_box, 2)
        form_h_box.addLayout(type_v_box, 2)
        form_h_box.addLayout(button_v_box, 0)

        # Final Card Layout
        card_layout.addLayout(form_h_box)

        return card_frame

    def create_schema_fields_card(self):
        card_frame = QFrame()
        card_frame.setObjectName("CardFrame")
        card_layout = QVBoxLayout(card_frame)
        card_layout.setContentsMargins(30, 30, 30, 30)
        card_layout.setSpacing(20)

        # Card Title (Reference the counter label)
        self.fields_count_label = QLabel(f"Schema Fields ({len(self.schema_fields)})")
        self.fields_count_label.setObjectName("CardTitle")
        card_layout.addWidget(self.fields_count_label)

        # Layout to hold the dynamic list of fields
        self.fields_list_layout = QVBoxLayout()
        self.fields_list_layout.setSpacing(10)

        # Initial empty state message (only shown when fields list is empty)
        self.empty_label = QLabel("No fields added yet. Add your first field above.")
        self.empty_label.setObjectName("EmptyLabel")
        self.empty_label.setAlignment(Qt.AlignCenter)
        self.fields_list_layout.addWidget(self.empty_label)

        card_layout.addLayout(self.fields_list_layout)
        card_layout.addStretch(1)  # Push content to the top of the card

        return card_frame

    # New method to create a single row for a schema field
    def create_field_row(self, name, type):
        row_frame = QFrame()
        row_frame.setObjectName("FieldRow")
        row_layout = QHBoxLayout(row_frame)
        row_layout.setContentsMargins(15, 10, 15, 10)

        # Field Name (Bold)
        name_label = QLabel(name)
        name_label.setObjectName("FieldNameLabel")
        row_layout.addWidget(name_label, 2)  # Same stretch factor as input

        # Field Type (Grey)
        type_label = QLabel(type)
        type_label.setObjectName("FieldTypeLabel")
        row_layout.addWidget(type_label, 2)  # Same stretch factor as input

        # Delete Button (Icon)
        delete_button = QPushButton("×")
        delete_button.setObjectName("DeleteButton")
        delete_button.setFixedSize(25, 25)
        # Placeholder for delete functionality (using lambda to capture the row_frame)
        delete_button.clicked.connect(lambda: self.remove_field(row_frame, name, type))
        row_layout.addWidget(delete_button, 0)  # Fixed size

        return row_frame

    # New method for removing a field (placeholder logic)
    def remove_field(self, row_frame, name, type):
        # 1. Remove from UI
        row_frame.setParent(None)
        row_frame.deleteLater()

        # 2. Remove from state
        # Find and remove the field from the schema_fields list
        try:
            field_data = {"name": name, "type": type}
            self.schema_fields.remove(field_data)
        except ValueError:
            print(f"Error: Could not find field '{name}' to remove from list.")

        # 3. Update UI (count and empty message)
        self.update_schema_fields_ui()

    # New method to update the field counter and empty message visibility
    def update_schema_fields_ui(self):
        count = len(self.schema_fields)
        self.fields_count_label.setText(f"Schema Fields ({count})")

        # Toggle visibility of the empty message
        self.empty_label.setVisible(count == 0)

    # --- Button Functions (Updated) ---

    def back_clicked(self):
        print("Function called: Back button clicked.")

    def preview_data_clicked(self):
        print("Function called: Preview Data button clicked.")

    def add_field_clicked(self):
        field_name = self.field_name_input.text().strip()
        field_type = self.field_type_combo.currentText()

        if not field_name:
            # Simple UI feedback for missing name (e.g., flash border)
            self.field_name_input.setStyleSheet("#FieldInput { border: 2px solid red; }")
            return

        # Reset border style if previously highlighted
        self.field_name_input.setStyleSheet("")

        # 1. Store the new field data
        new_field = {"name": field_name, "type": field_type}
        self.schema_fields.append(new_field)

        # 2. Create the field UI row
        field_row_widget = self.create_field_row(field_name, field_type)

        # 3. Add the field row to the dynamic layout
        # Insert at position 0 (just after the title and before the stretch, if any)
        # Note: We insert the new widget before the empty_label, which is currently the first/only item.
        # This will push the empty_label down/out of the way.
        self.fields_list_layout.insertWidget(0, field_row_widget)

        # 4. Update the count and visibility
        self.update_schema_fields_ui()

        # 5. Clear inputs for next entry
        self.field_name_input.clear()
        self.field_type_combo.setCurrentText("Name")  # Reset to default type

        print(f"Added Field: Name='{field_name}', Type='{field_type}'")

    # --- Styling (Refined for new elements) ---

    def apply_styles(self):
        # Refined Color Palette to match the image closely
        RED_COLOR = "#FF7060"  # Accurate Salmon/Coral tone
        HOVER_COLOR = "#E56050"  # Slightly darker for hover effect
        GREY_TEXT = "#6b7280"
        DARK_TEXT = "#374151"
        LIGHT_GREY_BG = "#f9fafb"
        BORDER_GREY = "#e5e7eb"

        # The core QSS
        style_sheet = f"""
            QWidget {{
                background-color: {LIGHT_GREY_BG};
                font-family: "Segoe UI", "Arial", sans-serif;
                font-size: 10pt;
            }}

            /* --- Header Styling --- */
            #HeaderFrame {{
                background-color: white;
                border: none;
                border-bottom: 1px solid {BORDER_GREY};
            }}

            #BackLabel {{
                color: {GREY_TEXT};
                font-size: 11pt;
            }}
            #BackLabel:hover {{
                color: black;
            }}

            #TitleLabel {{
                font-size: 16pt;
                font-weight: 700; /* Bolder */
                padding-left: 10px;
            }}
            #SubtitleLabel {{
                font-size: 10pt;
                color: {GREY_TEXT};
                padding-left: 10px;
            }}

            #PreviewButton {{
                background-color: {RED_COLOR};
                color: white;
                border: none;
                padding: 10px 18px; /* Tweak padding */
                border-radius: 8px; 
                font-weight: 600;
                font-size: 11pt;
            }}
            #PreviewButton:hover {{
                background-color: {HOVER_COLOR};
            }}

            /* --- Card Styling --- */
            #CardFrame {{
                background-color: white;
                border: 1px solid {BORDER_GREY};
                border-radius: 10px; /* Slightly tighter radius */
            }}

            #CardTitle {{
                font-size: 15pt;
                font-weight: 700;
                color: #1f2937;
            }}

            /* --- Form Element Styling --- */
            #FieldLabel {{
                font-size: 10pt;
                font-weight: 500;
                color: {DARK_TEXT};
                margin-bottom: 5px;
            }}

            #FieldInput, #FieldTypeCombo {{
                padding: 10px 12px; /* Increased vertical padding for taller input */
                border: 1px solid {BORDER_GREY};
                border-radius: 10px;
                font-size: 11pt;
                min-height: 15px; /* Ensure consistent height */
            }}
            #FieldInput:focus {{
                border: 1px solid {RED_COLOR};
            }}

            /* QComboBox Dropdown Specifics */
            #FieldTypeCombo::drop-down {{
                subcontrol-origin: padding;
                subcontrol-position: top right;
                width: 20px;
                border-left-width: 1px;
                border-left-color: {BORDER_GREY};
                border-left-style: solid; 
                border-top-right-radius: 6px;
                border-bottom-right-radius: 6px;
            }}
            /* QComboBox arrow (the drop-down arrow itself) */
            #FieldTypeCombo::down-arrow {{
                 image: url(data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAcAAAADCAYAAABFwY/KAAAALklEQVR4AWMkJDQzMDJgYGBgYgABRhxQYGJyYmJgQADkIwNDQ0MAABgAADoQJ02J/NlDAAAAAElFTkSuQmCC);
            }}

            #AddButton {{
                background-color: {RED_COLOR};
                color: white;
                border: none;
                padding: 10px 15px;
                border-radius: 10px;
                font-weight: 600;
                font-size: 10pt;
                min-height: 15px; /* Match input height */
            }}
            #AddButton:hover {{
                background-color: {HOVER_COLOR};
            }}

            /* --- Schema Field Row Styling --- */
            #FieldRow {{
                background-color: {LIGHT_GREY_BG}; /* Slightly different background for field rows */
                border: 1px solid {BORDER_GREY};
                border-radius: 6px;
            }}

            #FieldNameLabel {{
                font-weight: 600;
                color: #1f2937;
            }}

            #FieldTypeLabel {{
                color: {GREY_TEXT};
                font-style: italic;
            }}

            #DeleteButton {{
                background-color: transparent;
                border: 1px solid {BORDER_GREY};
                color: {GREY_TEXT};
                border-radius: 4px;
                font-size: 14pt;
                padding: 0;
            }}
            #DeleteButton:hover {{
                background-color: #fcebeb;
                color: {RED_COLOR};
                border-color: {RED_COLOR};
            }}

            /* --- Empty State Styling --- */
            #EmptyLabel {{
                color: {GREY_TEXT};
                font-style: italic;
                padding: 50px 0;
            }}
        """
        self.setStyleSheet(style_sheet)


if __name__ == '__main__':
    # Add command line argument to ensure high-dpi scaling works well
    if hasattr(Qt, 'AA_EnableHighDpiScaling'):
        QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    if hasattr(Qt, 'AA_UseHighDpiPixmaps'):
        QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)

    app = QApplication(sys.argv)

    # Set a default font if you want consistency across OSs
    font = QFont("Segoe UI", 10)
    app.setFont(font)

    window = SchemaEditorApp()
    window.show()
    sys.exit(app.exec_())