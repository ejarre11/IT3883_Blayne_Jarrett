def parse_coin_input():
    # All coin names mapped to their values
    coin_values = {
        "penny": 0.01, "pennies": 0.01,
        "nickel": 0.05, "nickels": 0.05,
        "dime": 0.10, "dimes": 0.10,
        "quarter": 0.25, "quarters": 0.25
    }

    # Loop until the correct input is gathered
    while True:
        # Read user input and normalize capitalization and spaces
        user_input = input("Enter your coin sentence: ").strip().lower()

        # Reject empty input
        if user_input == "":
            print("Invalid entry, please try again.")
            continue

        # Split into parts separated by the word "and"
        parts = user_input.split(" and ")

        total_dollars = 0.00
        valid = True

        for part in parts:
            # Split the segment into two tokens, quantity and coin
            tokens = part.split()


            if len(tokens) != 2:
                valid = False
                break

            qty, coin = tokens

            # Reject decimals and non-integer values
            if not qty.isdigit():
                valid = False
                break

            # Reject misspelled or invalid coin names
            if coin not in coin_values:
                valid = False
                break

            # Convert quantity to integer and multiply by the coin's value
            total_dollars += int(qty) * coin_values[coin]

        # Require retry if any part is invalid
        if not valid:
            print("Invalid entry, please try again.")
            continue

        # Exit loop and return amount
        return f"{total_dollars:.2f}"



amount = parse_coin_input()
print(amount)
