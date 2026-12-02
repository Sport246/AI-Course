import random

destinations = {
    "beaches": ["Bali", "Maldives", "Phuket"],
    "mountains": ["Swiss Apls", "Rocky Mountains", "Himalayas"],
    "cities" : ["Tokyo", "Paris", "New York"]
}
jokes = ["Why don't programmers like nature? Too many bugs!",
         "Why did the computer get sick? It caught a virus!",
         "Why are travel destinations always hot? Too many people."]
def recommend ():
    p = input("Which type of destination do you prefer; beaches, mountains or cities?").lower()
    if p in destinations:
        place = random.choice(destinations[p])
        print("How about visiting", place, "?")
        if input("Do you like this destination? ").lower() == "yes":
            print("That's awesome! Enjoy your lovely trip!")
        else:
            print("Let's find another destination shall we?")
            recommend()
    else:
        print("Sorry, I don't have have any recommendation for this particular category.")
        recommend()

def packing():
    place = input("Which destination are you planning on visiting?")
    days = input("How many days do you want to stay at your destination?")
    print(f"Here are some packing tips for your {days}-trip to {place}:")
    print("- Check the weather forecast.")
    print("- Pack comfortable clothes according to the weather.")
    print("- Carry your chargers and adapters.")

def chat():
    name = input("May i know your name?: ")
    print(f"Hello, {name}! Welcome to the best Travel advisor!")
    print("You can ask me for travel recommendations, packing tips, jokes or help.")
   
    while True:
        bd = input(f"{name}: ").lower()
        if "recommend" in bd or "suggest" in bd:
            recommend()
        elif "pack" in bd:
            packing()
        elif "joke" in bd or "funny" in bd:
            print(random.choice(jokes))
        elif "help" in bd:
            print("I can suggest destinations, provide the packing tips and tell really funny jokes.")
        elif "exit" in bd or "bye" in bd:
            print("Thank you for chatting with the best travel adviser. Have a wonderful trip!")
            break
        else:
            print("I'm sorry, I didn't quite understand. Could you pleasee try again?")
chat()