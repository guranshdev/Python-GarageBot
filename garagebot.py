import random

def chatbot():
    try:
        with open("cars.txt","r") as f:
            cars = f.read().splitlines()
    except:
        cars = []

    while True:
        user = input("You: ").lower()

        if user == "add":
            car = input("Enter car: ").lower()
            cars.append(car)
            print("Bot: Added")

            with open("cars.txt","w") as f:
                for c in cars:
                    f.write(c + "\n")

        elif user == "remove":
            car = input("Remove car: ").lower()
            if car in cars:
                cars.remove(car)
                print("Bot: Removed")

                with open("cars.txt","w") as f:
                    for c in cars:
                        f.write(c + "\n")

            else:
                print("Bot: Car not found.")

        elif user == "show":
            print("Bot cars:")
            for car in cars:
                print("-", car)

        elif user == "help":
            print("Commands:")
            print("add - add a car")
            print("remove - remove a car")
            print("show - show all cars")
            print("suggest - suggest a car")
            print("count - number of cars")
            print("bye - exit")

        elif user == "bye":
            print("Bot: Bye!")
            break

        elif user == "suggest":
            if cars:
                print("Bot: You should drive:", random.choice(cars))
            else:
                print("Bot: No cars saved")

        elif user == "count":
            print("Bot: You have", len(cars), "cars saved")

        else:
            print("Bot: I don't understand")

chatbot()
