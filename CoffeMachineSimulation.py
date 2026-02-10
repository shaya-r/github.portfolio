from idlelib.multicall import MC_ENTER

MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

coin_values = {"penny" : 0.01,
         "Nickel" : 0.05,
         "Dime" : 0.10,
         "Quarter" : 0.25}

# ------------------------------------------ REPORT ------------------------------------------ #
def report():
    return (
        f"Water: {resources['water']}\n"
        f"Milk: {resources['milk']}\n"
        f"Coffee: {resources['coffee']}"
    )

# ------------------------------------------ Sufficiency ------------------------------------------ #
def is_sufficient(selection):
    ingredients = MENU[selection]["ingredients"]
    for item in ingredients:
        if ingredients[item] > resources.get(item, 0):
            print(f"Sorry, not enough {item}.")
            return False
    return True

# ------------------------------------------ UPDATE RESOURCES ------------------------------------------ #
def update_resources(selection):
    ingredients = MENU[selection]["ingredients"]
    for item in ingredients:
        resources[item] -= ingredients[item]
    print("Resources updated.")

# ------------------------------------------ COINS ------------------------------------------ #
def process_coins():
    """Returns the total calculated from coins inserted."""
    print("Please insert coins.")
    total = int(input("how many quarters?: ")) * 0.25
    total += int(input("how many dimes?: ")) * 0.1
    total += int(input("how many nickles?: ")) * 0.05
    total += int(input("how many pennies?: ")) * 0.01
    return total


# ------------------------------------------ PAYMENT CHECK ------------------------------------------ #
def transaction_successful(received, cost):
    if received < cost:
        print("Sorry, that's not enough money. Money refunded.")
        return False
    elif received > cost:
        change = round(received - cost, 2)
        print(f"Here is ${change} dollars in change.")
    return True

# ------------------------------------------ COFFEE MACHINE LOOP ------------------------------------------ #
def coffee_machine():
    while True:
        selection = input("What would you like? (espresso/latte/cappuccino/off/report): ").lower()

        if selection == "off":
            print("Turning off the machine...")
            break

        if selection == "report":
            print(report())
            continue

        if selection in MENU:
            if is_sufficient(selection):
                money_received = process_coins()
                drink_cost = MENU[selection]["cost"]

                if transaction_successful(money_received, drink_cost):
                    update_resources(selection)
                    print(f"Here is your {selection} ☕ Enjoy!")
        else:
            print("Invalid selection.")

# Run machine
coffee_machine()