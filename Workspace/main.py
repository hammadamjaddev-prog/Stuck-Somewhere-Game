# Variables
print("Hello, You may wonder what this game is about, ITS A SURPRISE (:<)")

# Read dialogues from file
with open("Storage/dialogues.txt", "r") as file:
    dialogues = file.read().splitlines()


def input_choices(inp_name, options: list):
    if inp_name not in options:
        print("Lil broski choose from the options")


def character():
    # Read characters from file
    with open("Storage/characters.txt", "r") as file:
        content = file.read().strip()

    characters = content.split(",")

    # Make it look nice in the input text
    characters_display = ", ".join(characters)

    choose_char = str(input(f"Choose a Character ({characters_display}) : "))
    input_choices(choose_char, characters)

    choose_char_name = str(input("Choose your character's name : "))
    print(f"Hello {choose_char_name}")


def first_dialogue():
    while True:

        first_dialogue = str(input(dialogues[0]))
        input_choices(first_dialogue, ["Look around", "Think", "Do nothing"])

        if first_dialogue == "Look around":
            print(dialogues[1])

        elif first_dialogue == "Think":
            print(dialogues[2])
            break

        elif first_dialogue == "Do nothing":
            print(dialogues[3])


def second_dialogue():
    while True:

        second_dialogue = str(input(dialogues[4]))
        input_choices(first_dialogue, ["East", "West", "North", "South"])

        if second_dialogue == "East":
            print(dialogues[5])

        elif second_dialogue == "West":
            print(dialogues[6])

        elif second_dialogue == "North":
            print(dialogues[7])
            break
            
        elif second_dialogue == "South":
            print(dialogues[8])

character()
first_dialogue()
second_dialogue()