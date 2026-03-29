import sys
import requests  # This is our "Internet" tool
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel, QComboBox

class CurrencyApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Global Currency Converter")
        self.resize(300, 200)
        
        self.layout = QVBoxLayout()
        
        # UI Elements
        self.amount_input = QLineEdit()
        self.amount_input.setPlaceholderText("Enter Amount in USD")
        self.layout.addWidget(self.amount_input)
        
        self.result_label = QLabel("Converted Amount: ---")
        self.layout.addWidget(self.result_label)

        self.currency_dropdown = QComboBox()
        self.currency_dropdown.addItems(["INR", "EUR", "GBP", "JPY"]) # Add some options
        self.layout.addWidget(self.currency_dropdown)
        
        
        self.convert_button = QPushButton("Convert")
        self.convert_button.clicked.connect(self.get_rate)
        self.layout.addWidget(self.convert_button)
        
        self.setLayout(self.layout)

    def get_rate(self):
        # 1. Get the input from the user
        usd_amount = self.amount_input.text()
        selected_currency = self.currency_dropdown.currentText()
        try:
            # 2. Convert text to a number (Float means a number with decimals)
            usd_amount = float(usd_amount)
            
            # 3. Call the API (This is a real free API)
            url = "https://open.er-api.com/v6/latest/USD"
            response = requests.get(url)
            data = response.json() # Turn web text into a Python 'dictionary'
            
            # 4. Extract the INR rate from the data
            f_c_rate = data['rates'][selected_currency]
            
            # 5. Calculate the total
            total = usd_amount * f_c_rate
            
            # 6. Update the UI Label
            self.result_label.setText(f"Converted Amount: {selected_currency} {total:.2f}")
            
        except Exception as e:
            # If the user types letters instead of numbers, or internet is down
            self.result_label.setText("Error: Invalid Input or No Internet")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CurrencyApp()
    window.show()
    sys.exit(app.exec())
