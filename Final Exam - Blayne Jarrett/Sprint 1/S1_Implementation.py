
def convert(sentence):
    coinvalues = {
        "penny": 0.01, "pennies": 0.01,
        "nickel": 0.05, "nickels": 0.05,
        "dime": 0.10, "dimes": 0.10,
        "quarter": 0.25, "quarters": 0.25
        }     #Values of each of the coins.

    total = 0
    parts = sentence.split(" and ")

    for part in parts:
        number, coin = part.split() #Splits quantity and value
        total += int(number) * coinvalues[coin] #Adds together total value

    return f"{total:.2f}" #Returns total

userinput = input("Enter coins: ")
print(convert(userinput)) #Promts user for input and returns the value after conversion
