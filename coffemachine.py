menu = {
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
    "water": 500,
    "milk": 500,
    "coffee": 500,
}

coins ={
    "quater" : 0.25,
    "dime" : 0.10,
    "nikle" : 0.05,
    "penny" : 0.01
}


#TODO 1. Prompt user what they like to have. (done)
#TODO 2. Turn off the machine. (done)
#TODO 3. Print the report. (working)
#TODO 4. Check for the resource.
#TODO 5. Process coins.
#TODO 6. Check Transection is Done or Not.
#TODO 7. Make Coffee.

def user_choice(menu , choice):
    print(f"your deink is {choice} and it's Cost is ${menu[choice]['cost']}")
    result = menu[choice]['cost']
    return result



def available(resources):
    return f"Available resource are:\nWater:{resources['water']}\nMilk:{resources['milk']}\nCoffee:{resources['coffee']}"



def check_resource(resources , menu ,choice):
    ingredients = menu[choice]["ingredients"]
    
    for recipe in ingredients:
        if recipe in resources:
            if resources[recipe] < ingredients[recipe]:
                return "Not Enough Resources"
        else:
            return "resources is not aviable"
    
    return "All Done"



def processing_coins(coins , user_drink):
    print(f"All you  need to submit the coins of total ${user_drink}.")
    store = float()
    everything_is_okay = True
    while everything_is_okay:
        for coin in coins:
            currency = input(f"Enter Number of {coin}:")
            if currency == "":
                currency = 0
                
            else:
                currency = float(currency)
            store += currency * coins[coin]
            store = round(store, 2)
            if store == user_drink:
                print("please Wait your Drink is in process!!")
                everything_is_okay = False
                return "Make Coffee"
                
        

            elif store > user_drink:
                change = store - user_drink
                print(f"Here is your change ${change:.2f}")
                return "Make Coffee"

            elif store < user_drink:
                if coin == "penny":
                    print(f"The Total money you pay is ${store:.2f} and need ${user_drink - store :.2f} to process!!")
                    add_money = input("If u want to add more money to recive drink please select 'yes' or for witdraw money select 'no'\n").lower().strip()
                    if add_money == "yes":
                        continue
                    else:
                        print(f"okay here is your money ${store:.2f}")
                        everything_is_okay = False
                        return "Don't make coffee"
                 
                else:
                    print(f"you need to pay ${user_drink - store :.2f} to process!!")


def after_resource(menu, choice, resources, saving):
    if saving == "Make Coffee":
        ingredients = menu[choice]["ingredients"]
        for item in ingredients:
            resources[item] -= ingredients[item]
        return f"Here is your {choice} ☕"
    else:
        return "come back later!!"
        
                

while True:
        options = "/".join(drink.capitalize() for drink in menu)
        choice = input(f"What you want? {options} or Type 'report' To Get Detils of avilable resources or Type 'off' to off The Machine:\n").lower().strip()

        if choice == 'report':
            print(available(resources))

        elif choice == 'off':
            print("come back leter!!")
            break

        elif choice in menu:
            status = check_resource(resources, menu, choice)
            if status == "All Done":
                user_drink = user_choice(menu, choice)
                saving = processing_coins(coins, user_drink)
                final = after_resource(menu, choice, resources, saving)
                print(final)
            else:
                print(status)
                

        else:
            print("Invalid Choice please try again")
