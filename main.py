import os

run = True
menu = True
play = False
rules = False
key = False

HP = 100
ATK = 3
FOOD = 0 
DRINK = 0
GOLD = 0
x = 0
y = 0 

def clear():
    os.system('cls')

def draw():
    print('Xx-------------------------------------xX~')


def save():
    list = [
            name,
            str(HP),
            str(ATK),
            str(FOOD),
            str(DRINK),
            str(GOLD),
            str(x),
            str(y),
            str(key)
        ]
    f = open("load.txt", "w")
    for item in list:
        f.write(item + "\n")
        f.close()

while run:
    while menu:
        draw()
        print('1, NEW GAME')
        print('2, LOAD GAME')
        print('3, RULES')
        print('4, QUIT GAME')
        draw()
        choice = input('# ')
        clear()
        if choice == "1":
            name = input ("what is your name, hero? ")

        elif choice == "3":
            print("it's my world and i want it now")
            rules = False
            choice = ""
            input("> ")
            clear()
        elif choice == "2":
            f = open('load.txt', "r")
            load_list = f.readlines()
            name = load_list[0] [:-1]
            HP = load_list [1] [:-1]
            ATK = load_list [2] [:-1]
            print('welcome back, ' + name + "!")
            menu = False
            play = True
            clear()
        elif choice =="4":
            quit()

    while play:
        save()
        print(name)
        dest = input("# ")

        if dest == "0":
            play = False
            menu = True
            save()

