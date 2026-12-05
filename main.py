run = True
menu = True
play = False
rules = False

def = save():
    list = [
        name,
        str(HP),
        str(ATK)
    ]
    f = open("load.txt", "w")
    for item in list:
         f.write(item + "\n"
        f.close()

while run:
    while menu:
        print('1, NEW GAME')
        print('2, LOAD GAME')
        print('3, RULES')
        print('4, QUIT GAME')

        choice = input('# ')

        if choice == "1":
            name = input ("what is your name, hero? ")

        elif choice == "3":
            print("it's my world and i want it now")
            rules = False
            choice = ""
            input("> ")

        elif choice == "2":
            pass
        elif choice =="4":
            quit()

    while play:
        print(name)
        dest = input("# ")

        if dest == "0":
            play = False
            menu = True

        