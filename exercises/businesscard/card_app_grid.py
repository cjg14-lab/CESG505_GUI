from PyQt6.QtWidgets import (QFrame, QLabel, QLineEdit, QGridLayout, QPushButton,
                             QTextBrowser, QComboBox, QHBoxLayout, QMessageBox)


class CardApp(QFrame):

    def __init__(self):
        super().__init__()
        self.initUI()
        self.set_defaults()
        self.show()

    def initUI(self):

        self.resize(600, 300)
        self.move(300, 200)

        self.setWindowTitle('Business Card App')

        # add objects
        lyt = QGridLayout(self)

        # .. first row
        LB_name = QLabel("Name:")
        lyt.addWidget(LB_name, 0, 0)

        self.LE_name = QLineEdit()
        lyt.addWidget(self.LE_name, 0, 1)

        # .. second row
        LB_address = QLabel("Address:")
        lyt.addWidget(LB_address, 1, 0)

        self.LE_address = QLineEdit()
        lyt.addWidget(self.LE_address, 1, 1)

        # .. third row
        LB_city = QLabel("City:")
        lyt.addWidget(LB_city, 2, 0)

        self.LE_city = QLineEdit()
        lyt.addWidget(self.LE_city, 2, 1)

        # .. forth row
        LB_zip = QLabel("ZIP:")
        lyt.addWidget(LB_zip, 3, 0)

        self.LE_zip = QLineEdit()
        lyt.addWidget(self.LE_zip, 3, 1)

        # .. fifth row
        LB_phone = QLabel("Phone:")
        lyt.addWidget(LB_phone, 4, 0)

        self.LE_phone = QLineEdit()
        lyt.addWidget(self.LE_phone, 4, 1)

        # .. sixth row
        LB_email = QLabel("Email:")
        lyt.addWidget(LB_email, 5, 0)

        self.LE_email = QLineEdit()
        lyt.addWidget(self.LE_email, 5, 1)

        # .. seventh row: date of birth (year, month, day)
        LB_dob = QLabel("Date of birth:")
        lyt.addWidget(LB_dob, 6, 0)

        self.CB_year = QComboBox()
        self.CB_year.addItems([str(y) for y in range(2026, 1899, -1)])

        self.CB_month = QComboBox()
        self.CB_month.addItems([str(m) for m in range(1, 13)])

        self.CB_day = QComboBox()
        self.CB_day.addItems([str(d) for d in range(1, 32)])

        dob_lyt = QHBoxLayout()
        dob_lyt.addWidget(self.CB_year)
        dob_lyt.addWidget(self.CB_month)
        dob_lyt.addWidget(self.CB_day)
        lyt.addLayout(dob_lyt, 6, 1)

        # add a viewer
        self.viewer = QTextBrowser()
        lyt.addWidget(self.viewer, 0, 2, 8, 1)

        # print button
        PB_print = QPushButton("Print")
        lyt.addWidget(PB_print, 7, 0, 1, 2)

        PB_print.clicked.connect(self.on_print_button)
        self.LE_name.textEdited.connect(self.on_print_clicked)
        self.LE_address.textEdited.connect(self.on_print_clicked)
        self.LE_city.textEdited.connect(self.on_print_clicked)
        self.LE_zip.textEdited.connect(self.on_print_clicked)
        self.LE_phone.editingFinished.connect(self.on_print_clicked)
        self.LE_email.textEdited.connect(self.on_print_clicked)
        self.CB_year.currentTextChanged.connect(self.on_print_clicked)
        self.CB_month.currentTextChanged.connect(self.on_print_clicked)
        self.CB_day.currentTextChanged.connect(self.on_print_clicked)

    def set_defaults(self):
        self.CB_year.setCurrentText("2000")

    def on_print_clicked(self):
        # update the card shown in the viewer
        name = self.LE_name.text()
        address = self.LE_address.text()
        city = self.LE_city.text()
        zip = self.LE_zip.text()
        phone = self.LE_phone.text()
        email = self.LE_email.text()
        dob = (f"{self.CB_month.currentText()}/"
               f"{self.CB_day.currentText()}/"
               f"{self.CB_year.currentText()}")
        card = f"""
Name:    {name}
Address: {address}
City:    {city}, {zip}
Phone:   {phone}
Email:   {email}
DOB:     {dob}
"""
        self.viewer.setText(card)

    def on_print_button(self):
        # extra feature: pop-up showing the card with an OK button
        self.on_print_clicked()
        QMessageBox.information(self, "Business Card", self.viewer.toPlainText())