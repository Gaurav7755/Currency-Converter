# Currency Converter

A simple **Currency Converter** built using Python. The application uses an exchange-rate API to convert an amount from one currency to another.

## Features

* Convert between different currencies
* Enter a custom amount
* Fetch current exchange rates using an API
* Display the converted amount
* Perform multiple conversions without restarting
* Simple command-line interface

## Technologies Used

* Python
* Requests Library
* REST API
* JSON
* API Requests

## API Used

This project uses **ExchangeRate-API** to fetch currency exchange rates.

## How to Run

1. Make sure Python is installed on your computer.
2. Install the required library:

```bash id="z3uwkl"
pip install requests
```

3. Download or clone this repository.
4. Open the project folder in Terminal or Command Prompt.
5. Run:

```bash id="5ovqsk"
python Currency_Convertor.py
```

## Example

```text id="5lq1ax"
Currency Converter

From Currency (e.g. USD): USD
To Currency (e.g. INR): INR
Enter Amount: 100

Conversion Result
----------------------------------------
100 USD = XXXX.XX INR

Do another conversion? (yes/no):
```

The program accepts the source currency, target currency, and amount, then calculates the converted value using the exchange rate returned by the API.

## Project Structure

```text id="c5g2gp"
Currency-Converter/
│
├── Currency_Convertor.py
└── README.md
```

## Learning Outcomes

This project demonstrates:

* Working with APIs
* Sending GET requests
* Handling JSON responses
* Working with API data
* Using Python dictionaries
* Taking user input
* Performing calculations
* Using loops and conditional statements

## Author

Gaurav Patel
