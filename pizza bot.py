# We will create a simple bot that responds to user input
# It will make pizza recommendations based on the user's preferences
# And help them prepare their pizza
# It will also calculate their total price based on their choices

requested_toppings = ["pepperoni", "mushrooms", "onions", "sausage", "bacon",
                      "extra cheese", "black olives", "green peppers", "pineapple", "spinach"]

def pizza_bot():
    print("Welcome to the Pizza Bot!")
    print("I can help you create your perfect pizza.")
    print("Please answer the following questions to get started.")
    price = pizza_type()
    total_price(price)

# Get the user's pizza preferences
def pizza_type():
    size = input("What size of pizza do you want? (small, medium, large): ").strip().lower()
    crust = input("What type of crust do you want? (thin, thick, stuffed): ").strip().lower()
    
    price = 0
    if size == "small":
        price += 6
    elif size == "medium":
        price += 8
    elif size == "large":
        price += 10

    if crust == "thin":
        price += 2
    elif crust == "thick":
        price += 4
    elif crust == "stuffed":
        price += 6
        
    toppings = []
    while True:
        topping = input("What topping do you want to add? (type 'done' to finish): ").strip().lower()
        if topping == "done":
            print("Your pizza is ready!")
            break
        elif topping in requested_toppings:
            if topping in toppings:
                print("You have already added " + topping + " to your pizza.")
                confirm = input("Are you sure you want to add " + topping + " again? (yes/no): ").strip().lower()
                if confirm == "yes":
                    print("Adding " + topping + " to your pizza again.")
                    price += 2
                else:
                    print("Okay, we won't add " + topping + " again.")
            else:
                print("Adding " + topping + " to your pizza.")
                price += 2
                toppings.append(topping)
        else:
            print("Sorry, we don't have " + topping + " as a topping option.")
    
    return price, toppings

# Calculate pizza price based on size, crust, and toppings
def total_price(price):
    print("Your total price is $" + str(price) + ".")
    print("Thank you for using the Pizza Bot! Enjoy your pizza!")
    
    

pizza_bot()