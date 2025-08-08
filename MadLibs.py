def storyOne(answer):
    help = str(input("Do you know what a Noun, Plural Noun, Verb, Adjective, etc. is? Type 'help' if you need a reminder, if you dont then type 'start': "))

    if help == "help":
        print("A Noun is a person, place, thing, or an idea. Example for Noun: School")
        print("A Plural Noun is more than one noun. Example for Plural Noun: Schools")
        print("An Adjective is somthing that describes a noun. Example for Adjective: Big")
        print("A Verb is an action. Example for Verb: Run")
    elif help == "start":

        print("Pizza Pizza!")

        answer.append(str(input("Enter an Adjective: ")))
        answer.append(str(input("Enter a Nationality: ")))
        answer.append(str(input("Enter a Person: ")))
        answer.append(str(input("Enter a Noun: ")))
        answer.append(str(input("Enter an Adjective: ")))
        answer.append(str(input("Enter a Noun: ")))
        answer.append(str(input("Enter an Adjective: ")))
        answer.append(str(input("Enter an Adjective: ")))
        answer.append(str(input("Enter a Plural Noun: ")))
        answer.append(str(input("Enter a Noun: ")))
        answer.append(str(input("Enter a Number: ")))
        answer.append(str(input("Enter a Shape(s): ")))
        answer.append(str(input("Enter a Food: ")))
        answer.append(str(input("Enter a Food: ")))
        answer.append(str(input("Enter a Number: ")))

        print("Final: Pizza was invented by a", answer[0], answer[1], "chef named", answer[2], ". To make a pizza, you need to take a lump of", answer[3], ", and make a thin, round", answer[4], answer[5], ". Then you cover it with", answer[6], "sause,", answer[7], "cheese, and fresh chopped", answer[8], ". Next you have to bake it in a very hot", answer[9], ". When it is done, cut it into", answer[10], answer[11], ". Some kids like", answer[12], "pizza the best, but my favorite is the", answer[13], "pizza. If I could, I would eat pizza", answer[14], "times a day!")
    else:
        print("Invalid Input")
            
def storyTwo(answer2):

    help = str(input("Do you know what a Noun, Plural Noun, Verb, Adjective, etc. is? Type 'help' if you need a reminder, if you dont then type 'start': "))

    if help == "help":

        print("A Noun is a person, place, thing, or an idea. Example for Noun: School")
        print("A Plural Noun is more than one noun. Example for Plural Noun: Schools")
        print("An Adjective is somthing that describes a noun. Example for Adjective: Big")
        print("A Verb is an action. Example for Verb: Run")
    elif help == "start":

        print("May the force be with you.")
        answer2.append(str(input("Enter an Adjective: ")))
        answer2.append(str(input("Enter a Noun: ")))
        answer2.append(str(input("Enter an Adjective: ")))
        answer2.append(str(input("Enter a Noun: ")))
        answer2.append(str(input("Enter an Adjective: ")))
        answer2.append(str(input("Enter an Adjective: ")))
        answer2.append(str(input("Enter a Plural Noun: ")))
        answer2.append(str(input("Enter an Adjective: ")))
        answer2.append(str(input("Enter an Adjective: ")))
        answer2.append(str(input("Enter a Plural Noun: ")))
        answer2.append(str(input("Enter an Adjective: ")))
        answer2.append(str(input("Enter a Plural Noun: ")))
        answer2.append(str(input("Enter a Plural Noun: ")))
        answer2.append(str(input("Enter an Adjective: ")))
        answer2.append(str(input("Enter a Noun: ")))
        answer2.append(str(input("Enter a Verb: ")))
        answer2.append(str(input("Enter an Adjective: ")))
        answer2.append(str(input("Enter a Verb: ")))
        answer2.append(str(input("Enter a Plural Noun: ")))
        answer2.append(str(input("Enter a Plural Noun: ")))
        answer2.append(str(input("Enter an Adjective: ")))
        answer2.append(str(input("Enter a Verb: ")))
        answer2.append(str(input("Enter an Adjective: ")))

        print("Final: Star Wars is a", answer2[0], answer2[1], "of", answer2[2], "versus evil in a", answer2[3], "far far away. There are", answer2[4], "battles between", answer2[5], answer2[6], "in", answer2[7], "space and", answer2[8], "dules with", answer2[9], "called", answer2[10], "sabers.", answer2[11], ", called 'droids' are helpers and", answer2[12], "to the heros. A", answer2[13], "power called The", answer2[14], answer2[15], "people to do", answer2[16], "things, like", answer2[17], answer2[18], ". The Jedi", answer2[19], "use The Force for the", answer2[20], "side and the Sith", answer2[21], "it for the", answer2[22], "side.")
    else:
        print("Invaild Input")
        
while True:
    print("Welcome to the Mad Libs game!")
    print("You just have to answer the question and the funny result will be displayed.")
    print("Example: Noun: python")

    answer = list()
    answer2 = list()

    choice = input("Would you like to do the Pizza Mad Libs or the Star Wars Mad Libs?     (pizza / star): ")

    if choice == "pizza":
        storyOne(answer)
    if choice == "star":
        storyTwo(answer2)
    
    loop = input("Play Again?     (y/n): ")

    if "y" in loop:
        continue
    elif "n" in loop:
        print("Thanks for playing!")
        break
    else:
        print("Invalid Input")
