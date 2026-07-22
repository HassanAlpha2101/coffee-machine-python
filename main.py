MENU = {
    "espresso" : {
        "ingredient":{
            "water": 50,
            "coffee": 18,
        },
        "cost":1.5
    },
    "latte" :{
        "ingredient":{
            "water": 200,
            "coffee": 24,
            "milk": 150,

        },
        "cost":2.5,
    },
    "cappuccino" :{
        "ingredient":{
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost":3.0,
    }
}
resources ={
    "water": 300,
    "milk": 200,
    "coffee": 100,
}
profits=0
def is_resources_enough(order_ingredient):
    for item in order_ingredient:
        if order_ingredient[item] >= resources [item]:
            print(f"sorry there is not enough {item}")
            return False
    return True

def process_coins():
    print("please enter the coins")
    total=int(input("how may quarters: "))*0.25
    total+=int(input("how may dimes: "))*0.1
    total+=int(input("how may nickels: "))*0.05
    total+=int(input("how may pennies: "))*0.01
    return total

def transaction_success (money_received,drink_cost):
    if money_received >= drink_cost:
        change=round(money_received-drink_cost,2)
        print(f"here is your change ${change}")
        global profits
        profits += money_received
        return True
    else:
        print("you don't have enough money, money refunded")
        return False

def make_coffee (drink_name , order_ingredient):
    for item in order_ingredient:
        resources[item] -= order_ingredient[item]
    print(f"here is your {drink_name}")

while True:
    choice = input("What would you like? (espresso/latte/cappuccino) ")
    if choice == "off":
        break
    elif choice == "report":
        print(f"Water: {resources['water']}ml")
        print(f"Milk: {resources['milk']}ml")
        print(f"Coffee: {resources['coffee']}g")
        print(f"Money: ${profits}")
    else :
        drink = MENU[choice]
        if is_resources_enough(drink["ingredient"]):
           payment=process_coins()
           if transaction_success (payment , drink["cost"]):
               make_coffee(choice , drink["ingredient"])