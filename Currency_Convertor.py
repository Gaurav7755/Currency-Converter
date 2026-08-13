

import requests

# Your API Key
api_key = "3d17add8985e1a92c8aee046"

print("Currency Converter")


while True:

    # User input
    from_currency = input("\nFrom Currency (e.g. USD): ").upper()
    to_currency = input("To Currency (e.g. INR): ").upper()

    amount = float(input("Enter Amount: "))

    # API URL
    url = f"https://v6.exchangerate-api.com/v6/{api_key}/latest/{from_currency}"

    # Send request
    response = requests.get(url)

    # Check request
    if response.status_code == 200:

        # Convert JSON to dictionary
        data = response.json()

        # Get exchange rate
        rate = data["conversion_rates"][to_currency]

        # Calculate converted amount
        result = amount * rate

        print("\nConversion Result")
        print("-" * 40)
        print(amount, from_currency, "=", round(result, 2), to_currency)

    else:
        print("\nSomething went wrong.")

    # Ask user
    choice = input("\nDo another conversion? (yes/no): ").lower()

    if choice == "yes":
        continue

    elif choice == "no":
        print("\nThanks for using Currency Converter.")
        break

    else:
        print("\nInvalid input.")
        break