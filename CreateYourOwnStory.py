name = input("Enter your name: ")
print()  # Include an extra print() functions when appropriate
# to create spacing in your text output.

# Feel free to change this intro to your adventure.
print(
    "Greetings " + name + ". So... you and a couple of friends hop into your BMW M3 Turbo S AMG Premium Tourin and go 100mph in a 25mph school zone, turns out you crash and when you wake up you and your friends end up in a huanted school")
print()

# After this initial choice, you will begin to use your if-elif-else conditionals
# that will branch out your story and create the different pathways to your various
# endings as the user makes the choices in the parentheses.
start = input(
    "Are you sure you would like to continue?(you cant escape because your crashed BMW is blocking the exit) (Cafeteria or Gym) ")
print()
if start == "cafeteria":
    print(
        "There is a monster Honda CR-V 6 kids forcing you to carpool, as you try to escape they slowly drag you in and since there are so much children you suffocate and die. (ending 1 of 6")
else:
    start = input(
        " So you chose the gym... As you enter you see a singular car, A Nisan GTR with flaming exahust, as you try to walk past it mysteriously turns on You run and it follows, You have 2 options run to the playground outside or sit in the car. What do you choose? option 1 or 2?")
    if start == "2":
        print(
            "theres actually just a chill guy inside and he invites you for dinner, he cooks the food with his flaming exhaust(ending 2 of 6)")

    else:
        start = input(
            " You escape but just barely as you walk to the playground it begins to thunder as you keep walking a lightning bolt hits the playground you can either stay outside and explore(option 1) or go inside (option 2)")
        if start == "1":
            print("you unfortunatly get struck by lightning and die. L luck(ending 3 of 6) ")

        else:

            start = input(
                "you go inide to avoid being struck by lightning  you walk in you see a dark hallway and as you keep walking you hear a roaring motor... theres 17 Tesla robo taxis on madmax mode you either go upstairs or go to the bathroom ")
            if start == "bathroom":
                print(
                    " you hide and the teslas drive past, you come out thinking its safe adn you realize theres one tesla left before you can react it goes 100 mph adn runs you over and you die(ending 4 of 6)")

            else:

                start = input(
                    "you flee just in time and you get to the roof, you see your worst nightnare a cadalac escalade, it roars and then charges at you, what do you do keep dodging until help arrives or fight it?")
                if start == "dodge":
                    print(
                        "a man with a beutiful pearly white Subaru BRZ coems and saves you turns out its your HB and you ride into the sunset(ending 5 of 6)")

                else:

                    print(
                        " the car didnt see you it runs towords you, you dodge and then pick up a metal pipe and slash the wheel, its somehow still standing but as it trys to charge again it fails due to its well known steering wheel problems it starts driving in circles and it buys you time to escape(ending 6 of 6)")